import { cp, mkdir, copyFile, rm } from 'node:fs/promises';
const pages = ['babylon-film.html', 'index.html', 'experience.html', 'interpretation-lens.html', 'base-60.html', 'royal-game-of-ur.html', 'sources.html', 'notes.html', 'scored-shell.html'];
await rm('public', {recursive:true, force:true});
await mkdir('public', {recursive:true});
for (const file of [...pages, 'cinematic-experience.js', 'cinematic-score.js', 'cinematic-score-loader.js', 'authority-family.css', 'editorial.css', 'robots.txt', 'sitemap.xml', 'sky-atmosphere.webp']) await copyFile(file, `public/${file}`);
await cp('assets', 'public/assets', {recursive:true});
console.log('Built static cinematic site with pre-rendered scenes and no WebGL dependency.');
