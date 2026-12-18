/* Varanda Gospel — extração automática das partes do site (Render)
   O GitHub não aceita enviar o site inteiro de uma vez (áudios ~119 MB),
   por isso o site é enviado em zips pequenos (part1..part10 e part22) na raiz
   do repositório. Este script extrai cada zip presente para as pastas
   certas (public/index.html, public/audio/...) — sem nenhum passo manual.
   - Roda no build do Render (`npm run build`) e de novo antes de o
     servidor subir (`prestart`); na segunda vez não faz nada se os zips
     não mudaram (arquivo marcador `.extracted.json`).
   - Zip que falta só gera AVISO e o site continua (ex.: sem a part10,
     faltam 4 áudios de animações e o site usa a voz do aparelho neles).
   - O GitHub, ao subir um arquivo com nome repetido, pode renomear
     para " (1)" ou " (2)" antes da extensão (ex.: "part10-audio-animacoes-b (1).zip"
     e "server (1).js"). Por isso, para cada zip esperado, este script
     aceita também as variantes com " (1)" / " (2)" antes de ".zip".
     Quando existirem várias variantes do mesmo zip, usa a mais recente
     (maior mtime); assim, uma part1-site (1).zip ou (2).zip mais nova
     vence a part1-site.zip antiga.
   - Nunca sobrescreve server.js / package.json / package-lock.json da
     raiz: esses arquivos vêm do próprio repositório, não do zip, para
     uma part1 antiga nunca reverter o servidor que está rodando.
   - Só usa módulos nativos do Node (fs, path, zlib): nenhuma
     dependência nova, nenhum programa externo (unzip/python) exigido. */
'use strict';

const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

const ROOT = __dirname;
const MARKER_FILE = path.join(ROOT, '.extracted.json');

// Nomes exatos dos zips enviados ao GitHub (raiz do repositório).
const PARTS = [
  'part1-site.zip',
  'part2-audio-versiculos.zip',
  'part3-audio-mapa.zip',
  'part4-audio-quiz.zip',
  'part5-audio-livros-a.zip',
  'part6-audio-livros-b.zip',
  'part7-audio-livros-c.zip',
  'part8-audio-livros-d.zip',
  'part9-audio-animacoes-a.zip',
  'part10-audio-animacoes-b.zip',
  'part22-noe-historia.zip',
];

// Bíblia falada por capítulo: removida por ordem do Profeta Mateus
// (2026-12-18). Mesmo se part11–part21 ainda estiverem na raiz do
// repositório, nunca extrair — o capítulo fica normal, sem áudio.
const EXCLUDED_PARTS = new Set([
  'part11-biblia-genesis-1.zip','part12-biblia-genesis-2.zip',
  'part13-biblia-genesis-3.zip','part14-biblia-genesis-4.zip',
  'part15-biblia-genesis-5.zip','part16-biblia-genesis-6.zip',
  'part17-biblia-exodo-1.zip','part18-biblia-exodo-2.zip',
  'part19-biblia-exodo-3.zip','part20-biblia-exodo-4.zip',
  'part21-biblia-exodo-5.zip',
]);

// Arquivos da raiz que nunca vêm do zip (o servidor em execução).
const PROTECTED_ROOT_FILES = new Set([
  'server.js',
  'package.json',
  'package-lock.json',
  'extract-parts.js',
]);

function loadMarker() {
  try {
    return JSON.parse(fs.readFileSync(MARKER_FILE, 'utf8'));
  } catch (e) {
    return {};
  }
}

function saveMarker(marker) {
  fs.writeFileSync(MARKER_FILE, JSON.stringify(marker, null, 2), 'utf8');
}

