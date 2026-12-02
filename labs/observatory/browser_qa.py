"""Optional local browser QA. Requires Playwright and installed Chromium."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
from preview import render
from model import evaluate


def run(executable):
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=executable, headless=True,
            args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'], timeout=10000)
        print('Chromium', browser.version)
        page = browser.new_page(viewport={'width':390,'height':844})
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        requests = []
        page.on('request', lambda request: requests.append(request.url))
        page.route('**/*', lambda route: route.abort())
        page.set_content(render(), wait_until='domcontentloaded', timeout=10000)
        for width in (390,1440):
            page.set_viewport_size({'width':width,'height':900})
            assert page.locator('h1').count()==1
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert page.locator('#plot path').count()==1
            for epoch in (-12000,-2800,2000,14000):
                page.locator(f'[data-epoch="{epoch}"]').click()
                expected = evaluate(epoch)
                assert page.locator('#year').inner_text().startswith(f'{epoch} ·')
                assert page.locator('#closest').inner_text()==expected['closest_of_three']
                rows = page.locator('#angles tr').all()
                assert len(rows)==3
                for row in rows:
                    star = row.locator('th').inner_text()
                    actual = float(row.locator('td').inner_text().rstrip('°'))
                    assert abs(actual-expected['fixed_star_separation_deg'][star]) <= .0050001
            slider=page.locator('#epoch')
            slider.focus(); slider.press('Home')
            assert page.locator('#year').inner_text().startswith('-12000 ·')
            slider.press('End')
            assert page.locator('#year').inner_text().startswith('16000 ·')
            slider.press('ArrowLeft')
            assert page.locator('#year').inner_text().startswith('15975 ·')
            print(f'PASS {width}px: rendering, no overflow, presets, angles, keyboard slider')
        assert not errors, errors
        assert not requests, requests
        print('PASS no JavaScript errors or network requests')
        browser.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium', default='/usr/bin/chromium')
    run(parser.parse_args().chromium)
