# Things for ZM2 Radiant

Prefabs, models, characters, animations, textures, sounds and scripts for maps, made by the people who use ZM2 Radiant. In the editor: Game > Download prefabs, models, scripts and more.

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

For a script, lay the files out as in a map ( `maps/_rain.gsc` ) and name what starts it: `"call": "maps\\_rain::main"`.

For textures, add your `.dds` files ( DXT1, DXT5 or plain 32 bit, with all smaller sizes ) and a `textures.txt`, one line for each texture, with tabs between: name, `solid` or `cutout` or `blended`, `0`, colour picture, bumps, shine. The last two may be empty.

For models, add your `.glb` files ( out of Blender: File > Export > glTF 2.0, Format "glTF Binary" ) and a `models.txt`, one line for each model, with tabs between: name, file, `solid` or `through` ( players and zombies bump into it or not ), units of the game per metre ( `39.37` is life size ). Its pictures have to be inside the file, that is how Blender saves it. A material without a picture that is called like a texture of the game wears that texture. Start the name with something of your own, `yourname_lamp`.

For characters ( `"kind": "character"` ) the same, with `person` or `zombie` in place of `solid`: somebody who stands in a map, or the look its zombies get. The `.glb` needs a skeleton of a person ( Mixamo, Rigify, Unreal and others: it is put on the bones of the game by itself ). For animations ( `"kind": "animation"` ) use `person`; the `.glb` may hold a skeleton with its animations and nothing else.

For sounds, add your `.wav` files ( uncompressed, one or two channels, 8000 to 48000 Hz ) and a `sounds.txt`, one line for each sound, with tabs between: name, file, `once` or `loop`, how loud ( `0` to `1` ), full loudness up to this distance, silent from this distance on. `0` and `0` as distances: heard everywhere the same. Start the name with something of your own, `yourname_wind`: a map can have each name once.

## Rules

- Only what you made yourself or may share. Nothing taken out of a game: no models, pictures, sounds or scripts of Call of Duty or any other game.
- No programs. Only `.map`, `.gsc`, `.csc`, `.txt`, `.png`, `.jpg`, `.dds`, `.wav` and `.glb` files are taken.
- A prefab only points to things of the game or in its own folder.

## For whoever looks after this page

After accepting something, run `make_index.py`. It checks everything and writes `index.json`, the list the editor reads. Commit that file too.
