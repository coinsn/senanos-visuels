import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
from posts_lib import *
T=7
def END(a,b,c,n=7):
    return frame(f'''<div class="fr" style="font-size:96px;line-height:1.05">{a}</div>
<div style="font-size:38px;color:#555;margin-top:36px;line-height:1.4">{b}</div>
<div style="margin-top:50px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
<div style="font-size:30px;color:#888;margin-top:22px">{c}</div>''',n,T,swipe=False)
# Lundi 21/12 : affaires d'enfants
cN=[frame(f'''<div class="pill" style="align-self:flex-start">🧸 Affaires d’enfants</div>
<div class="fr" style="font-size:92px;line-height:1.04;margin-top:36px">Jouets, poussette,<br>habits trop petits&nbsp;:<br><span class="red">vends-les bien</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">5 astuces pour vendre les affaires de tes enfants 👇</div>''',1,T),
tip(2,T,'🧼','Lave et nettoie tout','Habits lavés et pliés, jouets essuyés, poussette sans taches.','Les parents achètent d’abord ce qui a l’air propre.'),
tip(3,T,'🧩','Vérifie qu’il ne manque rien','Pièces du jeu, piles, chargeur, notice&nbsp;: dis ce qui est fourni.','Un jouet complet se vend plus vite et plus cher.'),
tip(4,T,'📏','Donne l’âge ou la taille','«&nbsp;3–4 ans&nbsp;», «&nbsp;taille 86&nbsp;», «&nbsp;dès 6 mois&nbsp;»&nbsp;: c’est ce que les parents cherchent.','Mets-le dans le titre de ton annonce.'),
tip(5,T,'🎁','Fais des lots','Plusieurs petits habits ou jouets ensemble, à un seul prix.','Ex.&nbsp;: «&nbsp;Lot de 10 habits fille 2 ans&nbsp;»'),
tip(6,T,'🛡️','Sois honnête sur l’état','Une petite tache, un bouton qui manque, une roue qui grince&nbsp;? Écris-le.','Les parents font attention à la sécurité&nbsp;: rassure-les.'),
END('Ils ont<br>grandi&nbsp;?<br><span class="red">Vends.</span>','Sur senanos.com ou l’appli SenAnos (App Store et Play Store)&nbsp;: 0&nbsp;commission.','📤 Envoie à un parent qui a trop de jouets')]
# Mercredi 23/12 : préparer son téléphone avant de le vendre
cO=[frame(f'''<div class="pill" style="align-self:flex-start">📱 Vendeur de téléphone</div>
<div class="fr" style="font-size:94px;line-height:1.04;margin-top:36px">Tu vends<br>ton téléphone&nbsp;?<br><span class="red">Fais ça avant</span></div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">5 choses à faire avant de le remettre à l’acheteur 👇</div>''',1,T),
tip(2,T,'☁️','Sauvegarde tes données','Photos, contacts, discussions&nbsp;: mets tout de côté avant de vendre.','Une fois effacé, c’est perdu pour de bon.'),
tip(3,T,'🔓','Déconnecte tes comptes','Compte Google ou identifiant Apple, réseaux sociaux, applis de paiement.','Sinon l’acheteur ne pourra pas l’utiliser… ou verra tes comptes.'),
tip(4,T,'🔄','Remets-le à zéro','Fais la réinitialisation d’usine depuis les réglages.','Fais-la devant l’acheteur s’il le demande&nbsp;: ça rassure.'),
tip(5,T,'💳','Retire ta puce et ta carte mémoire','Vérifie le tiroir de la carte SIM avant de remettre le téléphone.','Ta puce, c’est ton numéro&nbsp;: garde-la.'),
tip(6,T,'📦','Garde la boîte et la facture','Boîte, chargeur et facture prouvent que le téléphone est à toi.','Mentionne-les dans ton annonce&nbsp;: ça vaut plus.'),
END('Prêt à<br>vendre&nbsp;?<br><span class="red">Publie.</span>','Ton téléphone sur senanos.com ou l’appli SenAnos (App Store et Play Store)&nbsp;: 0&nbsp;commission.','📌 Enregistre ce post pour le jour de la vente')]
# Vendredi 25/12 : cadeau en double
vP=[f'''<div class="glow" style="width:900px;height:900px;right:-300px;top:-320px"></div><div class="glow2" style="width:800px;height:800px;left:-300px;bottom:-300px"></div>
<div style="position:absolute;top:60px;left:70px">{BRAND}</div>
<div style="position:absolute;left:70px;right:70px;top:190px;bottom:80px;display:flex;flex-direction:column;justify-content:center">
<div class="pill" style="align-self:flex-start">🎄 Bonnes fêtes&nbsp;!</div>
<div class="fr" style="font-size:98px;line-height:1.03;margin-top:32px">Un cadeau<br><span class="red">en double</span>&nbsp;?</div>
<div style="font-size:40px;color:#555;margin-top:30px;line-height:1.4">Ou qui ne te sert pas&nbsp;? Quelqu’un près de chez toi le cherche peut-être.</div>
<div class="card" style="margin-top:42px;padding:32px 40px;font-size:38px;line-height:1.7;font-weight:600">
🎁 Garde-le neuf, dans sa boîte<br>📸 Prends-le en photo<br>🏷️ Écris «&nbsp;Neuf&nbsp;» dans le titre<br>📍 Indique ta ville</div>
<div style="font-size:36px;margin-top:36px;line-height:1.4"><b>Tu as reçu quoi en double&nbsp;?</b> Dis-le en commentaire 👇</div>
<div style="margin-top:34px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
</div>''']
if __name__=='__main__':
    shoot_pages(cN,W,H,'cN'); shoot_pages(cO,W,H,'cO'); shoot_pages(vP,W,H,'vP')
    from PIL import Image
    for p,n in (('cN',7),('cO',7)):
        s=Image.new('RGB',(4*270,2*338),'white')
        for i in range(n): s.paste(Image.open(f'{p}-{i+1}.jpg').resize((270,338)),((i%4)*270,(i//4)*338))
        s.save(f'{p}-planche.jpg')
