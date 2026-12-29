Lancer un script dans powershell : python .\fichier.py   #mettre run ca marche pas

f-string : il faut tjrs mettre un : avant le format ( {xxxx:.2f} ) et ne pas mettre :.2f lorsqu'on appelle un tableau numpy entier (car c une vecteur et non un scalaire), donc lorsqu'on appelle vecteur numpy il faut utiliser np.round(la fontion, 2) pour arrondir le nb de chiffres apres la vergiule (mais numpy garde le resultat exacte en mémoire)

Comparateurs: >= et <= (jamais mettre l'égalité avant les crochets: => ou =<)

def f(m0, mf, isp): -> c des vbariables muettes locales dans la fonction ; return uniquement dans une fonction    #lorsqu'on définis une  fonction ca fais aucun calcul,  mais lorsqu'on assisgne des vrai variables et on appelle la fonction xxx = xxxxxxxx(m_ehudh, m_rfh, isp, x_rfyu) la à ce moment la la fonction se calcule

tableaux numpy (np.linspace) : calcul vectorisé case par case sans boucle for, indices négatives par exemple pour ship = np.linspace(0, 10, 11) , alors ship[0]= 0, ship[1]=1, ou ship[-1] = ship[11]=10, car le dernier element du tableau numpy est définit comme -1,   et le premier element est definiti comme zero,          #aussi garde de sésucité avec np.any(....) : np.any(condition) renvoie True/False 

Masques booléens : mask = dv >= 8700 , filtrage payloads[mask]   ---c-à-d dans la la liste ou tableau numpy payloads on va trier tous les élémenbts de la liste afin de cacher les element qui ne vérifie pas les conditipon de la variable mask (mask = dv >= 8700),               #aussi en code d'ingé, il faut vérifier len(...)>0 que l'element existe avant d'appliquer np.max(....) sinon ca va revoyer une erreur qui n'en est pas vraimenet une

MATPLOTLIB : fig, ax = plt.subplots()   ||||  tout ce qui se dessine va sur le ax.-----     |||||    et tout concernant les cadres va sur fig.------    |||||  fig.tight_layout()   cette fontion est à mettre juste avant d'enregistrer la figuere pour bien, cadrer les titres et legendes de la figure sans coupure des bords, 