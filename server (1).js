/* Varanda Gospel — servidor (Render, Node + Express)
   Serve a página em public/ e guarda, num arquivo JSON,
   as visitas e os resultados do quiz (nome, @, pontos).
   O painel do dono só abre com o código definido na
   variável de ambiente OWNER_CODE do Render. */
const express = require('express');
const fs = require('fs');
const path = require('path');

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
    return db;
  } catch (e) {
    return { visits: 0, results: [] };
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

app.get('/health', (req, res) => res.json({ ok: true }));

app.listen(PORT, () => console.log('Varanda Gospel no ar na porta ' + PORT));
