/* Varanda Gospel — servidor (Render, Node + Express)
   Serve a página em public/ e guarda, num arquivo JSON,
   as visitas e os resultados do quiz (nome, @, pontos).
   O painel do dono só abre com o código definido na
   variável de ambiente OWNER_CODE do Render. */
const express = require('express');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// Extrai as partes do site (part1..part10.zip na raiz do repositório)
// para public/index.html e public/audio/... — sem passo manual.
// Se um zip faltar, só registra aviso e o site sobe com o que já tem.
try {
  require('./extract-parts').extractParts();
} catch (e) {
  console.error('[extracao] AVISO: não foi possível extrair as partes: ' + e.message + ' — o site sobe com os arquivos já presentes.');
}

const app = express();
const PORT = process.env.PORT || 3000;
const DATA_FILE = path.join(__dirname, 'data', 'db.json');
const OWNER_CODE = process.env.OWNER_CODE || '';

app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));
app.use(express.static(__dirname));
app.get('/', (req, res) => {
  const pub = path.join(__dirname, 'public', 'index.html');
  const root = path.join(__dirname, 'index.html');
  res.sendFile(fs.existsSync(pub) ? pub : root);
});

function loadDb() {
  try {
    const raw = fs.readFileSync(DATA_FILE, 'utf8');
    const db = JSON.parse(raw);
    if (typeof db.visits !== 'number') db.visits = 0;
    if (!Array.isArray(db.results)) db.results = [];
    if (!Array.isArray(db.conversas)) db.conversas = [];
    return db;
  } catch (e) {
    return { visits: 0, results: [], conversas: [] };
  }
}

function saveDb(db) {
  fs.mkdirSync(path.dirname(DATA_FILE), { recursive: true });
  fs.writeFileSync(DATA_FILE, JSON.stringify(db, null, 2), 'utf8');
}

// Contar uma visita (chamado uma vez por carregamento da página)
app.post('/api/visit', (req, res) => {
  const db = loadDb();
  db.visits += 1;
  saveDb(db);
  res.json({ ok: true, visits: db.visits });
});

// Registrar resultado do quiz: { name, at, points, kind: 'certificado'|'diploma' }
app.post('/api/quiz-result', (req, res) => {
  const { name, at, points, kind } = req.body || {};
  if (!name || typeof points !== 'number' || (kind !== 'certificado' && kind !== 'diploma')) {
    return res.status(400).json({ ok: false, error: 'Dados incompletos.' });
  }
  const db = loadDb();
  db.results.push({
    name: String(name).slice(0, 80),
    at: String(at || '').slice(0, 80),
    points,
    kind,
    date: new Date().toISOString()
  });
  saveDb(db);
  res.json({ ok: true });
});

// Painel do dono — só com o código certo (OWNER_CODE no Render)
app.get('/api/owner', (req, res) => {
  if (!OWNER_CODE) {
    return res.status(503).json({ ok: false, error: 'Código do dono não configurado no servidor (OWNER_CODE).' });
  }
  if (req.query.code !== OWNER_CODE) {
    return res.status(403).json({ ok: false, error: 'Código incorreto.' });
  }
  const db = loadDb();
  const certificados = db.results.filter(r => r.kind === 'certificado');
  const diplomas = db.results.filter(r => r.kind === 'diploma');
  res.json({ ok: true, visits: db.visits, total: db.results.length, certificados, diplomas });
});

// Contador público (só o número, sem nomes)
app.get('/api/stats', (req, res) => {
  const db = loadDb();
  res.json({ ok: true, visits: db.visits });
});


// ---- Linha de Transmissão PRIVADA ----
// Cada conversa é só entre o visitante e o Profeta Mateus. O visitante
// recebe um código secreto (token) guardado no aparelho dele; sem o token
// ninguém lê a conversa. O dono lê/responde só com o OWNER_CODE.
const transUltimoEnvio = new Map(); // ip -> timestamp (anti-spam simples)
function transLimite(req, res) {
  const agora = Date.now();
  const ultimo = transUltimoEnvio.get(req.ip) || 0;
  if (agora - ultimo < 3000) {
    res.status(429).json({ ok: false, error: 'Espere um pouquinho e tente de novo.' });
    return false;
  }
  transUltimoEnvio.set(req.ip, agora);
  return true;
}
function transPublica(c) {
  return { id: c.id, nome: c.nome, criadaEm: c.criadaEm, mensagens: c.mensagens };
}

