import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
import reels_s46 as R
from common import reel
BIG=R.BIG; row=R.row; CTA=R.CTA
which=sys.argv[1]
if which=='K':
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">🔗</div><div class="fr" style="font-size:92px;line-height:1.06" data-a=".2">«&nbsp;Clique sur<br>ce lien pour<br><span class="red">recevoir ton argent</span>&nbsp;»</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">⚠️</div><div class="fr" style="font-size:92px;line-height:1.08" data-a=".2">Vendeur,<br><span class="red">c’est un piège</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Le faux acheteur vise ton compte</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">💸</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Pour recevoir,<br>tu n’as <span class="red">rien</span><br>à faire</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Ni lien, ni code, ni manipulation</div></div>
<div class="sc" data-s="9.5" data-e="12.8"><div style="font-size:150px" data-a="0" data-k="pop">🚫</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. Ne clique pas<br>sur un lien<br><span class="red">d’un inconnu</span></div></div>
<div class="sc" data-s="12.7" data-e="16"><div style="font-size:150px" data-a="0" data-k="pop">🔐</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">3. Ton code secret,<br><span class="red">personne</span><br>ne le demande</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Ni l’acheteur, ni un «&nbsp;agent&nbsp;»</div></div>
<div class="sc" data-s="15.9" data-e="19.1"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Les 3 réflexes</div>
{row('💸 Recevoir = rien à faire',.3)}{row('🚫 Pas de lien inconnu',.6)}{row('🔐 Mon code reste secret',.9)}</div>
{CTA(19,23.5)}'''
    subs=[[0,3.1,'Un « acheteur » t’envoie un lien pour te payer ?'],[3.1,6.3,'Le lien sert à voler ton argent, pas à t’en envoyer'],[6.3,9.5,'Quand on te paie, l’argent arrive tout seul'],[9.5,12.7,'Un lien inconnu peut vider ton compte'],[12.7,15.9,'Ton code secret ne se partage jamais'],[15.9,19,'Envoie ça à quelqu’un qui vend en ligne'],[19,22.6,'Vends en confiance sur senanos.com']]
    reel('reelK-faux-lien-paiement',23.5,s,subs,seed=13,bell_from=15.9)
else:
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">🚗</div><div {BIG} data-a=".2">Tu vends<br>ta <span class="red">voiture</span>&nbsp;?</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">4 étapes avant de publier</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">📄</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Prépare<br><span class="red">les papiers</span></div><div style="font-size:42px;color:#555;margin-top:30px;line-height:1.4" data-a=".7">Carte grise, visite technique,<br>assurance</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">🔧</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">2. Rassemble<br>les factures<br><span class="red">d’entretien</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Vidange, pneus, réparations</div></div>
<div class="sc" data-s="9.5" data-e="13.3"><div style="font-size:150px" data-a="0" data-k="pop">📸</div><div class="fr" style="font-size:82px;line-height:1.08" data-a=".2">3. Photos sous<br><span class="red">tous les angles</span></div><div style="font-size:42px;color:#555;margin-top:30px;line-height:1.4" data-a=".7">Avant, arrière, côtés, intérieur,<br>compteur · plaque masquée</div></div>
<div class="sc" data-s="13.2" data-e="16.6"><div style="font-size:150px" data-a="0" data-k="pop">🛣️</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">4. Essai&nbsp;:<br><span class="red">toujours avec toi</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">En journée, permis vérifié</div></div>
<div class="sc" data-s="16.5" data-e="19.6"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Avant de vendre</div>
{row('📄 Papiers prêts',.3)}{row('🔧 Factures d’entretien',.6)}{row('📸 Photos complètes',.9)}{row('🛣️ Essai accompagné',1.2)}</div>
{CTA(19.5,24)}'''
    subs=[[0,3.1,'Ta voiture, c’est une grosse vente : prépare-la bien'],[3.1,6.3,'Des papiers en règle rassurent l’acheteur'],[6.3,9.5,'Un entretien prouvé, c’est un meilleur prix'],[9.5,13.2,'Cache la plaque sur les photos'],[13.2,16.5,'Ne laisse jamais partir ta voiture seule'],[16.5,19.5,'Enregistre cette vidéo pour le jour J'],[19.5,23.1,'Publie ton annonce, 0 commission']]
    reel('reelL-vendre-voiture',24,s,subs,seed=14,bell_from=16.5)
