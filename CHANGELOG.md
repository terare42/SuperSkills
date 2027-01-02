# Release notes

## 2.0.1 (2027-01-02)

- The licence is now MIT. Using the plugin no longer needs permission, and the permission form is gone.

## 2.0.0 (2026-12-30)

**Router, rewritten**

- Names all 37 other skills in one map. Each row says when the skill opens, which skill to take instead, and which one to open with it under which condition.
- Lists the skills for eleven whole projects, such as a Redis clone, a replicated key-value store, a Minecraft-like game or a container runtime.
- One skill leads: the one whose absence would make the result wrong. Others join only if their condition is true, three at most.

**Checks**

- `tools/check.py` fails if a skill is missing from the map, listed twice, has an empty column or names a companion that does not exist.

**Look**

- New logo, icon and share image, drawn by `tools/logo.py`.
- Project page: routing examples, release notes and a share button.
- A form for asking permission to use the plugin.

**Measured**

40 requests, 14 of them in Turkish, routed once per version and model against a key written by an agent that had not seen the Router:

| Right skills opened | 1.0 | 2.0 |
|---|---|---|
| Main model | 39 of 40 | 40 of 40 |
| Smaller model | 39 of 40 | 39 of 40 |

No run opened a skill it did not need, and all 10 requests that needed no skill were left alone. One request of difference is within noise: 1.0 already routed well. What 2.0 adds is that the pairings are written down and checked.

**Update**

```
claude plugin marketplace update SuperSkills
claude plugin update SuperSkill@SuperSkills
```

Then start a new session.

## 1.0.0 (2026-12-30)

- 38 skills from the 383 tutorials of build-your-own-x, with Router and Craft.
- Project page and promo videos in English and Turkish.

## Türkçe

**2.0.0**

- Router baştan yazıldı. Diğer 37 skill'in hepsi tek haritada: ne zaman açılır, yerine hangisi seçilir, yanında hangisi hangi koşulda açılır.
- On bir hazır proje için açılacak skill'ler yazıyor.
- Denetim, haritada eksik ya da yanlış bir satır varsa geçmiyor.
- Yeni logo, simge ve paylaşım görseli. İzin istemek için form.
- 40 istekle denendi: ana modelde doğru açılan 39'dan 40'a çıktı, küçük modelde 39'da kaldı. Fark küçük; eski Router da iyi yönlendiriyordu.