// Visitante abre conversa: { nome, texto } -> { id, token }
app.post('/api/transmissao/conversas', (req, res) => {
  if (!transLimite(req, res)) return;
  const nome = String((req.body || {}).nome || '').trim().slice(0, 60);
  const texto = String((req.body || {}).texto || '').trim().slice(0, 1000);
  if (!nome || !texto) return res.status(400).json({ ok: false, error: 'Escreva seu nome e a sua pergunta.' });
  const db = loadDb();
  const conversa = {
    id: crypto.randomBytes(9).toString('hex'),
    token: crypto.randomBytes(24).toString('hex'),
    nome,
    criadaEm: new Date().toISOString(),
    mensagens: [{ de: 'visitante', texto, data: new Date().toISOString() }]
  };
  db.conversas.push(conversa);
  saveDb(db);
  res.json({ ok: true, id: conversa.id, token: conversa.token });
});

// Visitante lê a própria conversa (precisa do token secreto)
app.get('/api/transmissao/conversas/:id', (req, res) => {
  const db = loadDb();
  const c = db.conversas.find(x => x.id === req.params.id);
  if (!c || req.query.token !== c.token) {
    return res.status(403).json({ ok: false, error: 'Conversa não encontrada.' });
  }
  res.json({ ok: true, nome: c.nome, mensagens: c.mensagens });
});

// Visitante manda outra mensagem na própria conversa
app.post('/api/transmissao/conversas/:id/mensagens', (req, res) => {
  if (!transLimite(req, res)) return;
  const texto = String((req.body || {}).texto || '').trim().slice(0, 1000);
  if (!texto) return res.status(400).json({ ok: false, error: 'Escreva a mensagem.' });
  const db = loadDb();
  const c = db.conversas.find(x => x.id === req.params.id);
  if (!c || (req.body || {}).token !== c.token) {
    return res.status(403).json({ ok: false, error: 'Conversa não encontrada.' });
  }
  c.mensagens.push({ de: 'visitante', texto, data: new Date().toISOString() });
  saveDb(db);
  res.json({ ok: true, mensagens: c.mensagens });
});

// Dono: lista todas as conversas (só com OWNER_CODE)
app.get('/api/owner/transmissao', (req, res) => {
  if (!OWNER_CODE) return res.status(503).json({ ok: false, error: 'Código do dono não configurado no servidor (OWNER_CODE).' });
  if (req.query.code !== OWNER_CODE) return res.status(403).json({ ok: false, error: 'Código incorreto.' });
  const db = loadDb();
  const conversas = db.conversas.slice().reverse().map(transPublica);
  res.json({ ok: true, conversas });
});

// Dono: responde numa conversa (só aquela pessoa vê)
app.post('/api/owner/transmissao/:id/responder', (req, res) => {
  if (!OWNER_CODE) return res.status(503).json({ ok: false, error: 'Código do dono não configurado no servidor (OWNER_CODE).' });
  if ((req.body || {}).code !== OWNER_CODE) return res.status(403).json({ ok: false, error: 'Código incorreto.' });
  const texto = String((req.body || {}).texto || '').trim().slice(0, 1000);
  if (!texto) return res.status(400).json({ ok: false, error: 'Escreva a resposta.' });
  const db = loadDb();
  const c = db.conversas.find(x => x.id === req.params.id);
  if (!c) return res.status(404).json({ ok: false, error: 'Conversa não encontrada.' });
  c.mensagens.push({ de: 'profeta', texto, data: new Date().toISOString() });
  saveDb(db);
  res.json({ ok: true, mensagens: c.mensagens });
});

app.get('/health', (req, res) => res.json({ ok: true }));

app.listen(PORT, () => console.log('Varanda Gospel no ar na porta ' + PORT));
