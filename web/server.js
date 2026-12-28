const express = require('express');
const os = require('node:os');
const fs = require('node:fs');
const app = express();
const page = fs.readFileSync('index.html', 'utf8');
app.get('/', async (req, res) => {
  res.set('X-Instance', os.hostname());
  try {
    const result = await fetch(process.env.API_URL + '/data', {signal: AbortSignal.timeout(4000)});
    if (!result.ok) throw Error('API indisponible');
    const version = (await result.json()).postgres_version.match(/^PostgreSQL [0-9.]+/)[0];
    res.send(page.replace('{{db}}', version).replace('{{node}}', os.hostname()));
  } catch (error) {
    console.error(error.message);
    res.status(503).send('Connexion à la base indisponible');
  }
});
app.listen(80, () => console.log('Web server listening on port 80'));
