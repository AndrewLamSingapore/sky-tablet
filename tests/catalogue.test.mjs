import test from 'node:test';
import assert from 'node:assert/strict';
import {checkCatalogue} from '../scripts/check-catalogue.mjs';
import {readFile} from 'node:fs/promises';
test('development catalogue is intentionally empty and checkout disabled',async()=>{const d=await checkCatalogue();assert.equal(d.products.length,0);assert.equal(d.checkout_enabled,false);});
test('every editorial page has a local brand lockup and consistent primary navigation',async()=>{for(const path of ['index.html','collections.html','selection-standard.html','journal.html','about.html','catalogue.html']){const html=await readFile(new URL('../'+path,import.meta.url),'utf8');assert.match(html,/src="\/assets\/commerce\/mark\.svg"/);for(const href of ['/collections.html','/selection-standard.html','/journal.html','/about.html','/catalogue.html','/heritage.html']) assert.ok(html.includes('href="'+href+'"'),path+' missing '+href);assert.doesNotMatch(html,/application\/ld\+json[^>]*>[^<]*"@type"\s*:\s*"Product"|<form\b|<button[^>]*>\s*(Buy|Checkout)/i);}});
