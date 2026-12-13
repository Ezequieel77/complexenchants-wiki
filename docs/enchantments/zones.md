# Enchanting zones

`enchanting-zones` in `config.yml` ⟳: places (worlds and, with **WorldGuard**, regions) where the enchanting table
and the enchantments change. If a player is in several, the first one in the list wins.

```yaml
enchanting-zones:
  enchanting-warp:
    worlds: [Warps]
    regions: [enchanting]
    exclusive-rarities: [legendary]   # only appear in the table here
    rarity-bonus: {epic: 1.10}        # +10 % weight in the table
  spawn:
    worlds: [Spawn]
    disabled-enchants: [all]          # no enchantment effects
```

- **Exclusive** (`exclusive-rarities`, `exclusive-enchants`): outside the zones that list them, the table gives
  another enchantment instead. The rarity or enchantment must be able to appear in the table (`sources`).
- **Bonus** (`rarity-bonus`): inside the zone, the table's custom enchantments are re-rolled with each rarity's
  weight multiplied; vanilla ones stay as Minecraft chose them.
- The table preview matches the result (same seed as Minecraft): reopening the table changes nothing.
- **Disabled** (`disabled-enchants`, `[all]` = every one): their effects and passives don't work inside the zone;
  they come back on their own when leaving.
- Villagers, loot, fishing and the shop don't change.
- Placeholders: `%complexenchants_zone%` and `%complexenchants_zone_<id>%`.
