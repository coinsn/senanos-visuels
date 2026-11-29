import sys; sys.path.insert(0,'/home/claude/senanos-visuels/sources')
from posts_lib import *
T=7
END=lambda a,b,c: frame(f'''<div class="fr" style="font-size:96px;line-height:1.05">{a}</div>
<div style="font-size:38px;color:#555;margin-top:36px;line-height:1.4">{b}</div>
<div style="margin-top:50px;display:flex;align-items:center;gap:30px"><span class="cta">Publie ton annonce</span><span class="fr" style="font-size:40px">senanos.com</span></div>
<div style="font-size:30px;color:#888;margin-top:22px">{c}</div>''',7,T,swipe=False)
cA=[frame(f'''<div class="pill" style="align-self:flex-start">✍️ Vendre plus vite</div>
<div class="fr" style="font-size:96px;line-height:1.04;margin-top:36px">Les <span class="red">5 questions</span><br>que l’acheteur<br>va te poser</div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">Réponds-y dès l’annonce&nbsp;: moins de messages inutiles, des acheteurs plus sérieux 👇</div>''',1,T),
tip(2,T,'💰','«&nbsp;C’est ton dernier prix&nbsp;?&nbsp;»','Dis clairement si ton prix est ferme ou s’il est négociable.','Écris «&nbsp;prix ferme&nbsp;» ou «&nbsp;légèrement négociable&nbsp;».'),
tip(3,T,'🔍','«&nbsp;Il a un défaut&nbsp;?&nbsp;»','Une rayure, une pièce changée, une tache&nbsp;: mieux vaut le dire que le cacher.','Montre le défaut en photo&nbsp;: ça rassure.'),
tip(4,T,'🧾','«&nbsp;Tu l’as depuis quand&nbsp;?&nbsp;»','L’âge, la facture, la boîte ou la garantie comptent beaucoup pour l’acheteur.','Indique l’année d’achat et ce qui est fourni.'),
tip(5,T,'📍','«&nbsp;On peut se voir où&nbsp;?&nbsp;»','Donne ta ville et ton quartier pour que l’acheteur sache si c’est près de chez lui.','Propose un lieu public pour la remise.'),
tip(6,T,'⏰','«&nbsp;Tu es dispo quand&nbsp;?&nbsp;»','Les jours et heures où tu peux répondre ou montrer l’article.','Ex.&nbsp;: «&nbsp;Dispo le soir après 18 h et le week-end&nbsp;».'),
END('Ton annonce<br>répond déjà à tout&nbsp;?<br><span class="red">Publie-la.</span>','0&nbsp;commission&nbsp;: ce que tu vends, tu le gardes.','📌 Enregistre ce post · Lien dans la bio')]
shoot_pages(cA,W,H,'cA')
cB=[frame(f'''<div class="pill" style="align-self:flex-start">🤝 Jënd ak jaay</div>
<div class="fr" style="font-size:96px;line-height:1.04;margin-top:36px">Négocier<br><span class="red">sans perdre</span><br>la vente</div>
<div style="font-size:36px;color:#555;margin-top:34px;line-height:1.4">L’acheteur propose moins&nbsp;? 5 réflexes pour rester ferme et conclure quand même 👇</div>''',1,T),
tip(2,T,'🎯','Fixe ton prix plancher','Avant de publier, décide le prix en dessous duquel tu ne vends pas.','Garde-le pour toi, ne l’écris pas dans l’annonce.'),
tip(3,T,'📈','Annonce un peu plus haut','Laisse une petite marge&nbsp;: l’acheteur aime sentir qu’il a obtenu un geste.','Une marge raisonnable, pas un prix gonflé.'),
tip(4,T,'😊','Reste poli, même au «&nbsp;50&nbsp;%&nbsp;»','Une offre trop basse&nbsp;? Réponds calmement avec ton prix et ses raisons.','«&nbsp;Merci, mon prix est X, l’article est en très bon état.&nbsp;»'),
tip(5,T,'🎁','Propose un plus, pas une baisse','Un accessoire, la housse, la livraison proche… plutôt que de baisser encore.','«&nbsp;Je laisse le chargeur avec.&nbsp;»'),
tip(6,T,'✅','Conclus clairement','Prix, lieu, jour, heure&nbsp;: récapitule par écrit quand vous êtes d’accord.','Et le paiement se fait à la remise, pas avant.'),
END('Prêt·e à<br>bien vendre&nbsp;?<br><span class="red">Publie ton<br>annonce.</span>','Tu fixes ton prix, tu discutes, tu gardes tout&nbsp;: 0&nbsp;commission.','📤 Envoie à quelqu’un qui négocie mal 😄')]
shoot_pages(cB,W,H,'cB')
