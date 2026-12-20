import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
import reels_s46 as R
from common import reel
BIG=R.BIG; row=R.row; CTA=R.CTA
which=sys.argv[1]
if which=='M':
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">📞</div><div class="fr" style="font-size:90px;line-height:1.06" data-a=".2">«&nbsp;Bonjour, ici<br>le <span class="red">service client</span>,<br>donne-moi ton code&nbsp;»</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">⚠️</div><div class="fr" style="font-size:92px;line-height:1.08" data-a=".2">Raccroche&nbsp;:<br><span class="red">c’est un piège</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Le faux agent vise ton argent</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">🔐</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Ton code secret<br>ne se donne<br><span class="red">à personne</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Même à un «&nbsp;agent&nbsp;»</div></div>
<div class="sc" data-s="9.5" data-e="12.8"><div style="font-size:150px" data-a="0" data-k="pop">⏱️</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. On te presse&nbsp;?<br><span class="red">Méfie-toi</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">«&nbsp;Vite, ton compte va être bloqué&nbsp;»</div></div>
<div class="sc" data-s="12.7" data-e="16"><div style="font-size:150px" data-a="0" data-k="pop">📲</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">3. Vérifie toi-même<br><span class="red">dans ton appli</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Jamais via le lien ou le numéro reçu</div></div>
<div class="sc" data-s="15.9" data-e="19.1"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Les 3 réflexes</div>
{row('🔐 Mon code reste secret',.3)}{row('⏱️ Pression = arnaque',.6)}{row('📲 Je vérifie moi-même',.9)}</div>
{CTA(19,23.5)}'''
    subs=[[0,3.1,'Un « agent » t’appelle et demande ton code ?'],[3.1,6.3,'Un vrai service client ne demande jamais ton code secret'],[6.3,9.5,'Ton code, c’est la clé de ton argent'],[9.5,12.7,'Les arnaqueurs te pressent pour que tu ne réfléchisses pas'],[12.7,15.9,'Ouvre toi-même ton appli pour vérifier'],[15.9,19,'Envoie ça à quelqu’un de ta famille'],[19,22.6,'Achète et vends en confiance sur senanos.com']]
    reel('reelM-faux-service-client',23.5,s,subs,seed=15,bell_from=15.9)
else:
    s=f'''
<div class="sc" data-s="0" data-e="3.2"><div style="font-size:150px" data-a="0" data-k="pop">🎮</div><div {BIG} data-a=".2">Ta <span class="red">console</span><br>dort dans<br>un tiroir&nbsp;?</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">4 étapes pour bien la vendre</div></div>
<div class="sc" data-s="3.1" data-e="6.4"><div style="font-size:150px" data-a="0" data-k="pop">🕹️</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">1. Teste-la<br><span class="red">avec les manettes</span></div><div style="font-size:42px;color:#555;margin-top:30px;line-height:1.4" data-a=".7">Allumage, boutons, lecteur, Wi-Fi</div></div>
<div class="sc" data-s="6.3" data-e="9.6"><div style="font-size:150px" data-a="0" data-k="pop">🧽</div><div class="fr" style="font-size:86px;line-height:1.08" data-a=".2">2. Nettoie<br><span class="red">et déconnecte</span><br>ton compte</div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">Puis remets-la à zéro</div></div>
<div class="sc" data-s="9.5" data-e="13.3"><div style="font-size:150px" data-a="0" data-k="pop">📦</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">3. Liste tout<br><span class="red">ce qui est fourni</span></div><div style="font-size:42px;color:#555;margin-top:30px;line-height:1.4" data-a=".7">Manettes, câbles, jeux, boîte</div></div>
<div class="sc" data-s="13.2" data-e="16.6"><div style="font-size:150px" data-a="0" data-k="pop">📸</div><div class="fr" style="font-size:84px;line-height:1.08" data-a=".2">4. Photo<br><span class="red">écran allumé</span></div><div style="font-size:42px;color:#555;margin-top:30px" data-a=".7">La preuve qu’elle marche</div></div>
<div class="sc" data-s="16.5" data-e="19.6"><div class="fr" style="font-size:80px;line-height:1.1;margin-bottom:46px" data-a="0">Avant de vendre</div>
{row('🕹️ Testée',.3)}{row('🧽 Propre et remise à zéro',.6)}{row('📦 Tout est listé',.9)}{row('📸 Photo écran allumé',1.2)}</div>
{CTA(19.5,24)}'''
    subs=[[0,3.1,'Une console qui ne sert plus, quelqu’un la cherche'],[3.1,6.3,'Vérifie que tout fonctionne avant de publier'],[6.3,9.5,'Ton compte et tes jeux en ligne restent à toi'],[9.5,13.2,'Un lot complet se vend plus vite'],[13.2,16.5,'Montre-la allumée sur tes photos'],[16.5,19.5,'Envoie ça à un gamer qui veut changer de console'],[19.5,23.1,'Publie ton annonce, 0 commission']]
    reel('reelN-vendre-console',24,s,subs,seed=16,bell_from=16.5)
