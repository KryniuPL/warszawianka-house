# Poprawki tylko dla widoku altpodworko; własny generator losowy, więc inne widoki się nie zmieniają.
RA=random.Random(21)
kg={o.data for o in gal}; ch=[o for o in bpy.data.objects if o.data in kg and o.location.z>0] # kępy liści w koronach
pr=[(o,o.location.copy(),.62*o.scale.x) for o in ch]; sam=[o for o,p,r in pr if not any(q is not o and (p-w).length<.8*(r+s) for q,w,s in pr)]
print('samotne kępy',len(sam),'z',len(ch))
for o in sam: bpy.data.objects.remove(o)
for i in range(40): # gęsty dół żywopłotu od strony podwórka; przy otwartych drzwiach altany cofnięty
    klon(RA.choice(tuja),3480+i*26,(46 if i<34 else 25)+RA.uniform(-3,3),RA.uniform(34,40),1,RA.uniform(0,6),RA.uniform(.34,.38))
