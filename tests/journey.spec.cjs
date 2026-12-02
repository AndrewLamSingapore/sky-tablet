const {test,expect}=require('@playwright/test');
test('malformed note fragments recover to the list and allow normal navigation',async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/notes.html#%');
  await expect(page.getByRole('heading',{name:'Notes from the build'})).toBeVisible();
  await page.locator('#cards a').first().click();
  await expect(page.locator('#article-body h1')).toBeVisible();
  await page.getByRole('button',{name:'Back to notes'}).click();
  await expect(page.getByRole('heading',{name:'Notes from the build'})).toBeVisible();
  expect(errors).toEqual([]);
});
test('public notes and learning pages work independently from the cinematic player',async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('/notes.html?from=tablet#001');
  await expect(page.locator('#article-body h1')).toBeVisible();
  await expect(page.locator('#return-to-scene')).toHaveAttribute('href','/heritage.html?scene=tablet');
  await page.goto('/interpretation-lens.html');
  await page.getByRole('link',{name:'Read the mathematics article →'}).click();
  await expect(page.locator('h1')).toContainText('Base-60');
  await page.getByRole('link',{name:'Sources',exact:true}).click();
  await expect(page.locator('h1')).toHaveText('Historical source library');
  expect(errors).toEqual([]);
});
test('cinematic tablet encounter works on desktop and mobile without a graphics engine',async({page})=>{
  const errors=[],external=[];page.on('pageerror',e=>errors.push(e.message));
  page.on('request',r=>{if(r.url().includes('jsdelivr'))external.push(r.url())});
  await page.goto('/heritage.html?scene=tablet');
  const scene=page.frameLocator('#experience');
  await expect(scene.locator('.scene[data-view="tablet"]')).toHaveClass(/active/);
  await expect(scene.locator('#mode')).toHaveText('TABLET ENCOUNTER');
  await scene.locator('#stoneHint').click();
  await expect(scene.getByRole('dialog')).toBeVisible();
  await scene.getByRole('link',{name:'Play the Royal Game of Ur ↗'}).click();
  await expect(page.locator('h1')).toHaveText('The Royal Game of Ur');
  await page.getByRole('link',{name:'← Return to Sky Tablet'}).click();
  await expect(page.frameLocator('#experience').locator('#mode')).toHaveText('TABLET ENCOUNTER',{timeout:45000});
  expect(external).toEqual([]);expect(errors).toEqual([]);
});

test('cinematic scenes change from touch-like swipe and keyboard exploration',async({page})=>{
  const errors=[];page.on('pageerror',error=>errors.push(error.message));
  await page.goto('/heritage.html');
  const scene=page.frameLocator('#experience');
  await scene.locator('#free').click();
  await expect(scene.locator('#world')).toHaveAttribute('data-mode','explore');
  const canvas=scene.locator('#sceneViewport');
  await canvas.dispatchEvent('pointerdown',{pointerId:1,button:0,clientX:270,clientY:250});
  await canvas.dispatchEvent('pointerup',{pointerId:1,button:0,clientX:80,clientY:250});
  await expect(scene.locator('#world')).toHaveAttribute('data-scene','gardens');
  await canvas.focus();
  await canvas.press('ArrowRight');
  await expect(scene.locator('#world')).toHaveAttribute('data-scene','temple');
  await scene.locator('#wideSky').click();
  await expect(scene.locator('#skyMeaning')).toBeVisible();
  await scene.locator('#home').click();
  await expect(scene.locator('#world')).toHaveAttribute('data-scene','gate');
  expect(errors).toEqual([]);
});

test('the top labels and sound control do not overlap on narrow screens',async({page},testInfo)=>{
  await page.setViewportSize({width:390,height:844});
  await page.goto('/heritage.html');
  const scene=page.frameLocator('#experience');
  const label=await scene.locator('#brand').boundingBox();
  const sound=await page.locator('#skySound').boundingBox();
  const mode=await scene.locator('#mode').boundingBox();
  const creator=await scene.locator('#creator').boundingBox();
  expect(label).toBeTruthy();expect(sound).toBeTruthy();
  expect(label.x+label.width<sound.x+2||label.y+label.height<sound.y).toBeTruthy();
  expect(creator.y>=mode.y+mode.height).toBeTruthy();
  const width=await page.evaluate(()=>innerWidth);
  for(const button of await scene.locator('#controls .ctrl').all()){
    const bounds=await button.boundingBox();
    expect(bounds.x>=-1&&bounds.x+bounds.width<=width+1).toBeTruthy();
  }
});
