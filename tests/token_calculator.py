"""Run with python tests/token_calculator.py and Playwright plus Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    for width in [320,375,768,1366]:
        p = browser.new_page(viewport=dict(width=width,height=740),offline=True)
        errors = []
        p.on("pageerror",lambda e: errors.append(e))
        p.goto((root/'resources/token-cost-calculator.html').as_uri())
        p.set_default_timeout(2500)
        def check(value):
            assert p.inner_text('#total') == value, p.inner_text('#total')
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
        check('$67.50')
        for label,total in [('Heavy','$480.00'),('24/7','$900.00'),('Light','$3.75'),('Moderate','$67.50')]:
            p.get_by_text(label,exact=True).click()
            check(total)
        for v,t in [('67.50','At budget'),('60','over budget'),('100','remaining')]:
            p.fill('#budget',v)
            assert t in p.inner_text('#note')
        p.select_option('#model','custom')
        p.fill('#ri','2')
        p.fill('#ro','3')
        check('$82.50')
        with p.expect_download() as download:
            p.click('#save')
        assert 'Monthly estimate: $82.50' in download.value.path().read_text()
        for key,value in [('days','32'),('days','0'),('calls',''),('tin','-1'),('tout','1.5'),('budget','-1'),('ro','')]:
            old=p.input_value('#'+key)
            p.fill('#'+key,value)
            check('Check entry')
            assert p.is_disabled('#save')
            p.fill('#'+key,old)
            check('$82.50')
        p.get_by_role('button', name='Claude Sonnet 4.6').click()
        check('$202.50')
        p.fill('#calls','0')
        check('$0.00')
        assert not errors, errors
        print(width,'passed')
        p.close()
    browser.close()
