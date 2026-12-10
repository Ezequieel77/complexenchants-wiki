# API para desarrolladores

## API de encantamientos

El módulo `api` no depende del resto del plugin.

```java
ComplexEnchantsApi api = Bukkit.getServicesManager().load(ComplexEnchantsApi.class);

api.enchant("rayo_vital").ifPresent(enchant -> {
    ApplyResult result = api.apply(player, item, enchant.key(), 2, ApplyCause.API);
    if (!result.isSuccess()) {
        player.sendMessage("No se pudo aplicar: " + result.status());
    }
});
Map<CustomEnchant, Integer> enObjeto = api.enchantsOn(item);
api.openShop(player);
api.openMenu(player, "enchant_list", "epic");
```

Eventos cancelables, para que los plugins de protecciones, parcelas o clanes puedan intervenir:

| Evento | Cuándo |
|---|---|
| `EnchantApplyEvent` | Antes de aplicar cualquier encantamiento personalizado (libro, yunque, mesa, comando, API) |
| `EnchantRemoveEvent` | Antes de quitar uno (extractor, comando, API) |
| `BookPurchaseEvent` | Antes de cobrar una compra con `[buy]` (la tienda). Se puede cambiar el precio (descuentos) |
| `BookTransmuteEvent` | Antes de usar un transmutador sobre un libro. Se puede cambiar la probabilidad |
| `OrbOpenEvent` | Al abrir un orbe, con el libro ya sorteado y antes de gastarlo. Se puede cancelar o cambiar el libro |
| `EnchantEffectEvent` | Antes de ejecutar un efecto (por ejemplo, para impedir efectos entre aliados de un clan) |
| `BookSuccessEvent` | Antes de tirar la probabilidad de éxito de un libro sobre un objeto. Se puede cambiar para esa tirada |
| `SkillCooldownEvent` | Al activar una habilidad activa, antes de empezar su enfriamiento. Se pueden cambiar los segundos |
| `ComplexEnchantsReloadEvent` | Tras cada `/ce reload` correcto (no cancelable) |

Efectos (también pasivos), condiciones, triggers y costos propios: ver la sección de API de [Efectos](#api-de-efectos).

Todos los listeners usan `ignoreCancelled = true`: si tu plugin cancela un clic o un evento,
ComplexEnchants no hace nada. Los métodos que modifican objetos deben llamarse desde el hilo dueño del
objeto (el principal en Paper; el de su región en Folia).

## API de efectos

```java
ComplexEnchantsEffects effects = Bukkit.getServicesManager().load(ComplexEnchantsEffects.class);

effects.registerEffect(new CustomEffect() {
    public String id() { return "miplugin:bola_fuego"; }
    public List<EffectArgument> arguments() { return List.of(EffectArgument.number("speed", 1.0)); }
    public void execute(EffectContext context) {
        context.player().launchProjectile(Fireball.class)
                .setVelocity(context.player().getLocation().getDirection().multiply(context.number("speed")));
    }
});
effects.registerCondition(miCondicion);                 // "miplugin:en_territorio_clan: true"
effects.registerTrigger("miplugin:impulso", true);       // y luego: effects.fireTrigger(player, "miplugin:impulso", event, target)
```

- Tus ids llevan espacio de nombres (`miplugin:…`), así nunca chocan con los del catálogo.
- Regístralos en `onEnable`. La primera carga de efectos espera al primer tick del servidor, cuando todos
  los plugins ya registraron lo suyo; si registras más tarde, los efectos se recargan solos.
- Tus efectos tienen la misma validación, `chance`, `cooldown`, `conditions` y `levels` que los del catálogo.
- **`EnchantEffectEvent`** (cancelable) se lanza justo antes de ejecutar cualquier efecto, con el jugador,
  el encantamiento, el efecto, el trigger, el nivel y los targets. Si lo cancelas (por ejemplo, entre
  aliados de un clan), el efecto no se ejecuta ni empieza su enfriamiento. Solo se crea si algún plugin lo escucha.
- **`ComplexEnchantsReloadEvent`** se lanza tras cada `/ce reload` correcto.
- **Efectos pasivos** (desde la 1.2.0): `effects.registerPassiveEffect(CustomPassiveEffect)`. ComplexEnchants
  llama a `apply(context)` cuando el objeto pasa a estar activo (o cambia de nivel) y a `remove(context)` cuando
  deja de estarlo, el jugador sale o se recargan los efectos. `context.key()` es distinta para cada objeto y
  casilla, así dos objetos con el mismo efecto se pueden sumar.
- **Costos** (desde la 1.2.0): `effects.registerCost(CustomCost)` con `canPay(player, cantidad)`,
  `pay(player, cantidad)` y, si quieres, `notEnough(player, cantidad)` para el aviso que muestra una habilidad
  activa cuando no alcanza.
- **Revisar el valor de una condición** (desde la 1.2.0): un `CustomCondition` puede sobrescribir `check(valor)`
  para rechazar un valor mal escrito al cargar (texto, lista o true/false). Devuelve el motivo, en pocas palabras;
  entonces la condición da un error y ese efecto se salta, igual que con una condición del catálogo.
- **Marcas y silencio** (desde la 1.2.0): `effects.markLeft(entidad, nombre)` (cuánto le queda a una marca) y
  `effects.silenceMark()` (el nombre de la marca que silencia las habilidades activas, `skills.silence-mark`). Pon
  esa marca para silenciar a un jugador; compruébala para respetarla en tus propias habilidades.
- **`SkillCooldownEvent`** (desde la 1.2.0) se lanza al activar una habilidad activa, antes de empezar su
  enfriamiento. `setSeconds` lo acorta o lo alarga.
- **`BookSuccessEvent`** (desde la 1.2.0) se lanza al aplicar un libro sobre un objeto, justo antes de tirar su
  probabilidad de éxito. `setSuccessChance` (0–100) la cambia solo para esa tirada; el libro no cambia.
- **Habilidades activas desde otro plugin** (desde la 1.2.0): `effects.activeSkills(player)` lista las que el
  jugador puede usar ahora (id del encantamiento, nombre, nivel, tipo de objeto y enfriamiento que le falta) y
  `effects.activateSkill(player, id)` activa una con las mismas comprobaciones y mensajes que el menú del libro.
  Registra un `SkillBookMenu` en el `ServicesManager` y ComplexEnchants deja de abrir su menú al usar el libro de
  habilidades: lo abre tu plugin. Es lo que hace ComplexSkills. El libro lleva la marca `complex:skill_book` (un
  booleano en su `PersistentDataContainer`).
