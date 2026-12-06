import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
from posts_lib import *
T=7
def END(a,b,c,n=7):
    return frame(f'''<div class="fr" style="font-size:96px;line-height:1.05">{a}</div>
<div style="font-size:38px;color:#555;margin-top:36px;line-height:1.4">{b}</div>
<div style="margin-top:50px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
<div style="font-size:30px;color:#888;margin-top:22px">{c}</div>''',n,T,swipe=False)
cC=[frame(f'''<div class="pill" style="align-self:flex-start">📲 Nouveau&nbsp;: l’appli SenAnos</div>
<div class="fr" style="font-size:96px;line-height:1.04;margin-top:36px">Vendre depuis<br>ton téléphone<br>en <span class="red">5 étapes</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">Jël ko foto, def sa prix, jaay ko&nbsp;! Le guide à garder sous la main 👇</div>''',1,T),
tip(2,T,'📲','Télécharge SenAnos','L’appli est disponible sur l’App Store et sur le Play Store. Tu peux aussi passer par senanos.com.','Cherche «&nbsp;SenAnos&nbsp;» dans ton store.'),
tip(3,T,'📸','Prends 3 à 5 photos','En pleine lumière, sur un fond simple, de face, de dos et de près.','Montre aussi les défauts&nbsp;: ça rassure.'),
tip(4,T,'✍️','Écris un titre clair','L’objet, la marque, le modèle et l’état. Pas de «&nbsp;à vendre urgent&nbsp;!!!&nbsp;».','Ex.&nbsp;: «&nbsp;Frigo Samsung 2 portes, bon état&nbsp;»'),
tip(5,T,'💰','Fixe le bon prix','Regarde les annonces similaires et garde une petite marge pour discuter.','Un prix juste, c’est une vente plus rapide.'),
tip(6,T,'📍','Indique ta ville et publie','L’acheteur doit savoir tout de suite si c’est près de chez lui.','Et c’est en ligne, 0&nbsp;commission.'),
END('Ton article<br>attend dans<br>un coin&nbsp;? <span class="red">Vends-le.</span>','Sur l’appli SenAnos (App Store et Play Store) ou sur senanos.com&nbsp;: ce que tu vends, tu le gardes.','📌 Enregistre ce post · Lien dans la bio')]
shoot_pages(cC,W,H,'cC')
cD=[frame(f'''<div class="pill" style="align-self:flex-start">👗 Vêtements &amp; chaussures</div>
<div class="fr" style="font-size:96px;line-height:1.04;margin-top:36px">Ton armoire<br>déborde&nbsp;?<br><span class="red">Vends ce que<br>tu ne portes plus</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">5 astuces pour que tes habits trouvent preneur 👇</div>''',1,T),
tip(2,T,'🧺','Propre et repassé','Un habit lavé, repassé et sans pli se vend mieux qu’un habit froissé.','Vérifie les taches et les boutons avant la photo.'),
tip(3,T,'📸','Photo à plat ou sur cintre','Sur un fond uni, en pleine lumière. Ajoute une photo de l’étiquette.','Pour les chaussures&nbsp;: la semelle aussi.'),
tip(4,T,'📏','La taille exacte','Donne la taille et, si tu peux, les mesures (longueur, tour de taille, pointure).','Moins de questions, moins de retours.'),
tip(5,T,'🏷️','Marque, matière, état','Sois honnête&nbsp;: neuf avec étiquette, porté deux fois, petite usure…','L’acheteur revient quand l’annonce dit vrai.'),
tip(6,T,'🎁','Pense aux lots','3 t-shirts, une tenue complète, chaussures + sac&nbsp;: un lot part plus vite.','Un petit prix pour le lot, une vente au lieu de trois.'),
END('Fais de la<br>place, gagne<br><span class="red">un peu d’argent.</span>','Publie tes habits sur senanos.com ou dans l’appli SenAnos&nbsp;: 0&nbsp;commission.','📤 Envoie à quelqu’un dont l’armoire déborde 😄')]
shoot_pages(cD,W,H,'cD')
vE=[f'''<div class="glow" style="width:900px;height:900px;right:-300px;top:-320px"></div><div class="glow2" style="width:800px;height:800px;left:-300px;bottom:-300px"></div>
<div style="position:absolute;top:60px;left:70px">{BRAND}</div>
<div style="position:absolute;left:70px;right:70px;top:200px;bottom:90px;display:flex;flex-direction:column;justify-content:center">
<div class="pill" style="align-self:flex-start">📲 App Store · Play Store</div>
<div class="fr" style="font-size:104px;line-height:1.02;margin-top:34px">Marse bu lépp,<br><span class="red">ci sa wet.</span></div>
<div style="font-size:40px;color:#555;margin-top:24px">Le marché de tout, près de chez toi.</div>
<div class="card" style="margin-top:46px;padding:34px 40px;font-size:40px;line-height:1.7;font-weight:600">
📸 Une photo<br>💰 Ton prix<br>📍 Ta ville<br>✅ Ton annonce est en ligne, <span class="red">0&nbsp;commission</span></div>
<div style="font-size:36px;margin-top:40px;line-height:1.4"><b>Et toi, tu vends quoi en premier&nbsp;?</b> Dis-le en commentaire 👇</div>
<div style="margin-top:36px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
</div>''']
shoot_pages(vE,W,H,'vE')
