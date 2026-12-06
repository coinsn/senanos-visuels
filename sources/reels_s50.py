import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
import reels_s46 as R
from common import reel
BIG=R.BIG; row=R.row; CTA=R.CTA
which=sys.argv[1]
if which=='I':
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">🚚</div><div class="fr" style="font-size:94px;line-height:1.06" data-a=".2">«&nbsp;Je t’envoie<br>un livreur, paie<br>juste <span class="red">la livraison</span>&nbsp;»</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">⚠️</div><div class="fr" style="font-size:92px;line-height:1.08" data-a=".2">Attention,<br><span class="red">c’est un piège</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Les «&nbsp;frais&nbsp;» ne s’arrêtent jamais</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">🙅🏾</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Ne paie <span class="red">rien</span><br>avant d’avoir<br>vu l’article</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Ni livraison, ni acompte, ni «&nbsp;frais de douane&nbsp;»</div></div>
<div class="sc" data-s="9.5" data-e="12.8"><div style="font-size:150px" data-a="0" data-k="pop">🚩</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. Il te presse,<br>change d’histoire&nbsp;?<br><span class="red">Stop.</span></div></div>
<div class="sc" data-s="12.7" data-e="16"><div style="font-size:150px" data-a="0" data-k="pop">🤝</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">3. Préfère la<br><span class="red">remise en main<br>propre</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Dans un lieu public, en journée</div></div>
<div class="sc" data-s="15.9" data-e="19.1"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Les 3 réflexes</div>
{row('👀 Je vois avant de payer',.3)}{row('🚩 Pression = je m’arrête',.6)}{row('🤝 Remise en main propre',.9)}</div>
{CTA(19,23.5)}'''
    subs=[[0,3.1,'Le vendeur te demande de payer la livraison d’abord ?'],[3.1,6.3,'Après la livraison, il y aura d’autres frais'],[6.3,9.5,'Tu paies quand tu as l’article sous les yeux'],[9.5,12.7,'Un vendeur honnête n’a pas besoin de te presser'],[12.7,15.9,'Le plus sûr : se voir pour la remise'],[15.9,19,'Envoie ça à quelqu’un qui achète en ligne'],[19,22.6,'Achète et vends en confiance sur senanos.com']]
    reel('reelI-faux-livreur',23.5,s,subs,seed=11,bell_from=15.9)
else:
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">💻</div><div {BIG} data-a=".2">Tu vends<br>ton <span class="red">ordinateur</span><br>portable&nbsp;?</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">💾</div><div class="fr" style="font-size:88px;line-height:1.08" data-a=".2">1. Sauvegarde<br><span class="red">tes fichiers</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Photos, documents, mots de passe</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">🔓</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. Déconnecte<br>tes comptes et<br><span class="red">réinitialise</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Tes données ne partent pas avec</div></div>
<div class="sc" data-s="9.5" data-e="13.3"><div style="font-size:150px" data-a="0" data-k="pop">📝</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">3. Note les<br><span class="red">caractéristiques</span></div><div style="font-size:42px;color:#555;margin-top:30px;line-height:1.4" data-a=".7">Processeur · RAM · stockage<br>état de la batterie</div></div>
<div class="sc" data-s="13.2" data-e="16.6"><div style="font-size:150px" data-a="0" data-k="pop">📸</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">4. Photos&nbsp;:<br><span class="red">écran allumé</span>,<br>clavier, prises</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Et le chargeur s’il est fourni</div></div>
<div class="sc" data-s="16.5" data-e="19.6"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Avant de vendre</div>
{row('💾 Fichiers sauvegardés',.3)}{row('🔓 Comptes déconnectés',.6)}{row('📝 Caractéristiques notées',.9)}{row('📸 Photos qui montrent tout',1.2)}</div>
{CTA(19.5,24)}'''
    subs=[[0,3.1,'Ton ordinateur portable ne te sert plus ?'],[3.1,6.3,'Mets tes fichiers à l’abri d’abord'],[6.3,9.5,'L’acheteur ne doit pas trouver tes comptes'],[9.5,13.2,'Ce sont les infos que l’acheteur demande'],[13.2,16.5,'Un écran allumé prouve que ça marche'],[16.5,19.5,'Enregistre cette vidéo pour le jour J'],[19.5,23.1,'Publie ton annonce, 0 commission']]
    reel('reelJ-vendre-ordinateur',24,s,subs,seed=12,bell_from=16.5)
