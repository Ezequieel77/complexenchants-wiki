"""Arma el prompt para crear encantamientos con IA a partir de la documentación y la configuración de fábrica.

Uso: py tools/ai_prompt.py <carpeta ComplexEnchants> <carpeta docs de la wiki>
  p. ej. py tools/ai_prompt.py ../ComplexEnchants docs

Escribe:
  docs/assets/complexenchants-ai-prompt.txt   el prompt (para descargar o copiar)
  docs/ai-prompt.md / ai-prompt.es.md        la página de la wiki que lo explica y lo muestra

El catálogo (triggers, condiciones, targets, efectos, fórmulas…) sale de EFFECTS.md, que un test del plugin mantiene
completo; las opciones base, de README.md y de la plantilla enchants/_example.yml; las rarezas y grupos, de los
archivos de fábrica. Las instrucciones y las reglas están en tools/ai_prompt/header.md, y los ejemplos (validados con
los cargadores del plugin) en tools/ai_prompt/examples/.
"""
import os
import re
import sys

import yaml

PLUGIN, DOCS = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULTS = os.path.join(PLUGIN, 'core', 'src', 'main', 'resources', 'defaults')

# Secciones de EFFECTS.md que entran en el prompt (en este orden).
EFFECT_SECTIONS = ['Anatomy of an effect', 'Effect groups', 'Active skills', 'Where an enchantment is active',
                   'Formulas and levels', 'Triggers', 'Targets', 'Costs', 'Conditions', 'Effects reference',
                   'How damage is calculated', 'Tools: area, vein and drops', 'Passive effects',
                   'Values in the description', 'Limitations']


def read(path):
    return open(path, encoding='utf-8').read().replace('\r\n', '\n')


def sections(text):
    """'## Título' → contenido (sin el título)."""
    found = {}
    parts = re.split(r'(?m)^## ', text)
    for part in parts[1:]:
        title, _, body = part.partition('\n')
        found[title.strip()] = body.strip('\n')
    return found


def unlink(text):
    """[texto](enlace) → texto: los enlaces no sirven dentro de un prompt."""
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)


def demote(text):
    """Los ### de una sección pasan a #### (el prompt usa ## y ### para su propia estructura)."""
    return re.sub(r'(?m)^### ', '#### ', text)


def plain(text):
    return re.sub(r'<[^>]*>', '', str(text)).strip()


def defaults_section():
    rarities = yaml.safe_load(read(os.path.join(DEFAULTS, 'rarities.yml')))
    groups = yaml.safe_load(read(os.path.join(DEFAULTS, 'item-groups.yml')))
    out = ['## What the default configuration has', '',
           'Use these ids. A server may have changed them; if the user mentions other rarities or groups, use theirs.',
           '', '### Rarities (`rarity:`)', '', '| id | Name | Mode | Book success |', '|---|---|---|---|']
    for rid, r in sorted(rarities.items(), key=lambda kv: kv[1].get('order', 0)):
        mode = r.get('mode', 'INHERIT')
        success = (r.get('book-chances') or {}).get('success', '')
        out.append(f'| `{rid}` | {plain(r.get("name", rid))} | {mode} | {success} |')
    out += ['', 'VANILLA mode: the enchanting table, anvil, villagers, loot and fishing. BOOKS mode: books with a '
            'success chance, dragged onto items (from the shop, commands or rewards).', '',
            '### Item groups (`applicable:`)', '', '| id | Name | Items |', '|---|---|---|']
    for gid, g in groups.items():
        items = ', '.join(str(i) for i in g.get('items', []))
        out.append(f'| `{gid}` | {plain(g.get("name", gid))} | {items} |')
    return '\n'.join(out)


def base_options():
    readme = sections(read(os.path.join(PLUGIN, 'README.md')))
    creating = readme['Creating an enchantment']
    creating = creating.split('### In-game editor')[0].strip()
    example = read(os.path.join(DEFAULTS, 'enchants', '_example.yml')).strip()
    return '\n'.join(['## The enchantment file', '', unlink(demote(creating)), '',
                      '### Every base option (the template `enchants/_example.yml`)', '', '```yaml', example, '```'])


