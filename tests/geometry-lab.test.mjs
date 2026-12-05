import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { compareGeometry, geometryCopy } from '../geometry-lab.mjs';
test('local geometry matches owning Python reference for changed inputs', () => {
  const saved = globalThis.fetch;
  globalThis.fetch = () => { throw Error('network forbidden'); };
  try {
    for (const [h,s,k] of [[146.5,230.3,43200],[146.5,230.3,40000],[100,200,50000],[200,150,12345]]) {
      const js = compareGeometry(h,s,k);
      const py = JSON.parse(execFileSync('python3',['labs/cloud/pyramid_lab.py','--height',String(h),'--side',String(s),'--scale',String(k)],{encoding:'utf8'}));
      for (const key of ['scaled_height_km','scaled_perimeter_km','polar_radius_difference_percent','equatorial_circumference_difference_percent']) assert.ok(Math.abs(js[key]-py[key]) < 1e-9,key);
      assert.ok(Math.abs(h*js.radius_exact_scale/1000-6356.8)<1e-9);
      assert.ok(Math.abs(4*s*js.perimeter_exact_scale/1000-40075)<1e-9);
    }
    for (const args of [[0,230,43200],[146,-1,43200],[146,230,Infinity],[NaN,230,43200],[1e308,1e308,1e308]]) assert.throws(()=>compareGeometry(...args));
  } finally { globalThis.fetch = saved; }
});

test('Chinese presentation preserves the shared scientific results and limits', () => {
 const r=compareGeometry(146.5,230.3,43200), en=geometryCopy('en'), zh=geometryCopy('zh-CN');
 assert.match(en.distance(r.scaled_height_km),/6,328\.8 km/);
 assert.match(zh.distance(r.scaled_height_km),/6,328\.8 公里/);
 assert.match(zh.fit(r),/不是独立预测/);
 assert.match(zh.invalid,/有效正数/);
});
