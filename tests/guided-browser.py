"""Anonymous browser regression for the guided workout. Uses only local test data."""
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for width, height in [(1440, 900), (390, 844)]:
        page = browser.new_page(viewport={"width": width, "height": height}, reduced_motion="reduce")
        page.on("dialog", lambda dialog: dialog.accept())
        page.goto("http://127.0.0.1:8080/")
        page.evaluate("""() => {
            const old = JSON.parse(localStorage.getItem('forma-v2-local') || '{}');
            old.plans = [{id:'qa-guided',name:'Ficha de teste',days:[{name:'Segunda',title:'Sessão QA',warm:'5 min leves',cardio:'10 min leves',ex:[{id:0,name:'Hip thrust',muscle:'Glúteos',equip:'Barra',sets:2,reps:'10',rest:60,rir:'2',warm:1,how:'Movimento controlado',tempo:'Controlado',alt:'Ponte',special:'',mode:'academia'},{id:1,name:'Stiff',muscle:'Posterior',equip:'Halteres',sets:1,reps:'12',rest:60,rir:'2',warm:0,how:'Controle',tempo:'Controlado',alt:'Alternativa',special:'',mode:'academia'}]}]}];
            Object.assign(old,{plan:'qa-guided',day:0,tab:'train',checks:{},entries:{},logs:[],notes:{},guide:null,autoRest:true,restTimer:null});
            localStorage.setItem('forma-v2-local',JSON.stringify(old));
        }""")
        page.reload()
        decline = page.get_by_role("button",name="Não permitir",exact=True)
        if decline.count() and decline.first.is_visible():
            decline.first.click()
        page.locator('[data-a="guide-start"]').click()
        page.locator('#guided-heading').filter(has_text="Aquecimento").wait_for()
        page.locator('[data-a="guide-complete"]').click()
        page.locator('#guided-heading').filter(has_text="Preparação").wait_for()
        page.locator('[data-a="guide-complete"]').click()
        page.locator('.guided-set-label').filter(has_text="Série 1 de 2").wait_for()
        page.locator('[data-log-field="load"]').fill('15')
        page.locator('[data-a="guide-complete"]').click()
        page.locator('#guided-clock').wait_for()
        page.reload()
        page.locator('#guided-clock').wait_for()
        page.locator('[data-a="guide-next"]').click()
        page.locator('.guided-set-label').filter(has_text="Série 2 de 2").wait_for()
        page.locator('[data-a="guide-complete"]').click()
        page.locator('#guided-heading').filter(has_text="Exercício concluído").wait_for()
        page.get_by_role('button', name='Concluir exercício e prosseguir').click()
        page.locator('[data-a="guide-next"]').click()
        page.locator('#guided-heading').filter(has_text="Stiff").wait_for()
        page.locator('[data-a="guide-complete"]').click()
        page.locator('#guided-heading').filter(has_text="Exercício concluído").wait_for()
        page.get_by_role('button',name='Concluir exercício e continuar').click()
        page.locator('#guided-heading').filter(has_text="Cardio").wait_for()
        page.locator('[data-a="guide-complete"]').click()
        page.locator('#guided-heading').filter(has_text="Treino concluído").wait_for()
        page.locator('#notes').fill('QA local')
        page.locator('.guided-session [data-a="finish"]').click()
        assert page.evaluate("""() => {
            const s=JSON.parse(localStorage.getItem('forma-v2-local'));
            const l=s.logs.at(-1);
            return l.done===3 && l.total===3 && l.note==='QA local' && l.exercises[0].records[0].load==='15' && s.guide===null;
        }"""), "History and load records must survive guided completion"
        print(f"Guided workout passed: {width}x{height}")
        page.close()
    browser.close()
