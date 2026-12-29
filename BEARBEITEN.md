# Leitfaden bearbeiten und veröffentlichen

| Branch | Inhalt | Webseite |
|---|---|---|
| `master` | veröffentlichte Fassung | entsteht automatisch in `docs/` |
| `entwurf` | Arbeitsstand für die nächste Version | Vorschau im Branch `vorschau`, entsteht automatisch |

**Vorschau einschalten (einmalig, im Fork):** Settings > Pages > Branch `vorschau`, Ordner `/ (root)`, Save. Danach zeigt
https://magnus-rode.github.io/lernos-digitale-zusammenarbeit/ den Entwurf.

**Texte ändern:** nur in `de/src` und `en/src`. Der Aufruf von mkdocs auf dem eigenen Rechner ist nicht mehr nötig.

**Nie in `docs/` ändern.** Der Ordner wird bei jeder Veröffentlichung neu erzeugt, Änderungen dort gehen verloren.

**Entwurf veröffentlichen:** Pull Request von `entwurf` nach `master` stellen und mergen.

**Kleine Korrektur sofort veröffentlichen:** direkt in `master` ändern. Danach `master` in `entwurf` mergen, damit die
Korrektur auch im Entwurf steht.

**Word, PDF und E-Book** werden von Hand parallel gepflegt, damit die Verlinkungen darin stimmen. Die Automatik fasst
sie nicht an. Größere Textänderungen also auch in der Word-Fassung nachziehen.

Die mkdocs-Version steht in `.github/mkdocs/requirements.txt`.
