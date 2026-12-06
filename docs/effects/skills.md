# Active skills

An enchantment with effects using `trigger: active_skill` is a **skill**: it doesn't fire by itself, the
player activates it.

```yaml
# enchants/domain.yml
active-skill:
  cooldown: "65 - 5 * level"         # seconds (can only depend on level)
  requirements:                      # optional; checked in order
    - condition: { health_above: 50% }
      message: "<red>You need more than half your health."
effects:
  - effect: zone
    trigger: active_skill
    name: domain
    radius: 16
    duration: 8
```

- **How to activate them**: with the **skill book** (`/ce give skillbook <players> [amount]`): right-click and
  a menu opens with your skills, their level and cooldown. Click one to activate it. There is no key combination
  (since 1.2.0): Shift + F belongs to ComplexSkills.
- **With ComplexSkills installed**: the book is the **same item** in both plugins (`/skills give-book`
  gives it too) and right-click opens ComplexSkills' book menu instead, with its ability **and** these
  enchantments together. Old books from either plugin still work.
- **Which skills you have**: those of the items in your hands, armour and **hotbar** (with the book in your
  hand, the sword still counts). Outside their slot, effects that touch "the enchanted item" (`repair`,
  `damage_item`, `remove_enchant`) act on what you hold.
- **Before activating**, in this order: silence, the skill's cooldown, requirements and `cost`. If something
  fails, the player gets the message and nothing else happens (no cooldown is spent, nothing is paid).
- **Cost**: `active-skill` can also take `cost:` (see [costs](costs.md)); it may only depend on `level`.
- **Silence**: anyone with the `skills.silence-mark` mark (`silenced` by default, set with a `mark` effect)
  can't use skills.
- A skill's effects can also have their own conditions, chance and cooldown, like any other effect.

```yaml
# config.yml
skills:
  silence-mark: silenced
  book:
    material: book
    name: "<gold><bold>Skill Book"
    lore: ["<gray>Right-click to see your skills."]
  menu-title: "<dark_gray>⚔ Active Skills"
```
