# API for developers

## Enchantments API

The `api` module has no dependency on the rest of the plugin.

```java
ComplexEnchantsApi api = Bukkit.getServicesManager().load(ComplexEnchantsApi.class);

api.enchant("life_bolt").ifPresent(enchant -> {
    ApplyResult result = api.apply(player, item, enchant.key(), 2, ApplyCause.API);
    if (!result.isSuccess()) {
        player.sendMessage("Could not apply: " + result.status());
    }
});
Map<CustomEnchant, Integer> onItem = api.enchantsOn(item);
api.openShop(player);
api.openMenu(player, "enchant_list", "epic");
```

Cancellable events, so protection, claim and clan plugins can intervene:

| Event | When |
|---|---|
| `EnchantApplyEvent` | Before any custom enchantment is applied (book, anvil, table, command, API) |
| `EnchantRemoveEvent` | Before one is removed (extractor, command, API) |
| `BookPurchaseEvent` | Before a `[buy]` purchase (the shop) is charged. The price can be changed (discounts) |
| `BookTransmuteEvent` | Before a transmuter is used on a book. The chance can be changed |
| `OrbOpenEvent` | When an orb is opened, with the book already rolled and before it is used up. It can be cancelled or the book changed |
| `EnchantEffectEvent` | Before an effect runs (for example, to stop effects between clan allies) |
| `BookSuccessEvent` | Before a book's success chance is rolled on an item. The chance can be changed for that roll |
| `SkillCooldownEvent` | When an active skill is activated, before its cooldown starts. The seconds can be changed |
| `ComplexEnchantsReloadEvent` | After every successful `/ce reload` (not cancellable) |

Custom effects (also passive ones), conditions, triggers and costs: see the API section of [Effects](#effects-api).

Every listener uses `ignoreCancelled = true`, so if your plugin cancels a click or event, ComplexEnchants
does nothing. Methods that change items must be called on the thread that owns them (the main thread on
Paper, the region thread on Folia).

## Effects API

```java
ComplexEnchantsEffects effects = Bukkit.getServicesManager().load(ComplexEnchantsEffects.class);

effects.registerEffect(new CustomEffect() {
    public String id() { return "myplugin:fireball"; }
    public List<EffectArgument> arguments() { return List.of(EffectArgument.number("speed", 1.0)); }
    public void execute(EffectContext context) {
        context.player().launchProjectile(Fireball.class)
                .setVelocity(context.player().getLocation().getDirection().multiply(context.number("speed")));
    }
});
effects.registerCondition(myCondition);                 // "myplugin:in_clan_territory: true"
effects.registerTrigger("myplugin:dash", true);         // then: effects.fireTrigger(player, "myplugin:dash", event, target)
```

- Your ids need a namespace (`myplugin:…`), so they never clash with the built-in ones.
- Register them in `onEnable`. The first effects load waits for the server's first tick, when every plugin
  has registered its own; registering later reloads the effects automatically.
- Your effects get the same validation, `chance`, `cooldown`, `conditions` and `levels` as built-in ones.
- **`EnchantEffectEvent`** (cancellable) is fired right before any effect runs, with the player, the
  enchantment, the effect, the trigger, the level and the targets. Cancel it (for example, between clan
  allies) and the effect doesn't run nor start its cooldown. It's only created if some plugin listens to it.
- **`ComplexEnchantsReloadEvent`** is fired after every successful `/ce reload`.
- **Passive effects** (since 1.2.0): `effects.registerPassiveEffect(CustomPassiveEffect)`. ComplexEnchants calls
  `apply(context)` when the item becomes active (or changes level) and `remove(context)` when it stops being
  active, the player logs out or the effects reload. `context.key()` is different for each item and slot, so
  two items with the same effect can add up.
- **Costs** (since 1.2.0): `effects.registerCost(CustomCost)` with `canPay(player, amount)`, `pay(player, amount)`
  and, optionally, `notEnough(player, amount)` for the message an active skill shows when it can't be paid.
- **Checking condition values** (since 1.2.0): a `CustomCondition` can override `check(value)` to reject a badly
  written value when loading (text, list or true/false). It returns why, in a few words; the condition is then an
  error and that effect is skipped, like a built-in condition.
- **Marks and silence** (since 1.2.0): `effects.markLeft(entity, name)` (time left on a mark) and
  `effects.silenceMark()` (the name of the mark that silences active skills, `skills.silence-mark`). Put that mark
  to silence a player; check it to respect it in your own skills.
- **`SkillCooldownEvent`** (since 1.2.0) is fired when an active skill is activated, before its cooldown starts.
  `setSeconds` makes it shorter or longer.
- **`BookSuccessEvent`** (since 1.2.0) is fired when a book is applied to an item, right before rolling its
  success chance. `setSuccessChance` (0–100) changes it for that roll only; the book itself doesn't change.
- **Active skills from another plugin** (since 1.2.0): `effects.activeSkills(player)` lists the skills the player
  can use now (enchantment id, name, level, item type and cooldown left) and `effects.activateSkill(player, id)`
  activates one with the same checks and messages as the book menu. Register a `SkillBookMenu` in the
  `ServicesManager` and ComplexEnchants stops opening its own menu when the skill book is used: your plugin opens
  its menu instead. ComplexSkills does exactly this. The book carries the `complex:skill_book` mark (a boolean in
  its `PersistentDataContainer`).
