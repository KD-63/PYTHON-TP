groupe = input("vous etes combien dans le groupe ?: ");
groupe=int(groupe);
# total = 0 ;
billet = 10000 ;
lesPrix=[]
for i in range (groupe):
  age= int(input("quel est votre age ?: "))
  if age <18 :
    reduction = (billet * 50)/100;    
  elif age >=18 and age <25 :
    reduction  = (billet * 30)/100;
  elif age >=26 and age <64 :
    reduction = (billet * 10)/100;
  else :
    reduction = (billet * 40)/100;
  
  prix = billet - reduction ;
  lesPrix.append(prix) ;
  # total = total + prix ;
total=sum(lesPrix) ;
print(f"le prix total est de {total} fcfa");
