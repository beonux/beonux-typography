title: Contrôles : boutons, champs et listes | Beonux
description: Boutons, champs, interrupteurs et listes : leur aspect et leur rôle dans chaque fenêtre de Beonux. Essayez-les ici, puis voyez lequel choisir.
crumb: Contrôles
headline: Une fenêtre connue, toutes connues.
lead: Un bouton a le même aspect et le même rôle dans chaque app de Beonux. Les champs, les interrupteurs et les listes aussi. Essayez-les ici.
---
## À vous d’essayer

Ils sont réels. Appuyez dessus, tapez dedans ou passez de l’un à l’autre avec la touche Tab.

<div class="specimen controls">
<div class="pair"><p class="term-name" id="c-buttons">Boutons</p><div class="set three" role="group" aria-labelledby="c-buttons"><button class="btn danger" type="button">Supprimer</button><button class="btn" type="button">Annuler</button><button class="btn main" type="button">Enregistrer</button></div></div>
<div class="pair"><p class="term-name" id="c-off">Bouton inactif</p><div class="set three" role="group" aria-labelledby="c-off"><button class="btn alone" type="button" disabled>Enregistrer</button></div></div>
<div class="pair"><label class="term-name" for="c-field">Champ</label><input id="c-field" type="text" placeholder="Rechercher une ville" autocomplete="off"></div>
<div class="pair"><label class="term-name" for="c-choice">Choix</label><select id="c-choice"><option>Tous les jours</option><option>En semaine</option><option>Une fois</option></select></div>
<div class="pair"><p class="term-name" id="c-side">Côte à côte</p><div class="set" role="radiogroup" aria-labelledby="c-side"><span class="pick"><input type="radio" name="c-look" id="c-light" checked aria-label="Clair"><label for="c-light">Clair</label></span><span class="pick"><input type="radio" name="c-look" id="c-dark" aria-label="Sombre"><label for="c-dark">Sombre</label></span></div></div>
<div class="pair"><p class="term-name">Interrupteur</p><div class="line"><label for="c-switch">Afficher les secondes</label><input class="switch" id="c-switch" type="checkbox" role="switch" aria-label="Afficher les secondes" checked></div></div>
</div>

## Dix règles

1. **Un seul bouton principal.** Au plus un bouton de la page porte la couleur d’accent. Il ne supprime jamais rien.
2. **Choisi, donc en couleur.** Ce qui est choisi ou activé a la couleur d’accent pour fond.
3. **Une seule hauteur.** Les boutons d’un même groupe ont la même taille. La couleur dit lequel compte.
4. **Des mots ou un symbole.** Les mots sont dans un bouton aux coins doux. Un symbole seul est dans un cercle.
5. **Inactif, et cela se voit.** Le fond disparaît, une ligne fine reste. Rien ne bouge, rien ne s’efface.
6. **Un réglage, une ligne.** Son nom est à gauche. Ce qui le change est au bord droit.
7. **Un symbole, un sens.** Un symbole a le même sens dans chaque app. Son nom apparaît sous le pointeur.
8. **Un appui se voit aussitôt.** Chaque contrôle change d’aspect pendant que vous appuyez.
9. **Entrée et Échap.** Entrée fait l’action principale, Échap permet de sortir.
10. **L’attente a sa place.** Un contrôle qui prend du temps le dit là où il est. Rien ne saute à côté.

## Les fenêtres

Chaque fenêtre a une petite barre au milieu de son bord supérieur. C’est sa poignée, et elle ne demande ni touche ni geste à connaître.

- **Déplacer une fenêtre :** faites glisser sa poignée.
- **Agir sur elle :** cliquez sur la poignée ou touchez-la. Quatre mots apparaissent, chacun avec ses touches.

<table>
<caption>Les quatre mots</caption>
<thead><tr><th scope="col">Mot</th><th scope="col">Son effet</th><th scope="col">Touches</th></tr></thead>
<tbody>
<tr><th scope="row">Largeur</th><td>passe de la moitié de l’écran à une largeur agréable à lire, puis à tout l’écran</td><td>Super + Alt + F</td></tr>
<tr><th scope="row">Garder visible</th><td>garde la fenêtre à sa place pendant que les autres défilent</td><td>Super + Alt + P</td></tr>
<tr><th scope="row">Masquer</th><td>range la fenêtre, et son symbole dans le dock la ramène</td><td>Super + Alt + Y</td></tr>
<tr><th scope="row">Fermer</th><td>ferme la fenêtre</td><td>Super + Alt + W</td></tr>
</tbody>
</table>

