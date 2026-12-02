import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
export async function checkCatalogue(root=new URL('../',import.meta.url)) {
 const data=JSON.parse(await readFile(new URL('catalogue/public-catalogue.json',root),'utf8'));
 assert.deepEqual(Object.keys(data).sort(),['checkout_enabled','collections','mode','products','schema_version']);
 assert.equal(data.schema_version,1);
 assert.equal(data.mode,'development_preview');
 assert.equal(data.checkout_enabled,false);
 assert.deepEqual(data.collections,['workspace','everyday-carry','discovery']);
 assert.deepEqual(data.products,[],'Products must remain unpublished while sourcing is parked. A separate reviewed release is required to enable a catalogue.');
 return data;
}
