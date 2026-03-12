path = r'c:\Users\hecto\OneDrive\Bureau\Perso\Code site\BMW\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old = '<div class="bs-right">\n            <div class="bs-tag">Design M Pure</div>\n            <div class="bs-tag-sub">Aérodynamisme & Performance</div>\n        </div>\n    </div>'

new = '<div class="bs-right">\n            <div class="bs-tag">Design M Pure</div>\n            <div class="bs-tag-sub">Aérodynamisme & Performance</div>\n            <div id="interior-btn" onclick="openGallery()" style="margin-top:6px;">\n                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2.25 15.75l5.159-5.159a2.25 2.25 0 013.182 0l5.159 5.159m-1.5-1.5l1.409-1.409a2.25 2.25 0 013.182 0l2.909 2.909m-18 3.75h16.5a1.5 1.5 0 001.5-1.5V6a1.5 1.5 0 00-1.5-1.5H3.75A1.5 1.5 0 002.25 6v12a1.5 1.5 0 001.5 1.5zm10.5-11.25h.008v.008h-.008V8.25zm.375 0a.375.375 0 11-.75 0 .375.375 0 01.75 0z" stroke-linecap="round" stroke-linejoin="round"/></svg>\n                <span>Vue Intérieure</span>\n            </div>\n        </div>\n    </div>'

if old in content:
    content = content.replace(old, new, 1)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print('OK - Bouton ajoute')
else:
    print('NOT FOUND')
