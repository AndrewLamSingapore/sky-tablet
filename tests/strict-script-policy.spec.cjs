const {test,expect}=require('@playwright/test');
const scriptTypes = new Set(['','text/javascript','application/javascript','module']);
test('strict script policy keeps static and generated public experiences functional',async({page})=>{
  test.setTimeout(120000);
  const errors=[],violations=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.exposeFunction('__recordSkyPolicyViolation',detail=>violations.push(detail));
  await page.addInitScript(()=>{
    document.addEventListener('securitypolicyviolation',e=>{
      if(e.disposition==='enforce' && e.effectiveDirective.startsWith('script-src'))
        window.__recordSkyPolicyViolation({directive:e.effectiveDirective,document:location.pathname});
    });
  });
  const paths=['/','/geometry-zh.html','/heritage.html','/experience.html','/interpretation-lens.html','/base-60.html','/royal-game-of-ur.html','/sources.html','/notes.html','/scored-shell.html','/babylon-film.html','/research/index.html','/research/evidence.html','/research/graph.html','/research/atlas-graph.html','/research/observatory.html','/research/academy.html'];
  for(const path of paths){
    const response=await page.request.get(path,{maxRedirects:0});
    expect(response?.status(),path).toBe(200);
    const csp=response.headers()['content-security-policy'];
    const scriptDirective=csp.split(';').map(x=>x.trim()).find(x=>x.startsWith('script-src '));
    expect(scriptDirective,path).toBe("script-src 'self'");
    expect(csp,path).toContain("script-src-attr 'none'");
    await page.goto(path,{waitUntil:'domcontentloaded'});
    if(path==='/scored-shell.html') await page.waitForURL(url=>url.pathname==='/',{waitUntil:'domcontentloaded'});
    else expect(new URL(page.url()).pathname,path).toBe(path);
    const scripts=await page.locator('script').evaluateAll(nodes=>nodes.map(n=>({type:(n.getAttribute('type')||'').toLowerCase(),src:n.getAttribute('src'),body:n.textContent.trim().length})));
    expect(scripts.filter(s=>scriptTypes.has(s.type)&&!s.src&&s.body),path).toEqual([]);
    if(path==='/research/graph.html'||path==='/research/atlas-graph.html'){
      await expect(page.locator('#nodes button').first()).toBeVisible();
      await page.locator('#kind').selectOption('claim');
      await expect(page.locator('#nodes button').first()).toBeVisible();
      await page.locator('#nodes button').first().click();
      await expect(page.locator('#detail')).not.toBeEmpty();
    }
    if(path==='/research/observatory.html'){
      await expect(page.locator('#plot path')).toHaveCount(1);
      await page.locator('[data-epoch="-2800"]').click();
      await expect(page.locator('#year')).toContainText('-2800');
    }
    if(path==='/research/academy.html'){
      await page.locator('input[type=radio]').first().check();
      await page.getByRole('button',{name:'Check answers'}).click();
      await expect(page.locator('#score')).toContainText('/ 6');
      await expect(page.locator('#feedback1')).toHaveText('Unanswered. Select an answer to receive feedback.');
      await page.locator('input[name="q0"][value="1"]').check();
      await expect(page.locator('#score')).toBeEmpty();
      await expect(page.locator('#feedback0')).toBeEmpty();
      await page.getByRole('button',{name:'Check answers'}).click();
      await expect(page.locator('#score')).toContainText('1 / 6');
      await expect(page.locator('#feedback0')).toContainText('Correct.');
      await page.getByRole('button',{name:'Reset'}).click();
      await expect(page.locator('#score')).toBeEmpty();
      await expect(page.locator('#feedback0')).toBeEmpty();
    }
  }
  expect(errors).toEqual([]);
  expect(violations).toEqual([]);
});

test('learning checklist reports failed saves and preserves unreadable progress',async({page})=>{
  const key='sky-tablet-lens-v2-checklist';
  await page.goto('/interpretation-lens.html');
  await page.evaluate(key=>localStorage.setItem(key,'{invalid'),key);
  await page.reload();
  await expect(page.locator('#progress')).toContainText('Saved progress could not be read');
  await page.locator('[data-id="observe"]').check();
  await expect(page.locator('#progress')).toContainText('Changes are not saved');
  expect(await page.evaluate(key=>localStorage.getItem(key),key)).toBe('{invalid');
  await page.getByRole('button',{name:'Reset my checklist'}).click();
  await expect(page.locator('#progress')).toHaveText('0 of 4 stages completed.');
  expect(await page.evaluate(key=>localStorage.getItem(key),key)).toBeNull();
  await page.evaluate(()=>{
    const original=Storage.prototype.setItem;
    Storage.prototype.setItem=function(key,value){
      if(key==='sky-tablet-lens-v2-checklist') throw new DOMException('Quota exceeded','QuotaExceededError');
      return original.call(this,key,value);
    };
  });
  await page.locator('[data-id="observe"]').check();
  await expect(page.locator('#progress')).toContainText('Changes are not saved');
  await page.reload();
  await expect(page.locator('[data-id="observe"]')).not.toBeChecked();
  await page.locator('[data-id="calculate"]').check();
  await page.reload();
  await expect(page.locator('[data-id="calculate"]')).toBeChecked();
});
