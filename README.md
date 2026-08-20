### PROBABILITYLAB

# Description

ProbabilityLab est un projet python qui permet de simuler expérimentalement à loi des grands nombres à partir des simulations des lancer de dé

Le programme compare la fréquence expérimentale et la probabilité théorique d'un dé équilibré


## Object

Le projet a pour but de nous montrer que plus le nombre de lancer augmente plus la fréquence expérimentale se rapproche de la probabilité théorique diminue

Le projet cherche également à observer l'évolution de l'écart entre l'expérience et la théorie.


## Mathématique

Pour un dé à 6 face, la probabilité en pourcentage d'obtenir une face est :

Pb_Th= (1/6)*100  = 16,66666666666667

Pour chaque nombre de lancers, le programme calcule la fréquence expérimentale
de chaque face puis mesure son écart avec la probabilité théorique.

L'écart moyen est calculé en prenant la moyenne des écarts absolus des
six faces.


## Fonctionnement

Le programme teste plusieurs nombres de lancers :

- 10
- 100
- 1 000
- 10 000
- 100 000
- 1 000 000


Pour chaque valeur, trois expériences indépendantes sont réalisées.

Pour chaque expérience :

1. Le dé est lancé plusieurs fois.
2. Les résultats sont comptabilisés.
3. Les fréquences des six faces sont calculées.
4. L'écart entre chaque fréquence et la probabilité théorique est calculé.
5. L'écart moyen est obtenu.
6. Les résultats des trois expériences sont ensuite moyennés.

## Résultats


Un exemple de résultat obtenu est :

| Nombre de lancers | Écart moyen |
|------------------:|------------:|
| 10                | 8,52 %      |
| 100               | 3,00 %      |
| 1 000             | 0,94 %      |
| 10 000            | 0,34 %      |
| 100 000           | 0,06 %      |
| 1 000 000         | 0,03 %      |


On observe qu'au fur et à mésure que le nombre de lancer augmente, l'écart moyens diminue

## Etude de 1/√n

Le projet étudie également la relation entre l'écart et :

1/√n

où `n` représente le nombre de lancers.

Le programme compare la courbe expérimentale avec un modèle de la forme :

E ≈ C × 1/√n

Les deux courbes présentent une évolution similaire.

Cela suggère expérimentalement que l'écart diminue approximativement
comme 1/√n.

## Technologie utilisées

- Python
- NumPy
- Matplotlib
- Module `random`

###### Installation et utilisation

### 1. Cloner le projet

```bash
git clone <URL_DU_REPOSITORY>



