# Targets

| `target` | Quién |
|---|---|
| `self` | tú (por defecto en la mayoría de efectos) |
| `victim` | la entidad que golpeaste o mataste |
| `attacker` | quien te golpeó o te mató |
| `nearby` | entidades a tu alrededor (sin ti), las más cercanas primero |
| `block` | el bloque del trigger (sonidos, partículas, rayos) |

`nearby` admite opciones:

```yaml
target:
  type: nearby
  radius: 6          # bloques, 0,5–32 (por defecto 5)
  max: 5             # entidades, 1–64 (por defecto 10)
  entities: [monster]   # filtro opcional (ver victim_type abajo)
  hurtable: true     # opcional: solo a quienes podrías golpear ahora
```

`hurtable` (desde la 1.2.0) le pregunta al servidor, por cada entidad, si podrías golpearla ahora (un golpe de
prueba que nadie ve): `true` deja solo a quienes podrías dañar, así quedan fuera tu party, los aliados de un
plugin de clanes y cualquiera en una región sin PvP; `false` deja solo a los demás (por ejemplo, para curar
aliados). Los jugadores en creativo o espectador nunca cuentan como dañables. Sin la opción, a todos. Se aplica
antes de `max`.

Si el target no existe en ese evento (una muerte sin atacante), el efecto no se ejecuta.
