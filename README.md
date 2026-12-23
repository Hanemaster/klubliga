# Flesh and Blood klubliga

Månedlig Flesh and Blood-liga i klubben. Play-in hver tirsdag, finaleaften (Top 8) den første tirsdag i måneden.

Siden: https://hanemaster.github.io/klubliga/

- Data (spillere, tilmeldinger, kampe, brackets) ligger i Firebase (Firestore).
- Arrangøren logger ind med Google nederst på siden.

Demo (opdigtede spillere, intet gemmes): https://hanemaster.github.io/klubliga/demo/

- `index.html` er den rigtige side og indeholder ingen demo-kode.
- `demo/index.html` bygges ud fra `index.html` med `python3 tools/build_demo.py`.
  Demo-data og demo-bjælken ligger i `tools/demo-block.js`, `tools/demo-vars.js` og `tools/demo-bar.html`.

Flesh and Blood klubliga is in no way affiliated with Legend Story Studios. Hero-artwork © Legend Story Studios. Flag: flag-icons (MIT).
