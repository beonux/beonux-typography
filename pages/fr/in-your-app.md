title: Les polices dans votre application | Beonux Typographie
description: De courts exemples pour le web, GTK et Qt. Choisir les polices Beonux, adapter les lettres à leur taille et garder les chiffres en place.
crumb: Dans votre application
headline: Les polices dans votre application
lead: Sur Beonux, les polices sont déjà là. Nommez-les, choisissez un style, et c’est prêt.
---
## Sur le web

Chargez la police, puis laissez le navigateur adapter les lettres à leur taille.

```css
@font-face {
  font-family: "Beonux Sans";
  src: url("beonux-sans.woff2") format("woff2");
  font-weight: 100 900;
}

body {
  font: 400 1rem/1.6 "Beonux Sans", system-ui, sans-serif;
  font-optical-sizing: auto;
}

h1 { font-family: "Beonux Display", "Beonux Sans", sans-serif; }
.clock { font-variant-numeric: tabular-nums; }
```

Donnez les tailles en `rem`. Le texte suit alors la taille choisie dans le navigateur.

## Dans une application GTK

GTK adapte tout seul les lettres à leur taille. Il suffit de nommer la police.

```css
window { font-family: "Beonux Sans"; font-size: 13px; }
.page-title { font-family: "Beonux Display", "Beonux Sans"; font-size: 29px; font-weight: 700; }
.clock { font-feature-settings: "tnum"; }
```

## Dans une application Qt

Sous Linux, Qt n’adapte pas les lettres tout seul. Pour un texte de 21 px et plus en Beonux Sans, réglez-le vous-même.

```qml
Text {
    font.family: "Beonux Sans"
    font.pixelSize: 21
    font.variableAxes: ({ "opsz": 21 })
}
```

La valeur va de 14 à 32. Au-delà de 32 px, gardez 32. Beonux Display n’en a pas besoin.

Pour une horloge ou un compteur, ajoutez des chiffres égaux :

```qml
font.features: ({ "tnum": 1 })
```

## Vérifier votre travail

- Regardez chaque fenêtre en Dusk et en Porcelaine.
- Choisissez la plus grande taille de texte. Rien n’est coupé, rien ne se chevauche.
- Essayez une langue longue, comme l’allemand.
- Cherchez un x dans vos titres. Dans Beonux Display, il a quatre bras.
