import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
from posts_lib import *
T=7
def END(a,b,c,n=7):
    return frame(f'''<div class="fr" style="font-size:96px;line-height:1.05">{a}</div>
<div style="font-size:38px;color:#555;margin-top:36px;line-height:1.4">{b}</div>
<div style="margin-top:50px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
<div style="font-size:30px;color:#888;margin-top:22px">{c}</div>''',n,T,swipe=False)
cK=[frame(f'''<div class="pill" style="align-self:flex-start">🧊 Électroménager</div>
<div class="fr" style="font-size:94px;line-height:1.04;margin-top:36px">Frigo, clim, télé,<br>machine à laver&nbsp;:<br><span class="red">vends-les bien</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">5 conseils pour vendre ton électroménager plus vite 👇</div>''',1,T),
tip(2,T,'🧽','Nettoie avant la photo','Un frigo propre, une télé sans poussière, des joints sans traces&nbsp;: ça change tout.','Une photo d’un appareil propre inspire confiance.'),
tip(3,T,'🔌','Montre qu’il marche','Photo de la télé allumée, du frigo branché et éclairé, de l’écran de la clim.','Propose à l’acheteur de le tester sur place.'),
tip(4,T,'🏷️','Marque, modèle, âge','Note la marque, le modèle et l’année d’achat. Prends l’étiquette en photo.','Ex.&nbsp;: «&nbsp;Frigo Samsung 2 portes, acheté en 2022&nbsp;»'),
tip(5,T,'📏','Dimensions et transport','Donne la taille (hauteur, largeur) et dis si tu peux aider pour le transport.','L’acheteur doit savoir si ça passe chez lui.'),
tip(6,T,'⚡','Dis la vérité sur l’état','Un petit bruit, une rayure, une télécommande perdue&nbsp;? Écris-le.','Pas de surprise = pas de dispute à la remise.'),
END('Il prend<br>la poussière&nbsp;?<br><span class="red">Vends-le.</span>','Sur senanos.com ou l’appli SenAnos (App Store et Play Store)&nbsp;: 0&nbsp;commission.','📌 Enregistre ce post · Lien dans la bio')]
shoot_pages(cK,W,H,'cK')
cL=[frame(f'''<div class="pill" style="align-self:flex-start">📭 Zéro message&nbsp;?</div>
<div class="fr" style="font-size:96px;line-height:1.04;margin-top:36px">Ton annonce<br>ne reçoit<br><span class="red">aucun message&nbsp;?</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">5 raisons possibles… et comment corriger 👇</div>''',1,T),
tip(2,T,'🌑','Photo sombre ou floue','L’acheteur fait défiler sans s’arrêter.','Refais la photo en pleine lumière, sur un fond simple.'),
tip(3,T,'💸','Prix trop haut','Regarde les annonces du même objet&nbsp;: tu es loin au-dessus&nbsp;?','Ajuste un peu ton prix et garde une marge pour discuter.'),
tip(4,T,'❓','Titre trop vague','«&nbsp;À vendre urgent&nbsp;» ne dit rien à personne.','Écris l’objet, la marque et l’état dans le titre.'),
tip(5,T,'📍','Pas de ville','Sans ville, l’acheteur ne sait pas si c’est près de chez lui.','Indique ta ville, et ton quartier si tu veux.'),
tip(6,T,'⏳','Réponse trop lente','Un acheteur qui attend une journée va voir ailleurs.','Réponds vite, même pour dire «&nbsp;c’est vendu&nbsp;».'),
END('Corrige,<br>republie,<br><span class="red">vends.</span>','Publie ou améliore ton annonce sur senanos.com ou l’appli SenAnos&nbsp;: 0&nbsp;commission.','📤 Envoie à quelqu’un qui n’arrive pas à vendre')]
shoot_pages(cL,W,H,'cL')
vM=[f'''<div class="glow" style="width:900px;height:900px;right:-300px;top:-320px"></div><div class="glow2" style="width:800px;height:800px;left:-300px;bottom:-300px"></div>
<div style="position:absolute;top:60px;left:70px">{BRAND}</div>
<div style="position:absolute;left:70px;right:70px;top:190px;bottom:80px;display:flex;flex-direction:column;justify-content:center">
<div class="pill" style="align-self:flex-start">🎯 Le défi du 31 décembre</div>
<div class="fr" style="font-size:96px;line-height:1.03;margin-top:32px">Vends <span class="red">1 objet</span><br>qui dort chez toi<br>avant 2027</div>
<div class="card" style="margin-top:42px;padding:32px 40px;font-size:38px;line-height:1.7;font-weight:600">
1. Choisis un objet qui ne te sert plus<br>2. Prends-le en photo<br>3. Fixe ton prix<br>4. Publie, <span class="red">0&nbsp;commission</span></div>
<div style="font-size:36px;margin-top:36px;line-height:1.4"><b>Tu relèves le défi&nbsp;?</b> Dis en commentaire ce que tu vas vendre 👇</div>
<div style="margin-top:34px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
</div>''']
shoot_pages(vM,W,H,'vM')
