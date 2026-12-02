const {test,expect}=require('@playwright/test');
test('Genesis three wings are navigable and collections are non-transactional',async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/');
  await expect(page.getByRole('heading',{name:'Project Genesis',exact:true})).toBeVisible();
  const nav=page.getByRole('navigation',{name:'Main'});
  await nav.getByRole('link',{name:'Programmes',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Research frontiers'})).toBeVisible();
  await nav.getByRole('link',{name:'Collections',exact:true}).click();
  await expect(page.getByText(/Nothing is available for purchase/)).toBeVisible();
  await expect(page.getByRole('button',{name:/buy|checkout|preorder/i})).toHaveCount(0);
  await nav.getByRole('link',{name:'Experience',exact:true}).click();
  await expect(page.getByRole('link',{name:'Explore base-60'})).toHaveAttribute('href','/base-60.html');
  await page.getByRole('link',{name:'Enter the cinematic journey'}).click();
  await expect(page.locator('#experience')).toBeVisible();
  expect(errors).toEqual([]);
});
test('pyramid calculator updates and rejects invalid data',async({page})=>{
  await page.goto('/');
  await expect(page.locator('#radius')).toHaveText('6,328.8 km');
  await expect(page.locator('#circ')).toHaveText('39,795.84 km');
  await page.getByLabel('Scale factor').fill('40000');
  await expect(page.locator('#radius')).toHaveText('5,860 km');
  await page.getByLabel('Pyramid height (m)').fill('0');
  await expect(page.locator('#radius')).toHaveText('—');
  await expect(page.locator('#error')).toContainText('Enter valid positive values');
});
test('legacy deep link keeps the tablet encounter',async({page})=>{
  await page.goto('/?scene=tablet');
  await expect(page).toHaveURL(/heritage\.html\?scene=tablet/);
  await expect(page.frameLocator('#experience').locator('#mode')).toHaveText('TABLET ENCOUNTER');
});

test('public research centre links resolve and graph and Observatory are interactive',async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/');
  await page.getByRole('navigation',{name:'Main'}).getByRole('link',{name:'Research centre',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Research in the open.'})).toBeVisible();
  for(const [route,heading] of [['evidence.html','Operation 43,200'],['graph.html','Explore the evidence.'],['observatory.html','The changing north.'],['api.html','Inspect the research data.']]){
    await page.goto('/research/'+route);
    await expect(page.getByRole('heading',{name:heading,exact:true})).toBeVisible();
    await expect(page.getByRole('navigation',{name:'Research navigation'})).toBeVisible();
  }
  await page.goto('/research/graph.html');
  await page.locator('#query').fill('Keenan');
  await expect(page.locator('#matches')).toHaveText('2 matching records');
  await page.goto('/research/observatory.html');
  await page.getByRole('button',{name:'J2000',exact:true}).click();
  await expect(page.locator('#closest')).toHaveText('Polaris');
  await expect(page.locator('#angles tr')).toHaveCount(3);
  expect(errors).toEqual([]);
});

test('V6 atlas preserves provenance and expanded graph is navigable',async({page})=>{
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('/research/index.html');
 await page.getByRole('link',{name:'Enter the Scientific Discovery Atlas'}).click();
 await expect(page.getByRole('heading',{name:'Seven research programmes.'})).toBeVisible();
 await expect(page.locator('article.panel')).toHaveCount(7);
 await expect(page.getByRole('link',{name:'Read source',exact:true})).toHaveCount(6);
 await page.getByRole('link',{name:'Explore the expanded knowledge graph'}).click();
 await page.locator('#query').fill('A01-S');
 await expect(page.locator('#matches')).toHaveText('1 matching records');
 expect(errors).toEqual([]);
});
