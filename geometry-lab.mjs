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
if (typeof document !== 'undefined') {
  const ids = ['height', 'side', 'scale'];
  const fields = ids.map(id => document.getElementById(id));
  const out = [document.getElementById('radius'), document.getElementById('circ')];
  const err = document.getElementById('error');
  const exact = document.getElementById('scale-controls');
  const fmt = n => n.toLocaleString('en-US', { maximumFractionDigits: 2 });
  function calculate() {
    try {
      if (fields.some(el => !el.validity.valid)) throw new RangeError('Invalid field');
      const [h, s, k] = fields.map(el => el.valueAsNumber);
      const r = compareGeometry(h, s, k);
      out[0].textContent = fmt(r.scaled_height_km) + ' km';
      out[1].textContent = fmt(r.scaled_perimeter_km) + ' km';
      err.textContent = 'Absolute relative differences: ' + fmt(r.polar_radius_difference_percent) + '% and ' + fmt(r.equatorial_circumference_difference_percent) + '%.';
      exact.textContent = 'Scale fitting height alone: ' + fmt(r.radius_exact_scale) + ' · Scale fitting perimeter alone: ' + fmt(r.perimeter_exact_scale) + '. These are fitted values, not independent predictions.';
    } catch {
      out.forEach(el => el.textContent = '—');
      err.textContent = 'Enter valid positive values within the listed ranges.';
      exact.textContent = '';
    }
  }
  fields.forEach(el => el.addEventListener('input', calculate));
  calculate();
}
