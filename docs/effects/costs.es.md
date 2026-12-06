# Costos

`cost:` (desde la 1.2.0) hace que un efecto, un grupo o una habilidad activa cueste algo que **otro plugin**
registra por la API. ComplexEnchants no trae costos propios: hoy el único es `complexskills:mana`, de ComplexSkills.
Ejemplo (con ComplexSkills instalado):

```text
- effect: damage_bonus
  trigger: melee_attack
  percent: 30
  cost:
    complexskills:mana: "5 + level"
```

- Se comprueba al final, justo antes del efecto (después de enfriamiento, condiciones, probabilidad y targets).
  Si no alcanza, el efecto no ocurre y no gasta su enfriamiento. Si alcanza, se paga y el efecto ocurre.
- En un grupo, paga el grupo entero una vez; sus pasos no pueden tener su propio `cost`.
- Un id de costo desconocido es un error (el efecto se salta). Si el plugin que lo da no está instalado, quita el
  `cost:`.
