# EP03 script: exact copy of Df_vZzphGga ("wave back", 2.24M likes, their biggest)

Their script is translated line for line, with their shots one to one and their timing (31.5 s).
Opens with "Se você…" and ends with "…porque" plus a hard cut. Theirs already does both.

**Cast**
- Valdir (bald, white tee, jeans): waves back by mistake.
- Jefferson (yellow tee, brown trousers): the one waving. He wears a navy suit at the wedding.
- Bruna (red top, jeans): the person behind Valdir. She is the bride at the end.
- Seu Jorge: the priest. Wedding guests fill the pews.

## Narration (PT-BR, about 80 words)
Se você acena de volta, mas a pessoa tava acenando pra quem tá atrás de você,
a maioria das pessoas finge que tava ajeitando o cabelo.
Isso é um erro.
Veja bem, agora você é um mentiroso.
São três passos.
Primeiro, nunca pare de acenar.
Suba no poste mais perto e acene com os dois braços.
Segundo, siga ele até em casa.
Acene por todas as janelas da casa dele ao mesmo tempo.
Terceiro, no casamento dele, quando o padre perguntar se alguém se opõe,
levante e acene.
Ele finalmente vai acenar de volta, porque…

## Shot by shot

| Their time | Their line | PT-BR line | Shot (copied from theirs) |
|---|---|---|---|
| 0.0–1.5 | If someone waves | Se você acena de volta, | **Frame 0, already moving:** sunny pavement, low camera behind Jefferson. He walks away from us with his arm up waving. Valdir is ahead of him, walking towards us and waving back. |
| 1.5–2.0 | and you wave back, | | Same shot. Valdir's arm goes fully up and he grins. Bruna is just visible behind him. |
| 2.0–4.1 | but they were waving at the person behind you, | mas a pessoa tava acenando pra quem tá atrás de você, | Mid shot of Valdir walking towards camera, arm straight up, open hand. Jefferson walks past him out of frame left. |
| 4.4–6.4 | most people turn it into a hair fix. | a maioria das pessoas finge que tava ajeitando o cabelo. | Close-up of Valdir. His waving hand comes down and smooths the top of his **bald** head, three strokes. His face stays dead straight. |
| 6.9–7.6 | That's a mistake. | Isso é um erro. | Tighter close-up, hand still on his head, eyes sliding sideways. Blue house behind him. |
| 8.0–9.4 | You see, now you're a liar. | Veja bem, agora você é um mentiroso. | Wide shot from in front. Jefferson and Bruna walk side by side towards camera. Valdir is between them, still "fixing his hair". Bruna points at him. |
| 9.8–10.6 | There are three steps. | São três passos. | From behind Valdir. He raises his arm again towards Jefferson far up the street. |
| 11.0–12.4 | First, never stop waving. | Primeiro, nunca pare de acenar. | **Night.** Low angle: Valdir is at the top of a lamppost, the lamp glowing next to him, both arms up. Jefferson's shoulder is in the foreground at the bottom. |
| 12.8–13.5 | Climb the nearest lamppost | Suba no poste mais perto | Top-down shot looking straight down the lamppost: Valdir clinging to the top, Jefferson tiny on the pavement below. |
| 13.5–15.3 | and wave with both arms. | e acene com os dois braços. | Valdir crouched on the lamp bar, waving both arms against a deep-blue sky. |
| 15.9–17.6 | Second, follow them home. | Segundo, siga ele até em casa. | Night street under the streetlights. Valdir walks behind Jefferson with both arms up. Jefferson stares straight ahead. |
| 17.6–18.8 | | | Same shot, closer. |
| 18.9–19.8 | Wave through every window | Acene por todas as janelas | Inside Jefferson's house. He eats alone at a checked tablecloth under a bare hanging bulb. The wall of windows behind him has a Valdir in every one, eyes glowing, waving. |
| 19.8–21.4 | of their house at once. | da casa dele ao mesmo tempo. | Jefferson mid-shot, fork at his mouth, frozen. Behind him the window grid is full of waving Valdirs. Push in. |
| 22.5–23.5 | Third, at their wedding, | Terceiro, no casamento dele, | Church interior: stained-glass windows, candles, full pews, the altar at the far end. |
| 23.5–25.7 | when the priest asks if anyone objects, | quando o padre perguntar se alguém se opõe, | Seu Jorge the priest, close-up, book open, purple stole, stained glass behind him. The bride's veil is out of focus in the foreground. |
| 26.1–26.8 | stand up | levante | Valdir stands up in the middle of the pews, deadpan. Guests turn. |
| 26.8–27.3 | and wave. | e acene. | Valdir with both arms up, a light on his face, stained glass behind. |
| 27.3–28.8 | | | Wide shot from the back of the church. The groom (Jefferson, navy suit) looks back down the aisle. Valdir waves at the far end. |
| 29.1–30.0 | They'll finally wave back | Ele finalmente vai acenar de volta, | At the altar: Jefferson in a navy suit and red tie, Bruna in white, the priest. The guests' hands go up in the foreground. |
| 30.0–31.5 | because… | porque… | Jefferson slowly raises his hand and waves back. **Hard cut** to frame 0. |

## Why it's their biggest (keep all of this)
- Frame 0 gets the joke on mute. The wave is already happening, and it's something everyone has done.
- The hair fix on a bald head is a visual gag inside the setup.
- It escalates physically: one lamppost, then every window at once, then a full wedding.
- The ending pays off the setup. The groom finally waves back, and "porque…" cuts before the reason, so people rewatch.

## New assets needed
- **Day street:** reuse EP02's. Add one blue house with white trim (their 7 s shot).
- **Night street:** a lamppost that can be climbed. Poly Haven `street_lamp_01` plus a crossbar.
- **Window wall:** a house wall with a 3×3 window grid. Valdir is copied into each window with glowing eyes (the glow-eye setup from EP02).
- **Kitchen:** a table with a checked tablecloth, a plate and a bare bulb.
- **Church:**
  - pews, an altar, candles and stained-glass windows (a canvas texture, emissive);
  - a navy suit for Jefferson, a white dress and veil for Bruna, and a purple stole for the priest. Checking MakeHuman's clothes library for all three;
  - about 15 seated guests, made by duplicating the existing cast with different shirt colours.
- **Mixamo moves:** Walking + Waving (already downloaded), a hair-fix gesture, a lamppost climb/hang, sitting in a pew → standing, and sitting at a table eating.
