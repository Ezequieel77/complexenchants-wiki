# Habilidades activas

Un encantamiento con efectos `trigger: active_skill` es una **habilidad**: no se activa sola, la activa el
jugador.

```yaml
# enchants/dominio.yml
active-skill:
  cooldown: "65 - 5 * level"         # segundos (solo puede depender de level)
  requirements:                      # opcional; se comprueban en orden
    - condition: { health_above: 50% }
      message: "<red>Necesitas más de la mitad de la vida."
effects:
  - effect: zone
    trigger: active_skill
    name: dominio
    radius: 16
    duration: 8
```

- **Cómo se activan**: con el **libro de habilidades** (`/ce give skillbook <jugadores> [cantidad]`): click
  derecho y se abre un menú con tus habilidades, su nivel y su enfriamiento. Click en una para activarla. No hay
  combinación de teclas (desde la 1.2.0): Shift + F es de ComplexSkills.
- **Con ComplexSkills instalado**: el libro es el **mismo objeto** en los dos plugins (`/skills
  give-book` también lo da) y el click derecho abre el menú del libro de ComplexSkills, con su habilidad **y** estos
  encantamientos juntos. Los libros viejos de los dos plugins siguen sirviendo.
- **Qué habilidades tienes**: las de los objetos en la mano, la armadura y la **barra rápida** (con el libro en la
  mano, la espada sigue contando). Fuera de su casilla, los efectos que tocan "el objeto encantado" (`repair`,
  `damage_item`, `remove_enchant`) actúan sobre lo que tengas en la mano.
- **Antes de activarse**, en este orden: silencio, enfriamiento de la habilidad, requisitos y `cost`. Si algo
  falla, el jugador recibe el mensaje y no pasa nada más (ni gasta el enfriamiento ni paga nada).
- **Costo**: `active-skill` también acepta `cost:` (ver [costos](costs.md)); solo puede depender de `level`.
- **Silencio**: quien tenga la marca `skills.silence-mark` (por defecto `silenced`, la que pone un efecto
  `mark`) no puede usar habilidades.
- Los efectos de una habilidad pueden tener además sus propias condiciones, probabilidad y enfriamiento, como
  cualquier otro efecto.

```yaml
# config.yml
skills:
  silence-mark: silenced
  book:
    material: book
    name: "<gold><bold>Libro de habilidades"
    lore: ["<gray>Clic derecho para ver tus habilidades."]
  menu-title: "<dark_gray>⚔ Habilidades"
```
