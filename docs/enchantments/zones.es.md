# Zonas de encantamiento

`enchanting-zones` en `config.yml` ⟳: lugares (mundos y, con **WorldGuard**, regiones) donde cambian la mesa de
encantamientos y los encantamientos. Si un jugador está en varias, gana la primera de la lista.

```yaml
enchanting-zones:
  warp-encantamientos:
    worlds: [Warps]
    regions: [encantamientos]
    exclusive-rarities: [legendary]   # en la mesa solo salen aquí
    rarity-bonus: {epic: 1.10}        # +10 % de peso en la mesa
  spawn:
    worlds: [Spawn]
    disabled-enchants: [all]          # sin efectos de encantamientos
```

- **Exclusivos** (`exclusive-rarities`, `exclusive-enchants`): fuera de las zonas que los listan, la mesa da otro
  encantamiento en su lugar. La rareza o el encantamiento tiene que poder salir en la mesa (`sources`).
- **Bonus** (`rarity-bonus`): dentro de la zona, los personalizados de la mesa se vuelven a elegir con el peso de
  cada rareza multiplicado; los vanilla quedan como los eligió Minecraft.
- La vista previa de la mesa coincide con el resultado (misma semilla que Minecraft): abrir y cerrar no cambia nada.
- **Desactivados** (`disabled-enchants`, `[all]` = todos): sus efectos y pasivos no funcionan dentro de la zona;
  al salir vuelven solos.
- Aldeanos, botín, pesca y tienda no cambian.
- Placeholders: `%complexenchants_zone%` y `%complexenchants_zone_<id>%`.
