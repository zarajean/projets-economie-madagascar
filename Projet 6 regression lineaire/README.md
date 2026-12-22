# Projet 6 : L'inflation et la variation annuelle du PIB/habitant de Madagascar

## Question
L'inflation aide-t-elle à expliquer la variation annuelle du PIB/habitant de Madagascar ? (1991-2025)

## Méthode
Régression linéaire simple (`statsmodels`) avec :
- X = l'inflation (en %)
- Y = la variation annuelle du PIB/habitant (en %)

## Résultats
| Indicateur | Valeur |
|---|---|
| Coefficient de l'inflation | −0,092 |
| Constante | 0,63 |
| R² (coefficient de détermination) | 0,044 |
| p-value | 0,23 |
| Nombre d'observations | 35 |

![Régression](regression_lineaire.png)

## Conclusion
- Sur le graphique, les points sont dispersés même avec des années de même niveau d'inflation, donc l'inflation est un mauvais indice pour deviner la variation annuelle du PIB/habitant (R² = 0,044).
- La droite descend : quand l'inflation augmente de 1 point, la variation annuelle du PIB/habitant est en moyenne plus basse d'environ 0,09 point. Cette pente est faible.
- La p-value est de 0,23, donc plus grande que 0,05. On ne peut pas affirmer que cette relation n'est pas due au hasard.
- Même si deux valeurs évoluent ensemble, cela ne prouve pas que l'une cause l'autre : une autre cause peut agir sur les deux (par exemple la crise politique de 2002).

## Sources
- Our World in Data, CC BY 4.0 (PIB/habitant)
