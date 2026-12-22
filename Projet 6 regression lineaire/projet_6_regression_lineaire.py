import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.api as sm
from projet_4_pib_inflation import lecture_donnee,filtre_donnee, fusion_donnee,variation_annuelle_pib

INFLATION="inflation_donnee_complete.csv"
PIB="gdp-per-capita-worldbank.csv"
CODE_PAYS="MDG"
AGREGAT1='inflation'
AGREGAT2='la variation annuelle'
inflation_donnee_lue=lecture_donnee(INFLATION)
pib_donnee_lue=lecture_donnee(PIB)
filtree_inflation=filtre_donnee(inflation_donnee_lue,CODE_PAYS,"Inflation, consumer prices (annual %)","inflation",AGREGAT1)
filtree_pib=filtre_donnee(pib_donnee_lue,CODE_PAYS,"GDP per capita","pib",'pib')

variation_pib=variation_annuelle_pib(filtree_pib,'pib')
inflation_et_variation=fusion_donnee(filtree_inflation,variation_pib[['Year','variation_annuelle']]).dropna()
# print(donnee_utile)
X = sm.add_constant(inflation_et_variation['inflation'])
modele = sm.OLS(inflation_et_variation['variation_annuelle'], X).fit()

print(modele.summary())

coefficient=modele.params['inflation']
constante=modele.params['const']
r_carré=modele.rsquared
p_values=modele.pvalues['inflation']
print(f"Le coefficient de l'inflation est {coefficient:,.4f}")
print(f"La constante est {constante:,.4f}")       
print(f"Le R² est {r_carré:,.4f}")                
print(f"La p-values est {p_values:,.4f}")    
print(f"Le nombre d'observation est {int(modele.nobs)}")

print(f"Si {AGREGAT1} augmente de 1 poitnt, {AGREGAT2} varie en moyenne de {coefficient:,.4f} points.")

plt.scatter(inflation_et_variation['inflation'], inflation_et_variation['variation_annuelle'])
plt.plot(inflation_et_variation['inflation'], modele.predict(X))
            
plt.title("Inflation et variation PIB/habitant en %")
plt.xlabel("Inflation en %")
plt.ylabel("Variation pib en %")
plt.tight_layout()
plt.savefig("regression_lineaire.png")
plt.show()


#   Le signe donne le sens (+ ou -).
# - R² (entre 0 et 1) : part de la variation de y expliquée par x.
#   Proche de 0 = peu expliquée. R² = corrélation au carré (régression simple).
# - p-value : si < 0,05 → significatif à 5 % ; sinon on ne peut pas conclure
#   que la relation n'est pas due au hasard.
# - Corrélation ≠ causalité.



