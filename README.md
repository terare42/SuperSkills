# SuperSkills

38 skills for Claude Code, distilled from the 383 tutorials listed in [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x). Each skill holds what a competent programmer still gets wrong in that domain: the core model, a build order where every step has a proof, a table of traps by symptom, invariants, and a finishing checklist.

**[Project page](https://terare42.github.io/SuperSkills/)** · **[Türkçe sayfa](https://terare42.github.io/SuperSkills/tr/)** · [Türkçe özet](#türkçe)

| English promo (54 s) | Türkçe tanıtım (51 sn) |
|---|---|
| [![Watch the English promo](docs/media/poster-en.jpg)](https://terare42.github.io/SuperSkills/#video) | [![Türkçe tanıtımı izle](docs/media/poster-tr.jpg)](https://terare42.github.io/SuperSkills/tr/#video) |

## Install

All rights are reserved. Installing or using the plugin needs written permission first: ask by [opening an issue](https://github.com/terare42/SuperSkills/issues). With permission:

```
claude plugin marketplace add terare42/SuperSkills
claude plugin install SuperSkill@SuperSkills
```

Start a new session, or run `/reload-plugins`. The skills appear as `SuperSkill:<Name>`.

## Use

Describe the task as usual. `SuperSkill:Router` finds the hard part of the request, loads one to three skills and leaves the rest out. To force one, name it: `/SuperSkill:Database`.

| Group | Skills |
|---|---|
| Entry | Router, Craft (the method for tasks that no domain covers) |
| Data and state | Database, Search-Engine, Distributed-Systems, Git, Blockchain, BitTorrent-Client, Core-Algorithms |
| Services and network | Web-Server, Backend-Services, Network-Stack, Protocols-Parsers, Bot |
| Web client | Frontend-Framework, Web-Browser, Template-Engine |
| Languages and tools | Programming-Language, Regex-Engine, Command-Line-Tool, Shell, Text-Editor, Dev-Tools |
| Systems | Operating-System, Docker, Memory-Allocator, Emulator-VM, Processor, Systems-Tools |
| Graphics and simulation | 3D-Renderer, Game, Physics-Engine, Voxel-Engine, Augmented-Reality |
| Machine learning | AI-Model, Neural-Network, Visual-Recognition, Applied-ML |

Thirty sections of the source map to one skill each. Its "Uncategorized" section is split by mechanism into Systems-Tools, Dev-Tools, Protocols-Parsers, Backend-Services, Applied-ML and Core-Algorithms, with a few links filed under the domain they belong to.

## Limits

All 383 links are filed, but the tutorials behind them were sampled, not all read, and their code was not run. Memory-Allocator, Bot, and the package manager, decision tree and GAN parts lean mostly on general knowledge.

## Maintain

- [docs/AUTHORING.md](docs/AUTHORING.md): the rules every skill follows
- `python tools/check.py`: checks those rules and that the Router lists every skill
- `python tools/links.py tools/data/links.json tools/data/status.json`: regenerates the tutorial lists
- `python tools/page.py`: regenerates the project page in `docs/`
- `claude plugin validate .`: checks the manifests

## Licence

Proprietary, all rights reserved. You may read this repository on GitHub. Using, copying, changing, distributing it or training AI on it needs written permission; see [LICENSE](LICENSE). The source list, build-your-own-x, is CC0, and the linked tutorials belong to their authors.

Voice in the videos: ElevenLabs ([elevenlabs.io](https://elevenlabs.io)).

## Türkçe

SuperSkills, Claude Code için 38 skill'dir. [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) listesindeki 383 eğitimden damıtıldı. Her skill kendi alanında temel modeli, her adımı kanıtlı bir yapım sırasını, belirtiye göre tuzak tablosunu, değişmezleri ve bitiş listesini verir. `SuperSkill:Router` isteğin zor kısmını bulur ve yalnızca gereken bir ila üç skill'i yükler.

Tanıtım videosu ve bütün skill'ler: [Türkçe sayfa](https://terare42.github.io/SuperSkills/tr/).

Eğitimlerin hepsi baştan sona okunmadı, örneklendi; içlerindeki kodlar çalıştırılmadı.

**Lisans:** Tüm hakları saklıdır. Depoyu GitHub'da okuyabilirsin; kurmak, kullanmak, kopyalamak, değiştirmek, dağıtmak ya da yapay zekâ eğitiminde kullanmak için önce yazılı izin gerekir. İzin için [issue aç](https://github.com/terare42/SuperSkills/issues).
