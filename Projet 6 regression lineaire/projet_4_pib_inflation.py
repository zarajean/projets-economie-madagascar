import pandas as pd
import matplotlib.pyplot as plt

INFLATION="inflation_donnee_complete.csv"
PIB="gdp-per-capita-worldbank.csv"
CODE_PAYS="MDG"

def lecture_donnee(fichier):
    donnee=pd.read_csv(fichier)
    
    return donnee

def filtre_donnee(donnee,code_pays,nom_colone_avant,nom_colone_aprés,agregat):
    donnee_filtree=donnee[donnee["Code"]==code_pays]
    donnee_filtree=donnee_filtree.rename(columns={nom_colone_avant:nom_colone_aprés})
    donnee_prete=donnee_filtree[['Year',agregat]]
    return donnee_prete

def fusion_donnee(donnee1,donnee2):
    donnee_fusionnée=donnee1.merge(donnee2,on='Year')
    return donnee_fusionnée

def variation_annuelle_pib(donnee,agregat):
    donnee=donnee.copy()
    donnee["variation_annuelle"]=donnee[agregat].pct_change(fill_method=None)*100
    return donnee

def correlation_pib_inf(donnee,agregat1,agregat2):
    correlation=donnee[agregat1].corr(donnee[agregat2])
    return correlation

def interprete_corr(correlation,x,y):
    correlation=correlation.round(2)
    if correlation>0:
        print(x,'et', y,'ont une corrélation positive:',correlation)
        print(f"cela veut dire que les deux bougent dans le même sens.")
        if correlation<0.5:
            print(f"\nMais avec une valeur de {correlation} faible")
            print(f"cela signifie que: « le lien linéaire entre les deux est faible ».")
        else:
            print(f"\nLes deux sont donc fortement corrélés.\n")
    else:
        print(f"{x} et {y} ont une corrélation négative: {correlation}")
        if abs(correlation)<0.5:
            print(f"\nMais avec une valeur de {correlation} faible")
            print(f"cela signifie que « le lien linéaire entre les deux est faible ».")
        else:
            print(f"\nLes deux sont donc fortement corrélés\n")

    print("Attention! Une corrélation peut-être influencée par des valeurs extrêmes.")
    # print("Si les données ont quelques valeurs extrêmes, il est conseillé de ")

def graphique_ax_verticaux(donnee):
    fig, ax1 = plt.subplots()
    # courbe de gauche
    ax1.plot(donnee['Year'], donnee['pib'], color="tab:blue", label="PIB par habitant")
    ax1.set_xlabel("Années")
    ax1.set_ylabel("PIB/habitant", color="tab:blue")

    # deuxième axe, à droite, qui partage le même axe horizontal
    ax2 = ax1.twinx()
    ax2.plot(donnee['Year'], donnee['inflation'], color="tab:red", label="Inflation")
    ax2.set_ylabel("Inflation", color="tab:red")

    # une seule légende pour les deux courbes
    lignes1, noms1 = ax1.get_legend_handles_labels()
    lignes2, noms2 = ax2.get_legend_handles_labels()
    ax1.legend(lignes1 + lignes2, noms1 + noms2)

    plt.title("L'inflation et le PIB/habitant")
    fig.tight_layout()
    plt.savefig("inflation_PIB.png")
    plt.show()
        


def titre(texte):
    i="="*50
    print(f"{i}\n{texte}\n{i}")

# _ _ _ _ _ PRINCIPAL _ _ _ _ _

def main():
    donnee_inflation_lu=lecture_donnee(INFLATION)
    donnee_pib_lu=lecture_donnee(PIB)

    titre("Le tableau du travail")

    donnee_inflation=filtre_donnee(donnee_inflation_lu,CODE_PAYS,"Inflation, consumer prices (annual %)","inflation",'inflation')
    donnee_pib=filtre_donnee(donnee_pib_lu,CODE_PAYS,"GDP per capita","pib",'pib')

    pib_inflation=fusion_donnee(donnee_inflation,donnee_pib)
    print(f"Le tableau PIB-INFLATION a {pib_inflation.shape[0]} lignes")
    print(f"Soit {pib_inflation['Year'].nunique()} années en commun PIB-INFLATION\n")

    titre("Variation annuelle PIB par habitant de Madagascar en %")

    pib_donnee_variation=variation_annuelle_pib(donnee_pib,'pib').sort_values(by='variation_annuelle',ascending=True)
    print(pib_donnee_variation[['Year','variation_annuelle']].head())

    titre("La variation annuelle PIB et l'inflation")

    pib_et_inflation=fusion_donnee(donnee_inflation,pib_donnee_variation[['Year','variation_annuelle']])
    correlation=correlation_pib_inf(pib_et_inflation,'inflation','variation_annuelle')
    print(f"On obtient {correlation.round(2)} de corrélation\n")

    interprete_corr(correlation,"le PIB par habitant","l'inflation")
    annees=[2002,2009,2020,1991]
    extrait=pib_et_inflation[pib_et_inflation['Year'].isin(annees)]
    print(extrait.sort_values(by='Year',ascending=True))

    titre("Corrélation sans extrême")
    sans_extreme=pib_et_inflation[pib_et_inflation['inflation']<30]
    correlation_sans_extrem=sans_extreme['inflation'].corr(sans_extreme['variation_annuelle'])
    print('La corrélation sans extrême est ',correlation_sans_extrem)
    interprete_corr(correlation_sans_extrem,"le PIB par habitant","l'inflation")
    inflation_et_pib=fusion_donnee(donnee_inflation,donnee_pib)
    graphique_ax_verticaux(inflation_et_pib)


if __name__=="__main__":
    main()