def effects_part():
    effects = sections(read(os.path.join(PLUGIN, 'EFFECTS.md')))
    out = ['## Effects: the full reference', '',
           'An enchantment does things through its `effects:` list. This is the complete catalog.']
    for title in EFFECT_SECTIONS:
        if title not in effects:
            raise SystemExit('falta la sección "' + title + '" en EFFECTS.md')
        out += ['', '### ' + title, '', unlink(demote(effects[title]))]
    return '\n'.join(out)


def examples_part():
    folder = os.path.join(HERE, 'ai_prompt', 'examples')
    order = ['swift_steps', 'venom_blade', 'quarry', 'bloodlust', 'shockwave', 'guardian_angel']
    out = ['## Working examples', '',
           'These files load without errors or warnings. Use them as models for structure and style.']
    for name in order:
        text = read(os.path.join(folder, name + '.yml')).strip()
        out += ['', f'### `{name}.yml`', '', '```yaml', text, '```']
    return '\n'.join(out)


def prompt():
    parts = [read(os.path.join(HERE, 'ai_prompt', 'header.md')).strip(), base_options(), defaults_section(),
             effects_part(), examples_part(),
             '---\n\nYou now know everything needed. Wait for the user\'s request and follow "How to work with the user".']
    return '\n\n'.join(parts) + '\n'


PAGE = {
    'en': '''# Create enchantments with AI

Paste this prompt into an AI assistant (ChatGPT, Claude, Gemini…) and then describe the enchantment you want, in
any language. The prompt teaches the AI the whole file format, every trigger, condition and effect of
ComplexEnchants, the rules that avoid the usual mistakes and several working examples, so it can write files ready to
drop into `plugins/ComplexEnchants/enchants/`.

1. **Download** [complexenchants-ai-prompt.txt](assets/complexenchants-ai-prompt.txt) or copy it from the box below
   (the copy button is in its top-right corner).
2. Paste it into a new chat (or attach the file) and send it.
3. Ask for what you want: *"A sword enchantment that sets enemies on fire with a 10% chance per level, max level 3,
   epic."*
4. Put the file it gives you in `enchants/` and restart (or `/ce reload` if the enchantment already existed). If
   the console shows an error, paste it back into the chat.

!!! tip
    The prompt is about {size} KB. Recent AI models read it whole; with very small free models, attach it as a
    file instead of pasting it.

It is generated from this documentation, so it always matches the current version of the plugin.

````markdown
{prompt}
````
''',
    'es': '''# Crear encantamientos con IA

Pega este prompt en un asistente de IA (ChatGPT, Claude, Gemini…) y después describe el encantamiento que quieres,
en cualquier idioma. El prompt le enseña a la IA todo el formato de los archivos, cada trigger, condición y efecto de
ComplexEnchants, las reglas que evitan los errores habituales y varios ejemplos que funcionan, para que escriba
archivos listos para poner en `plugins/ComplexEnchants/enchants/`.

1. **Descarga** [complexenchants-ai-prompt.txt](assets/complexenchants-ai-prompt.txt) o cópialo del recuadro de abajo
   (el botón de copiar está en su esquina superior derecha).
2. Pégalo en un chat nuevo (o adjunta el archivo) y envíalo.
3. Pide lo que quieras: *"Un encantamiento de espada que prenda fuego al enemigo con un 10 % por nivel, nivel máximo
   3, épico."* La IA te responde en tu idioma.
4. Pon el archivo que te dé en `enchants/` y reinicia (o `/ce reload` si el encantamiento ya existía). Si la consola
   muestra un error, pégalo en el chat.

!!! tip
    El prompt ocupa unos {size} KB. Las IAs actuales lo leen entero; con modelos gratuitos muy pequeños, adjúntalo
    como archivo en vez de pegarlo.

Se genera a partir de esta documentación, así que siempre coincide con la versión actual del plugin.

````markdown
{prompt}
````
''',
}


def main():
    text = prompt()
    os.makedirs(os.path.join(DOCS, 'assets'), exist_ok=True)
    with open(os.path.join(DOCS, 'assets', 'complexenchants-ai-prompt.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    size = round(len(text.encode('utf-8')) / 1024)
    for lang, suffix in (('en', ''), ('es', '.es')):
        page = PAGE[lang].replace('{size}', str(size)).replace('{prompt}', text.rstrip('\n'))
        with open(os.path.join(DOCS, 'ai-prompt' + suffix + '.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(page)
    print(f'ok: {size} KB, {len(text.split())} palabras')


main()
