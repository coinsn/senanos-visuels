import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
import reels_s46 as R
from common import reel
BIG=R.BIG; row=R.row; CTA=R.CTA
which=sys.argv[1]
if which=='G':
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">📸</div><div {BIG} data-a=".2">« C’est payé,<br>regarde la<br><span class="red">capture</span> ! »</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">⚠️</div><div class="fr" style="font-size:92px;line-height:1.08" data-a=".2">Vendeur,<br><span class="red">méfie-toi</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Une capture d’écran, ça se modifie</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">📲</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Ouvre <span class="red">ton</span> appli<br>Wave / Orange Money</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Vérifie ton solde toi-même</div></div>
<div class="sc" data-s="9.5" data-e="12.8"><div style="font-size:150px" data-a="0" data-k="pop">🔐</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. Ne donne<br><span class="red">jamais</span> un code<br>reçu par SMS</div></div>
<div class="sc" data-s="12.7" data-e="16" ><div style="font-size:150px" data-a="0" data-k="pop">🤝</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">3. L’argent<br>est arrivé&nbsp;?<br><span class="red">Alors tu remets</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Pas avant</div></div>
<div class="sc" data-s="15.9" data-e="19.1"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Les 3 réflexes</div>
{row('📲 Je vérifie dans mon appli',.3)}{row('🔐 Je garde mes codes',.6)}{row('🤝 Argent reçu, puis remise',.9)}</div>
{CTA(19,23.5)}'''
    subs=[[0,3.1,'L’acheteur t’envoie une capture de paiement ?'],[3.1,6.3,'Ce n’est pas une preuve'],[6.3,9.5,'Regarde ton solde dans ton appli'],[9.5,12.7,'Ton code SMS, c’est à toi seul'],[12.7,15.9,'Remets l’article quand l’argent est là'],[15.9,19,'Envoie ça à quelqu’un qui vend en ligne'],[19,22.6,'Vends en confiance sur senanos.com']]
    reel('reelG-fausse-capture',23.5,s,subs,seed=8,bell_from=15.9)
else:
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">📦</div><div {BIG} data-a=".2">Tu<br><span class="red">déménages</span><br>bientôt ?</div></div>
<div class="sc" data-s="3.1" data-e="6" ><div class="fr" style="font-size:100px;line-height:1.08" data-a="0">Ne jette rien.<br><span class="red">Vends-le.</span> 💸</div></div>
<div class="sc" data-s="5.9" data-e="10.8"><div class="fr" style="font-size:76px;line-height:1.1;margin-bottom:46px" data-a="0">À vendre<br><span class="red">avant de partir</span></div>
{row('🛏️ Lit, matelas, armoire',.4)}{row('🧊 Frigo, ventilateur, clim',.8)}{row('🍳 Ustensiles et petit électroménager',1.2)}{row('🛋️ Salon, table, chaises',1.6)}</div>
<div class="sc" data-s="10.7" data-e="14.2"><div style="font-size:150px" data-a="0" data-k="pop">🗓️</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">Publie <span class="red">2 à 3<br>semaines avant</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Pas la veille du départ</div></div>
<div class="sc" data-s="14.1" data-e="18.6"><div style="font-size:150px" data-a="0" data-k="pop">📏</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">Photos + dimensions<br><span class="red">+ date de dispo</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">« Disponible à partir du 15 »</div></div>
{CTA(18.5,23)}'''
    subs=[[0,3.1,'Un déménagement en vue ?'],[3.1,5.9,'Tes meubles peuvent servir à quelqu’un'],[5.9,10.7,'Pense à tout ce que tu ne veux pas emporter'],[10.7,14.1,'Prends de l’avance pour vendre au bon prix'],[14.1,18.5,'Dis à partir de quand c’est disponible'],[18.5,22.2,'Publie ton annonce, 0 commission']]
    reel('reelH-demenagement',23,s,subs,seed=9,bell_from=14.1)