Appuyez sur Échap pour quitter ces mots. Une fenêtre qui occupe tout l’écran n’a pas de poignée.

## Lequel choisir

<table>
<caption>Le contrôle pour chaque tâche</caption>
<thead><tr><th scope="col">On veut</th><th scope="col">Choisir</th></tr></thead>
<tbody>
<tr><th scope="row">faire quelque chose</th><td>un bouton avec des mots</td></tr>
<tr><th scope="row">lire, ajouter ou fermer</th><td>un bouton rond avec son symbole</td></tr>
<tr><th scope="row">activer ou désactiver</th><td>un interrupteur</td></tr>
<tr><th scope="row">choisir entre deux à cinq mots courts</th><td>des boutons côte à côte</td></tr>
<tr><th scope="row">choisir parmi beaucoup</th><td>un choix qui ouvre une liste</td></tr>
<tr><th scope="row">régler une heure</th><td>des molettes</td></tr>
<tr><th scope="row">taper un nom ou rechercher</th><td>un champ</td></tr>
<tr><th scope="row">aller dans une autre partie de l’app</th><td>la barre latérale, ou des onglets si la fenêtre est étroite</td></tr>
</tbody>
</table>

## Les tailles

Un doigt a besoin de place. Tout ce que vous voyez se touche sur au moins 44 points sur 44.

<table>
<caption>Tailles en points</caption>
<thead><tr><th scope="col">Contrôle</th><th scope="col">À voir</th><th scope="col">À toucher</th><th scope="col">Coins</th></tr></thead>
<tbody>
<tr><th scope="row">Bouton, champ ou choix</th><td>34 de haut</td><td>44 de haut</td><td>8</td></tr>
<tr><th scope="row">Bouton rond</th><td>34</td><td>44 sur 44</td><td>cercle</td></tr>
<tr><th scope="row">Grand bouton rond</th><td>89</td><td>89</td><td>cercle</td></tr>
<tr><th scope="row">Interrupteur</th><td>42 sur 26</td><td>68 sur 52</td><td>bouts ronds</td></tr>
<tr><th scope="row">Onglet</th><td>55 de haut</td><td>55 de haut</td><td>29</td></tr>
</tbody>
</table>

Sur une page web, un contrôle mesure aussi 44 de haut à voir.

## Les distances

Chaque distance est un pas du [nombre d’or](/fr/golden-ratio/).

<table>
<caption>Distances en points</caption>
<thead><tr><th scope="col">Entre</th><th scope="col">Distance</th></tr></thead>
<tbody>
<tr><th scope="row">deux boutons côte à côte</th><td>8</td></tr>
<tr><th scope="row">un nom et le contrôle au-dessous</th><td>8</td></tr>
<tr><th scope="row">un symbole et son mot</th><td>8</td></tr>
<tr><th scope="row">le bord d’un contrôle et son contenu</th><td>13</td></tr>
<tr><th scope="row">deux groupes d’une page</th><td>21</td></tr>
<tr><th scope="row">la page et le bord de sa fenêtre</th><td>21, ou 34 dans une grande fenêtre</td></tr>
</tbody>
</table>

Dans une liste, une ligne fine remplace la distance.

## Les états

Aucun état ne se lit à la couleur seule. Une ligne, un fond ou un mot change aussi.

- **Sous le pointeur :** la ligne passe de 1 à 2 points.
- **Pendant l’appui :** le fond change, et la ligne prend la couleur d’accent.
- **Atteint au clavier :** une ligne de 2 points, de la couleur du texte.
- **Pas compris :** le champ reçoit une forte ligne rouge. Vos mots restent.

## Pour les développeurs

Le code et toutes les mesures sont dans [beonux-common](https://github.com/beonux/beonux-common). Une app y prend ses contrôles et ne dessine pas les siens. Elle laisse 36 points libres pour la poignée, au milieu de son bord supérieur. Un programme vérifie la place pour le doigt, les tailles et le contraste.
