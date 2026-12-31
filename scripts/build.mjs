import { cp, mkdir, copyFile, rm, readFile, writeFile, stat } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
const pages = ['babylon-film.html', 'index.html', 'geometry-zh.html', 'heritage.html', 'experience.html', 'interpretation-lens.html', 'base-60.html', 'royal-game-of-ur.html', 'sources.html', 'notes.html', 'scored-shell.html'];
await rm('public', {recursive:true, force:true});
await mkdir('public', {recursive:true});
for (const file of [...pages, 'geometry-lab.mjs', 'legacy-scene.js', 'cinematic-experience.js', 'cinematic-score.js', 'authority-family.css', 'editorial.css', 'robots.txt', 'sitemap.xml', 'llms.txt', 'googleaae2737458b66300.html', 'sky-atmosphere.webp']) await copyFile(file, `public/${file}`);
await cp('assets', 'public/assets', {recursive:true});
await cp('vendor/task-feedback', 'public/vendor/task-feedback', {recursive:true});
console.log('Built Sky Tablet discovery preview and preserved cinematic heritage.');

// Master illustrations are an atomic asset pack. Existing media stays usable when absent.
const masterNames = ['gate', 'gardens', 'temple', 'sky'];
const masterDir = 'assets/cinematic/master';
const masterStatus = await Promise.all(masterNames.map(async name => {
  try {
    const path = `${masterDir}/${name}.webp`;
    const file = await stat(path);
    const bytes = await readFile(path);
    if (!file.isFile() || file.size < 1000 || bytes.toString('ascii', 0, 4) !== 'RIFF' || bytes.toString('ascii', 8, 12) !== 'WEBP') throw new Error(`Invalid master artwork: ${path}`);
    return true;
  } catch (error) {
    if (error.code === 'ENOENT') return false;
    throw error;
  }
}));
if (masterStatus.some(Boolean) && !masterStatus.every(Boolean)) throw new Error('Master artwork pack is incomplete; provide all four WebP files or none.');
if (masterStatus.every(Boolean)) {
  const path = 'public/experience.html';
  let html = await readFile(path, 'utf8');
  // Override still backgrounds only; existing film footage and original posters are preserved.
  const rules = masterNames.map(name => `.scene[data-view="${name}"]{background-image:url('/assets/cinematic/master/${name}.webp');background-position:center}`).join('\n');
  html = html.replace('</style>', `\n${rules}\n.scene[data-view="tablet"]{background-image:url('/assets/cinematic/master/gardens.webp')}\n</style>`);
  await writeFile(path, html);
  console.log('Integrated four master illustrations into the published still-artwork mode.');
} else {
  console.log('Master artwork pack not present; using verified existing stills.');
}

// Fail closed if the public research pages cannot be generated from their versioned sources.
execFileSync('python3', ['labs/public/publish.py','public'], {stdio:'inherit',env:{...process.env,PYTHONDONTWRITEBYTECODE:'1'}});
console.log('Built public Genesis research centre, interactive labs and read-only JSON snapshots.');

// Enforce same-origin scripts on static and generated research pages alike.
execFileSync('python3', ['scripts/externalize-public-scripts.py', 'public'], {stdio:'inherit'});
