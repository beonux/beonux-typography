title: Le nombre d’or dans nos lettres | Beonux Typographie
description: Un nombre, environ 1,618, relie nos tailles de texte, les courbes des titres et l’ouverture du x. Ce qui le suit, ce qui ne le suit pas, et nos contrôles.
crumb: Le nombre d’or
headline: Le nombre d’or
lead: Un seul nombre relie nos tailles, nos courbes et notre x. Nous ne faisons pas que le dire. Une preuve par ordinateur contrôle les fichiers de polices.
---
## Les tailles

Prenez une taille, multipliez-la par environ 1,618, arrondissez : voici la suivante. Deux courtes suites donnent les sept tailles.

- 11, 18, 29
- 13, 21, 34, 55

<div class="specimen">
<p class="f-display w6"><span class="f-sans s13">a</span> <span class="f-sans s21">a</span> <span class="s34">a</span> <span class="s55">a</span></p>
<p class="cap">13, 21, 34 et 55 px</p>
</div>

## Les courbes

Les lettres rondes de Beonux Display sont un peu plus pleines que celles de Beonux Sans. Le pas entre les deux est une puissance du nombre d’or.

<div class="specimen">
<p class="f-sans s55 w6">Bonne nuance</p>
<p class="cap">Beonux Sans</p>
<p class="f-display s55 w6">Bonne nuance</p>
<p class="cap">Beonux Display</p>
</div>

## Le x

L’ouverture [du x](/fr/the-x/) est la largeur de son trait, divisée par une puissance du nombre d’or.

## Ce qui ne le suit pas

Nous préférons vous le dire.

- **Les hauteurs et l’espacement du texte normal.** Ils viennent d’Inter, la police libre à l’origine de Beonux Sans. Ils rendent le petit texte facile à lire : nous les gardons.
- **Le x des graisses les plus fines.** Son ouverture a une taille minimale, pour ne jamais se fermer à l’écran.
- **Les très petits arrondis.** Les points d’une lettre sont posés sur une grille. Sur une courbe minuscule, l’arrondi cache le pas exact : nous les comptons à part.

## Nos contrôles

Nous mesurons les fichiers de polices, pas nos dessins. Puis [Lean](https://lean-lang.org/), un programme qui vérifie des preuves, compare les courbes et le x à la règle. Il recommence à chaque changement.

Les mesures et la preuve sont ouvertes. Vous pouvez les lancer vous-même depuis le [dépôt des polices](https://github.com/beonux/beonux-fonts).
