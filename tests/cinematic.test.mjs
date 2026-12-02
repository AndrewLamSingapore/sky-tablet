import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('../', import.meta.url);
const html = readFileSync(new URL('../experience.html', import.meta.url), 'utf8');
const script = readFileSync(new URL('../cinematic-experience.js', import.meta.url), 'utf8');
const page = readFileSync(new URL('../heritage.html', import.meta.url), 'utf8');

test('public experience has no WebGL, Three.js or canvas rendering path', () => {
  assert.doesNotMatch(html + script, /THREE\.|new WebGLRenderer|<canvas\b|\/vendor\/three/);
  assert.match(html, /<script src="\/cinematic-experience\.js" defer><\/script>/);
  assert.match(page, /<iframe id="experience" src="\/experience\.html"/);
});

test('every scene has a distinct accessible visual layer and a still-image fallback', () => {
  const views = [...html.matchAll(/class="scene(?: active)?" data-view="([^"]+)"/g)].map(match => match[1]);
  assert.deepEqual(views, ['gate', 'gardens', 'temple', 'sky', 'tablet']);
  for (const view of views) assert.match(script, new RegExp(`\\b${view}: \\{title:`));
  for (const asset of [
    'assets/films/ishtar-gate.mp4', 'assets/films/hanging-gardens.mp4',
    'assets/cinematic/ishtar-gate-still.webp', 'assets/cinematic/gardens-still.webp',
    'sky-atmosphere.webp'
  ]) assert.ok(statSync(join(root.pathname, asset)).size > 1000, asset);
  assert.match(html, /prefers-reduced-motion:reduce/);
  assert.match(script, /video\.dataset\.failed = 'true'/);
});

test('the cinematic journey retains a deliberate tablet pause and clear historical limits', () => {
  assert.match(script, /\{view: 'tablet', pause: true\}/);
  assert.match(script, /function continueJourney\(\)/);
  assert.match(html, /id="tabletPrompts"/);
  assert.match(html, /not a dated astronomical chart/);
  assert.match(html, /not a transcription of an excavated tablet/);
  for (const id of ['start','free','wideSky','templeView','home','evidence','connect','stoneHint','continueJourney','closeTablet']) {
    assert.match(html, new RegExp(`id="${id}"`));
  }
});

test('scene exploration supports swipes, keyboard input and original audio controls', () => {
  assert.match(script, /Math\.abs\(dx\) > 48/);
  assert.match(script, /ArrowLeft/);
  assert.match(script, /ArrowRight/);
  assert.match(page, /id="skySound"/);
  assert.match(page, /cinematic-score\.js/);
});

test('the image-led player starts in still mode and makes film motion opt-in', () => {
  assert.match(html, /data-media="still"/);
  assert.match(html, /id="mediaMode"/);
  assert.doesNotMatch(html, /<video[^>]*\bautoplay\b/);
  assert.match(script, /let filmMotion = false/);
  assert.match(script, /!reducedMotion && filmMotion/);
  assert.match(script, /root\.dataset\.media = filmMotion/);
});
test('master artwork pack integration is all or none', () => {
  const build = readFileSync(new URL('../scripts/build.mjs', import.meta.url), 'utf8');
  assert.match(build, /masterStatus\.some\(Boolean\) && !masterStatus\.every\(Boolean\)/);
  assert.match(build, /Master artwork pack not present/);
});