// Lê um zip (store/deflate) só com módulos nativos do Node.
function unzipBuffer(buf, zipName) {
  // Acha o registro de fim do diretório central (PK\x05\x06).
  let eocd = -1;
  const min = Math.max(0, buf.length - 65557);
  for (let i = buf.length - 22; i >= min; i--) {
    if (buf.readUInt32LE(i) === 0x06054b50) { eocd = i; break; }
  }
  if (eocd === -1) throw new Error(zipName + ': não é um zip válido (fim do diretório central não encontrado).');
  const totalEntries = buf.readUInt16LE(eocd + 10);
  const cdOffset = buf.readUInt32LE(eocd + 16);
  const files = [];
  let p = cdOffset;
  for (let n = 0; n < totalEntries; n++) {
    if (buf.readUInt32LE(p) !== 0x02014b50) throw new Error(zipName + ': diretório central corrompido.');
    const method = buf.readUInt16LE(p + 10);
    const compSize = buf.readUInt32LE(p + 20);
    const fileSize = buf.readUInt32LE(p + 24);
    const nameLen = buf.readUInt16LE(p + 28);
    const extraLen = buf.readUInt16LE(p + 30);
    const commentLen = buf.readUInt16LE(p + 32);
    const localOffset = buf.readUInt32LE(p + 42);
    const name = buf.toString('utf8', p + 46, p + 46 + nameLen);
    files.push({ name, method, compSize, fileSize, localOffset });
    p += 46 + nameLen + extraLen + commentLen;
  }
  const out = [];
  for (const f of files) {
    const lh = f.localOffset;
    if (buf.readUInt32LE(lh) !== 0x04034b50) throw new Error(zipName + ': cabeçalho local corrompido (' + f.name + ').');
    const lhNameLen = buf.readUInt16LE(lh + 26);
    const lhExtraLen = buf.readUInt16LE(lh + 28);
    const dataStart = lh + 30 + lhNameLen + lhExtraLen;
    const comp = buf.subarray(dataStart, dataStart + f.compSize);
    let data;
    if (f.method === 0) data = Buffer.from(comp);
    else if (f.method === 8) data = zlib.inflateRawSync(comp);
    else throw new Error(zipName + ': método de compressão ' + f.method + ' não suportado (' + f.name + ').');
    if (data.length !== f.fileSize) throw new Error(zipName + ': tamanho errado após descompactar (' + f.name + ').');
    out.push({ name: f.name, data });
  }
  return out;
}

function isSafePath(name) {
  if (name.startsWith('/') || name.startsWith('\\')) return false;
  const parts = name.split('/');
  return !parts.includes('..') && !parts.includes('');
}

// Resolve o arquivo real de um zip esperado: considera o nome exato e
// todas as variantes que o GitHub cria ao subir um arquivo com nome
// repetido, com " (1)", " (2)", ... antes da extensão
// (ex.: "part10-audio-animacoes-b (1).zip"). Quando existirem várias
// variantes, usa a mais recente (maior mtimeMs; em empate, maior tamanho),
// para uma part1-site (1).zip / (2).zip mais nova vencer a
// part1-site.zip antiga. Retorna null se nenhum existir.
function resolveZipFile(zipName) {
  const base = zipName.replace(/\.zip$/i, '');
  const candidates = [zipName];
  // Nome exato + variantes numeradas conhecidas.
  for (let n = 1; n <= 5; n++) candidates.push(base + ' (' + n + ').zip');
  // Qualquer outra variante " (N)" que já esteja na pasta.
  try {
    for (const f of fs.readdirSync(ROOT)) {
      const m = f.match(new RegExp('^' + base.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ' \\((\\d+)\\)\\.zip$', 'i'));
      if (m && !candidates.includes(f)) candidates.push(f);
    }
  } catch (e) { /* sem leitura da pasta: segue com os candidatos conhecidos */ }
  let best = null;
  let bestStat = null;
  for (const name of [...new Set(candidates)]) {
    const p = path.join(ROOT, name);
    let stat;
    try { stat = fs.statSync(p); } catch (e) { continue; }
    if (!stat.isFile()) continue;
    if (!bestStat || stat.mtimeMs > bestStat.mtimeMs ||
        (stat.mtimeMs === bestStat.mtimeMs && stat.size > bestStat.size)) {
      best = name;
      bestStat = stat;
    }
  }
  return best;
}

