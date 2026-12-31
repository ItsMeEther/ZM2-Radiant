<p align="center"><img src="pictures/zm2.jpg" alt="ZM2" width="100%"></p>

<h1 align="center">ZM2 Radiant</h1>

<p align="center"><b>The map editor of ZM2.</b><br>Draw a room, paint it, put zombies at the windows and play it.</p>

<p align="center">
<a href="#your-first-map">Your first map</a> &nbsp;•&nbsp;
<a href="#what-it-can-do">What it can do</a> &nbsp;•&nbsp;
<a href="#share-something">Share something</a> &nbsp;•&nbsp;
<a href="#rules">Rules</a> &nbsp;•&nbsp;
<a href="https://github.com/ItsMeEther/ZM2-Mods">Finished mods and maps</a>
</p>

<p align="center"><img src="pictures/editor.png" alt="The editor: the room from above on the left, the room itself and the textures on the right" width="100%"></p>

This page is the editor's own shelf: **prefabs, models, characters, animations, textures, sounds and scripts**, made by the people who build maps with it. You get them inside the editor, with a preview: **Game > Download prefabs, models, scripts and more**.

## Your first map

The start room is a small zombies map that already works. You only build on.

| 1. Draw a wall | 2. Paint it |
| :---: | :---: |
| <img src="pictures/draw.png" alt="Drag in the white view and the wall appears in the room"> | <img src="pictures/paint.png" alt="Click a texture and the wall wears it"> |
| **3. Add a model** | **4. Play it** |
| <img src="pictures/model.png" alt="Drag a model out of the list into the room"> | <img src="pictures/play.png" alt="Game, Build and play"> |

The editor shows all ten steps: **Game > Your first map**.

<p align="center"><img src="pictures/played.jpg" alt="A room built with ZM2 Radiant, played in the game: zombies tear the boards off a window" width="100%"><br><sub>A small room built with ZM2 Radiant, played in the game</sub></p>

## What it can do

<table>
<tr><td width="200"><b>Everything of the game</b></td><td>Over 35,000 models and 34,000 sounds, and every texture, effect and weapon, read straight from the game's own files. Nothing to unpack, no second copy.</td></tr>
<tr><td width="200"><b>Start from any map</b></td><td>An empty room or a map of the game. The game's own map always stays as it is.</td></tr>
<tr><td width="200"><b>The look you want</b></td><td>Give your map the light and colours of World at War, Black Ops, Black Ops II, Black Ops III, Advanced Warfare or Online.</td></tr>
<tr><td width="200"><b>Your own things</b></td><td>Bring in models, people and animations out of Blender, pictures, sounds and scripts.</td></tr>
<tr><td width="200"><b>Build and play</b></td><td>One click saves the map, builds it and starts the game in it.</td></tr>
</table>

<p align="center"><img src="pictures/assets.png" alt="The window with the sounds of the game, searched for the word laugh" width="80%"><br><sub>Game > Assets of all games: search, listen, place it in the map</sub></p>

## Share something

1. Make a folder `things/<short-name>/` with your files.
2. Put a `thing.json` in it:

   ```json
   {
    "name": "Old water tower",
    "kind": "prefab",
    "maker": "your name",
    "licence": "Anyone may use it, please name me",
    "about": "What it is and how to use it.",
    "version": "1"
   }
   ```

3. Add a `picture.jpg` or `picture.png`.
4. Open a pull request. It shows up in the editor once it is accepted.

What goes into the folder depends on what it is. Click on yours:

<details>
<summary><b>Prefab</b> &nbsp; <code>"kind": "prefab"</code></summary>

The `.map` file of the prefab. It only points to things of the game or in its own folder.

</details>

<details>
<summary><b>Model</b> &nbsp; <code>"kind": "model"</code></summary>

Your `.glb` files ( out of Blender: File > Export > glTF 2.0, Format "glTF Binary" ) and a `models.txt`, one line for each model, with tabs between:

| name | file | solid | units per metre |
| --- | --- | --- | --- |
| `yourname_lamp` | `lamp.glb` | `solid` or `through`: players and zombies bump into it or not | `39.37` is life size |

- Its pictures have to be inside the file. That is how Blender saves it.
- A material without a picture that is called like a texture of the game wears that texture.
- Start the name with something of your own.

</details>

<details>
<summary><b>Character</b> &nbsp; <code>"kind": "character"</code></summary>

The same as a model, with `person` or `zombie` in place of `solid`: somebody who stands in a map, or the look its zombies get.

The `.glb` needs a skeleton of a person. Mixamo, Rigify, Unreal and others work: it is put on the bones of the game by itself.

</details>

<details>
<summary><b>Animation</b> &nbsp; <code>"kind": "animation"</code></summary>

The same as a model, with `person` in place of `solid`. The `.glb` may hold a skeleton with its animations and nothing else.

</details>

<details>
<summary><b>Texture</b> &nbsp; <code>"kind": "texture"</code></summary>

Your `.dds` files ( DXT1, DXT5 or plain 32 bit, with all smaller sizes ) and a `textures.txt`, one line for each texture, with tabs between:

| name | kind | | colour | bumps | shine |
| --- | --- | --- | --- | --- | --- |
| `yourname_brick` | `solid`, `cutout` or `blended` | `0` | `brick_c.dds` | may be empty | may be empty |

</details>

<details>
<summary><b>Sound</b> &nbsp; <code>"kind": "sound"</code></summary>

Your `.wav` files ( uncompressed, one or two channels, 8000 to 48000 Hz ) and a `sounds.txt`, one line for each sound, with tabs between:

| name | file | how often | how loud | full loudness up to | silent from |
| --- | --- | --- | --- | --- | --- |
| `yourname_wind` | `wind.wav` | `once` or `loop` | `0` to `1` | a distance | a distance |

- `0` and `0` as distances: heard everywhere the same.
- Start the name with something of your own. A map can have each name once.

</details>

<details>
<summary><b>Script</b> &nbsp; <code>"kind": "script"</code></summary>

Lay the files out as in a map ( `maps/_rain.gsc` ) and name in `thing.json` what starts it:

```json
"call": "maps\\_rain::main"
```

</details>

## Rules

- Only what you made yourself or may share. **Nothing taken out of a game:** no models, pictures, sounds or scripts of Call of Duty or any other game.
- **No programs.** Only `.map`, `.gsc`, `.csc`, `.txt`, `.png`, `.jpg`, `.dds`, `.wav` and `.glb` files are taken.
- A prefab only points to things of the game or in its own folder.

Finished maps and mods have [a page of their own](https://github.com/ItsMeEther/ZM2-Mods).

<details>
<summary>For whoever looks after this page</summary>

After accepting something, run `make_index.py`. It checks everything and writes `index.json`, the list the editor reads. Commit that file too.

</details>

---

<p align="center"><sub>ZM2 is made by fans. It does not belong to Activision or Treyarch and is not supported by them.<br>Call of Duty is a trademark of Activision.</sub></p>
