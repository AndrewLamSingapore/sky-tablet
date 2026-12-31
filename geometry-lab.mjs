import {mountFeedback} from './vendor/task-feedback/web.mjs';
/** Local educational geometry; shared rounded references match labs/cloud/pyramid_lab.py. */
export const REFERENCES = Object.freeze({ polarRadiusKm: 6356.8, equatorialCircumferenceKm: 40075 });
export function compareGeometry(height, side, scale) {
  if (![height, side, scale].every(v => Number.isFinite(v) && v > 0)) throw new RangeError('Enter finite positive values.');
  const radius = height * scale / 1000, perimeter = 4 * side * scale / 1000;
  const exactRadiusScale = REFERENCES.polarRadiusKm / (height / 1000);
  const exactPerimeterScale = REFERENCES.equatorialCircumferenceKm / (4 * side / 1000);
  if (![radius, perimeter, exactRadiusScale, exactPerimeterScale].every(v => Number.isFinite(v) && v > 0)) throw new RangeError('Unsupported numeric range.');
  return {
    scaled_height_km: radius, scaled_perimeter_km: perimeter,
    polar_radius_difference_percent: Math.abs(radius / REFERENCES.polarRadiusKm - 1) * 100,
    equatorial_circumference_difference_percent: Math.abs(perimeter / REFERENCES.equatorialCircumferenceKm - 1) * 100,
    radius_exact_scale: exactRadiusScale, perimeter_exact_scale: exactPerimeterScale
  };
}
export function geometryCopy(lang = 'en') {
  const zh = lang === 'zh-CN';
  const fmt = n => n.toLocaleString(zh ? 'zh-CN' : 'en-US', { maximumFractionDigits: 2 });
  return {
    distance: n => fmt(n) + (zh ? ' 公里' : ' km'),
    differences: r => zh ? '绝对相对误差：' + fmt(r.polar_radius_difference_percent) + '% 和 ' + fmt(r.equatorial_circumference_difference_percent) + '%。' : 'Absolute relative differences: ' + fmt(r.polar_radius_difference_percent) + '% and ' + fmt(r.equatorial_circumference_difference_percent) + '%.',
    fit: r => zh ? '仅拟合高度的比例系数：' + fmt(r.radius_exact_scale) + ' · 仅拟合周长的比例系数：' + fmt(r.perimeter_exact_scale) + '。这些是拟合值，不是独立预测。' : 'Scale fitting height alone: ' + fmt(r.radius_exact_scale) + ' · Scale fitting perimeter alone: ' + fmt(r.perimeter_exact_scale) + '. These are fitted values, not independent predictions.',
    invalid: zh ? '请输入规定范围内的有效正数。' : 'Enter valid positive values within the listed ranges.'
  };
}
if (typeof document !== 'undefined') {
  const copy = geometryCopy(document.documentElement.lang);
  const ids = ['height', 'side', 'scale'];
  const fields = ids.map(id => document.getElementById(id));
  const out = [document.getElementById('radius'), document.getElementById('circ')];
  const err = document.getElementById('error');
  const feedback = mountFeedback(err);
  const locale = document.documentElement.lang;
  const exact = document.getElementById('scale-controls');
  function calculate() {
    try {
      if (fields.some(el => !el.validity.valid)) throw new RangeError('Invalid field');
      const [h, s, k] = fields.map(el => el.valueAsNumber);
      const r = compareGeometry(h, s, k);
      out[0].textContent = copy.distance(r.scaled_height_km);
      out[1].textContent = copy.distance(r.scaled_perimeter_km);
      feedback.update({state:'completed',locale,result:copy.differences(r)});
      exact.textContent = copy.fit(r);
    } catch {
      out.forEach(el => el.textContent = '—');
      feedback.update({state:'needs_input',locale,failure:copy.invalid});
      exact.textContent = '';
    }
  }
  fields.forEach(el => el.addEventListener('input', calculate));
  calculate();
}
