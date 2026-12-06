# Costs

`cost:` (since 1.2.0) makes an effect, a group or an active skill cost something that **another plugin** registers
through the API. ComplexEnchants has no costs of its own: today the only one is `complexskills:mana`, from
ComplexSkills. Example (with ComplexSkills installed):

```text
- effect: damage_bonus
  trigger: melee_attack
  percent: 30
  cost:
    complexskills:mana: "5 + level"
```

- It's checked last, right before the effect (after cooldown, conditions, chance and targets). If you can't pay,
  the effect doesn't happen and its cooldown isn't spent. If you can, it's paid and the effect runs.
- In a group, the whole group pays once; its steps can't have their own `cost`.
- An unknown cost id is an error (the effect is skipped). If the plugin that provides it isn't installed, remove
  the `cost:`.
