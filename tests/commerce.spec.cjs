const {test,expect}=require('@playwright/test');
test('Genesis three wings are navigable and collections are non-transactional',async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/');
  await expect(page.getByRole('heading',{name:'Project Genesis',exact:true})).toBeVisible();
  const nav=page.getByRole('navigation',{name:'Main'});
  await nav.getByRole('link',{name:'Research',exact:true}).click();
  await expect(page.getByRole('heading',{name:'Six frontiers'})).toBeVisible();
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