// True se `file` é uma variante numerada " (N)" de algum zip esperado.
function isNumberedVariant(file) {
  return PARTS.some((p) => {
    const base = p.replace(/\.zip$/i, '');
    return new RegExp('^' + base.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ' \\(\\d+\\)\\.zip$', 'i').test(file);
  });
}

function extractParts() {
  const marker = loadMarker();
  const result = { extracted: [], skipped: [], missing: [] };

  // Zips esperados, na ordem, + qualquer outro part*.zip da raiz.
  // Variantes " (N)" não entram como item extra: já são resolvidas
  // junto com o zip esperado correspondente.
  const wanted = [...PARTS];
  for (const f of fs.readdirSync(ROOT)) {
    if (/^part\d+.*\.zip$/i.test(f) && !wanted.includes(f) && !EXCLUDED_PARTS.has(f) && !/^part(1[1-9]|2[01])\b/i.test(f) && !isNumberedVariant(f)) wanted.push(f);
  }

  for (const zipName of wanted) {
    const actualName = resolveZipFile(zipName);
    if (!actualName) {
      result.missing.push(zipName);
      console.log('[extracao] AVISO: ' + zipName + ' não encontrado na raiz do repositório — continuando sem ele.');
      if (zipName === 'part10-audio-animacoes-b.zip') {
        console.log('[extracao] AVISO: sem a part10, faltam os áudios anim-criacao, anim-daniel, anim-aguas e anim-tempestade; essas 4 animações mostram o aviso de áudio gravado sendo preparado (sem voz robótica).');
      }
      continue;
    }
    if (actualName !== zipName) {
      console.log('[extracao] ' + zipName + ' encontrado como "' + actualName + '" (nome com " (N)" do GitHub) — usando esse arquivo, o mais recente.');
    }
    const zipPath = path.join(ROOT, actualName);
    let stat;
    try {
      stat = fs.statSync(zipPath);
    } catch (e) {
      result.missing.push(zipName);
      console.log('[extracao] AVISO: ' + actualName + ' não pôde ser lido — continuando sem ele.');
      continue;
    }
    const fingerprint = { size: stat.size, mtimeMs: stat.mtimeMs };
    const prev = marker[actualName];
    if (prev && prev.size === fingerprint.size && prev.mtimeMs === fingerprint.mtimeMs) {
      result.skipped.push(actualName);
      console.log('[extracao] ' + actualName + ' já extraído antes — pulando.');
      continue;
    }
    console.log('[extracao] Extraindo ' + actualName + ' (' + (stat.size / 1048576).toFixed(1) + ' MB)...');
    const entries = unzipBuffer(fs.readFileSync(zipPath), actualName);
    let count = 0;
    for (const entry of entries) {
      if (entry.name.endsWith('/')) continue; // pasta
      if (!isSafePath(entry.name)) {
        console.log('[extracao] AVISO: caminho inseguro ignorado em ' + actualName + ': ' + entry.name);
        continue;
      }
      if (!entry.name.includes('/') && PROTECTED_ROOT_FILES.has(entry.name)) {
        console.log('[extracao] Pulando arquivo protegido da raiz: ' + entry.name);
        continue;
      }
      const dest = path.join(ROOT, entry.name);
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      fs.writeFileSync(dest, entry.data);
      count++;
    }
    marker[actualName] = fingerprint;
    saveMarker(marker);
    result.extracted.push(actualName);
    console.log('[extracao] ' + actualName + ': ' + count + ' arquivo(s) extraído(s).');
  }
  return result;
}

if (require.main === module) {
  try {
    const r = extractParts();
    if (r.missing.length) console.log('[extracao] Faltando ' + r.missing.length + ' zip(s): ' + r.missing.join(', ') + ' — o site sobe mesmo assim, com o que já foi extraído.');
    console.log('[extracao] Pronto. Extraídos: ' + r.extracted.length + ', já estavam: ' + r.skipped.length + ', faltando: ' + r.missing.length + '.');
  } catch (e) {
    console.error('[extracao] ERRO: ' + e.message);
    process.exit(1);
  }
}

module.exports = { extractParts };
