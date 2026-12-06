# Targets

| `target` | Who |
|---|---|
| `self` | you (default for most effects) |
| `victim` | the entity you hit or killed |
| `attacker` | whoever hit or killed you |
| `nearby` | entities around you (not you), nearest first |
| `block` | the block of the trigger (sounds, particles, lightning) |

`nearby` takes options:

```yaml
target:
  type: nearby
  radius: 6          # blocks, 0.5–32 (default 5)
  max: 5             # entities, 1–64 (default 10)
  entities: [monster]   # optional filter (see victim_type below)
  hurtable: true     # optional: only who you could hit right now
```

`hurtable` (since 1.2.0) asks the server, for each entity, whether you could hit it right now (a fake hit that
nobody sees): `true` keeps only those you could hurt, so your party, allies of a clan plugin and anyone in a
no-PvP region are left out; `false` keeps only the others (for example, to heal allies). Players in creative or
spectator never count as hurtable. Without the option, everyone. It's applied before `max`.

If the target doesn't exist in that event (a death with no attacker), the effect doesn't run.
