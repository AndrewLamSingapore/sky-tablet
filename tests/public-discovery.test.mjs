import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
test('research entry pages expose accurate social and structured metadata',()=>{
  for (const [file,lang] of [['geometry-zh.html','zh-CN'],['sources.html','en']]) {
    const html = readFileSync(new URL('../'+file,import.meta.url),'utf8');
    const url='https://sky-tablet.vercel.app/'+file;
    assert.ok(html.includes('rel="canonical" href="'+url+'"'));
    assert.ok(html.includes('property="og:url" content="'+url+'"'));
    assert.ok(html.includes('property="og:image"'));
    assert.ok(html.includes('name="twitter:card"'));
    const schema=JSON.parse(html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1]);
    assert.equal(schema.url,url);assert.equal(schema.inLanguage,lang);
  }
});
