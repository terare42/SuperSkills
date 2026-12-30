<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/logo-dark.svg">
  <img src="docs/media/logo-light.svg" alt="SuperSkills" height="96">
</picture>

**38 skills that teach Claude Code how real software works inside, and one Router that opens the right ones.**

[![Release](https://img.shields.io/github/v/release/terare42/SuperSkills?label=release&style=flat-square&color=1c3fc4)](https://github.com/terare42/SuperSkills/releases)
![Skills: 38](https://img.shields.io/badge/skills-38-1c3fc4?style=flat-square)
[![Licence: all rights reserved](https://img.shields.io/badge/licence-all_rights_reserved-0a0d17?style=flat-square)](LICENSE)

**[Project page](https://terare42.github.io/SuperSkills/)** · **[Türkçe sayfa](https://terare42.github.io/SuperSkills/tr/)** · [Install](#install) · [All skills](#use) · [What's new](CHANGELOG.md) · [Türkçe özet](#türkçe)

</div>

Distilled from the 383 tutorials listed in [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x). Each skill holds what a competent programmer still gets wrong in that domain: the core model, a build order where every step has a proof, a table of traps by symptom, invariants, and a finishing checklist.

| English promo (54 s) | Türkçe tanıtım (51 sn) |
|---|---|
| [![Watch the English promo](docs/media/poster-en.jpg)](https://terare42.github.io/SuperSkills/#video) | [![Türkçe tanıtımı izle](docs/media/poster-tr.jpg)](https://terare42.github.io/SuperSkills/tr/#video) |

## What's new in 2.0

- **The Router names every skill**: what each is for, which one to take instead, and which one to open with it and when.
- **Eleven whole projects** have their skills listed, from a Redis clone to a container runtime.
- **The checker enforces that map**, so no skill can go missing from it.

On 40 test requests the right skills were opened for 40, up from 39; a smaller model stayed at 39. [Release notes](CHANGELOG.md)

## Install

All rights are reserved. Installing or using the plugin needs written permission first: ask by [opening an issue](https://github.com/terare42/SuperSkills/issues/new?template=permission.yml). With permission:

```
claude plugin marketplace add terare42/SuperSkills
claude plugin install SuperSkill@SuperSkills
```

Start a new session, or run `/reload-plugins`. The skills appear as `SuperSkill:<Name>`.

## Use

Describe the task as usual. `SuperSkill:Router` finds the hard part of the request, opens the skill for it, and adds a second or third only when its condition holds. To force one, name it: `/SuperSkill:Database`.

| You ask for | Router opens |
|---|---|
| "The bot replies twice" | Bot |
| "A Telegram bot that answers from my documents" | Bot, AI-Model |
| "A key-value store replicated over three machines" | Distributed-Systems, Database |
| "Write a Minecraft-like game" | Voxel-Engine, 3D-Renderer, Game |

<!-- skills:en -->

**Entry**

| Skill | What it helps with |
|---|---|
| [Router](plugins/SuperSkill/skills/Router/SKILL.md) | Reads your request, finds its hard part and opens the one to three skills that fit. It knows which skills belong together, and when. |
| [Craft](plugins/SuperSkill/skills/Craft/SKILL.md) | The general method: start with a tiny working version, prove each step, find the real cause of a bug. For work no other skill covers. |

**Data and state**

| Skill | What it helps with |
|---|---|
| [Database](plugins/SuperSkill/skills/Database/SKILL.md) | Storage engines, B-trees, logs, indexes and transactions. Explains slow queries, lost writes and corrupted files. |
| [Search-Engine](plugins/SuperSkill/skills/Search-Engine/SKILL.md) | Full-text search: splitting text into words, building the index, ranking results, tolerating typos. |
| [Distributed-Systems](plugins/SuperSkill/skills/Distributed-Systems/SKILL.md) | Several machines that must agree: leader election, replication, distributed locks, lost or doubled messages. |
| [Git](plugins/SuperSkill/skills/Git/SKILL.md) | How Git stores history, compares and merges. Also helps recover lost commits and undo a bad rebase. |
| [Blockchain](plugins/SuperSkill/skills/Blockchain/SKILL.md) | Blocks, wallets, signed transactions and proof of work. Finds invalid signatures and balances that drift. |
| [BitTorrent-Client](plugins/SuperSkill/skills/BitTorrent-Client/SKILL.md) | Torrent clients and downloads in pieces: finding peers, checking each piece, resuming after a stop. |
| [Core-Algorithms](plugins/SuperSkill/skills/Core-Algorithms/SKILL.md) | Hash tables, trees, heaps, graphs, sorting and caches. For code that is too slow or wrong on edge cases. |

**Services and network**

| Skill | What it helps with |
|---|---|
| [Web-Server](plugins/SuperSkill/skills/Web-Server/SKILL.md) | HTTP and WebSocket servers and proxies: reading requests correctly, slow clients, hung or leaking connections. |
| [Backend-Services](plugins/SuperSkill/skills/Backend-Services/SKILL.md) | The parts behind an app: cache, load balancer, chat, link shortener, single sign-on. Fixes stale data and double writes. |
| [Network-Stack](plugins/SuperSkill/skills/Network-Stack/SKILL.md) | What happens below HTTP: IP, TCP, UDP, tunnels and VPNs. Explains resets, resends and stalled transfers. |
| [Protocols-Parsers](plugins/SuperSkill/skills/Protocols-Parsers/SKILL.md) | Reading and writing file formats and network messages such as JSON, CSV, DNS and MQTT, including broken input. |
| [Bot](plugins/SuperSkill/skills/Bot/SKILL.md) | Discord, Telegram, Slack and GitHub bots and webhooks: double replies, missed events, rate limits. |

**Web client**

| Skill | What it helps with |
|---|---|
| [Frontend-Framework](plugins/SuperSkill/skills/Frontend-Framework/SKILL.md) | How React-like libraries update the screen. Finds stale state, lost focus and endless re-renders. |
| [Web-Browser](plugins/SuperSkill/skills/Web-Browser/SKILL.md) | How a browser turns HTML and CSS into a page. Explains layout shifts, blocked loading and CORS errors. |
| [Template-Engine](plugins/SuperSkill/skills/Template-Engine/SKILL.md) | Templates that fill text with data, with loops, conditions and safe escaping of output. |

**Languages and tools**

| Skill | What it helps with |
|---|---|
| [Programming-Language](plugins/SuperSkill/skills/Programming-Language/SKILL.md) | Interpreters and compilers: lexer, parser, scopes, closures, type checker, garbage collector. |
| [Regex-Engine](plugins/SuperSkill/skills/Regex-Engine/SKILL.md) | How pattern matching works inside, and why some patterns hang or match the wrong text. |
| [Command-Line-Tool](plugins/SuperSkill/skills/Command-Line-Tool/SKILL.md) | Terminal tools that behave well: arguments, pipes, exit codes, progress bars, JSON output. |
| [Shell](plugins/SuperSkill/skills/Shell/SKILL.md) | Programs that start other programs: pipes that hang, zombie processes, Ctrl-C that stops the wrong thing. |
| [Text-Editor](plugins/SuperSkill/skills/Text-Editor/SKILL.md) | Terminal editors and full-screen terminal apps: cursor, scrolling, undo, syntax colours, shared editing. |
| [Dev-Tools](plugins/SuperSkill/skills/Dev-Tools/SKILL.md) | Bundlers, build systems, test runners, package managers and browser extensions. Tracks down stale and flaky builds. |

**Systems**

| Skill | What it helps with |
|---|---|
| [Operating-System](plugins/SuperSkill/skills/Operating-System/SKILL.md) | Kernel code: boot, interrupts, memory paging, scheduling, drivers. Finds triple faults and hangs. |
| [Docker](plugins/SuperSkill/skills/Docker/SKILL.md) | How containers isolate a process on Linux, and why one ignores signals, runs out of memory or loses its network. |
| [Memory-Allocator](plugins/SuperSkill/skills/Memory-Allocator/SKILL.md) | Writing malloc, arenas and pools. Finds leaks, heap corruption and double frees. |
| [Emulator-VM](plugins/SuperSkill/skills/Emulator-VM/SKILL.md) | CHIP-8, Game Boy and similar emulators and bytecode machines, and finding the instruction where a program goes wrong. |
| [Processor](plugins/SuperSkill/skills/Processor/SKILL.md) | Designing a CPU in Verilog or VHDL: pipelines, FPGA boards, and simulation that disagrees with hardware. |
| [Systems-Tools](plugins/SuperSkill/skills/Systems-Tools/SKILL.md) | Low-level Linux tools: debuggers, system calls, terminal emulators, window managers, codecs. |

**Graphics and simulation**

| Skill | What it helps with |
|---|---|
| [3D-Renderer](plugins/SuperSkill/skills/3D-Renderer/SKILL.md) | Drawing 3D scenes: ray tracing, rasterising, cameras, shaders, shadows, textures. |
| [Game](plugins/SuperSkill/skills/Game/SKILL.md) | Game loop, movement, collisions, levels, enemies and input, with or without an engine. |
| [Physics-Engine](plugins/SuperSkill/skills/Physics-Engine/SKILL.md) | Moving bodies, collisions, joints and friction. Fixes objects that jitter, sink or pass through walls. |
| [Voxel-Engine](plugins/SuperSkill/skills/Voxel-Engine/SKILL.md) | Block worlds like Minecraft: chunks, terrain generation, fast meshes, loading as you walk. |
| [Augmented-Reality](plugins/SuperSkill/skills/Augmented-Reality/SKILL.md) | Placing graphics on live video: marker tracking, camera calibration, position and angle. |

**Machine learning**

| Skill | What it helps with |
|---|---|
| [AI-Model](plugins/SuperSkill/skills/AI-Model/SKILL.md) | Language models: attention, tokenizers, fine-tuning, answers from documents, agents that use tools. |
| [Neural-Network](plugins/SuperSkill/skills/Neural-Network/SKILL.md) | Neural networks from scratch, and why one does not learn, overfits or returns NaN. |
| [Visual-Recognition](plugins/SuperSkill/skills/Visual-Recognition/SKILL.md) | Recognising things in images: faces, text, licence plates, traffic signs, objects. |
| [Applied-ML](plugins/SuperSkill/skills/Applied-ML/SKILL.md) | Recommenders, spam filters, spell checkers, forecasts and classifiers on tables or text. |

<!-- /skills:en -->

Thirty sections of the source map to one skill each. Its "Uncategorized" section is split by mechanism into Systems-Tools, Dev-Tools, Protocols-Parsers, Backend-Services, Applied-ML and Core-Algorithms, with a few links filed under the domain they belong to.

## Limits

All 383 links are filed, but the tutorials behind them were sampled, not all read, and their code was not run. Memory-Allocator, Bot, and the package manager, decision tree and GAN parts lean mostly on general knowledge.

## Maintain

- [docs/AUTHORING.md](docs/AUTHORING.md): the rules every skill follows
- `python tools/check.py`: checks those rules and that the Router lists every skill with its companions
- `python tools/logo.py`: redraws the logo files in `docs/media/`
- `python tools/links.py tools/data/links.json tools/data/status.json`: regenerates the tutorial lists
- `python tools/page.py`: regenerates the project page in `docs/` and the skill lists in this file, from `tools/data/descriptions.txt`
- `claude plugin validate .`: checks the manifests

## Licence

Proprietary, all rights reserved. You may read this repository on GitHub. Using, copying, changing, distributing it or training AI on it needs written permission; see [LICENSE](LICENSE). The source list, build-your-own-x, is CC0, and the linked tutorials belong to their authors.

Voice in the videos: ElevenLabs ([elevenlabs.io](https://elevenlabs.io)).

## Türkçe

SuperSkills, Claude Code için 38 skill'dir. [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) listesindeki 383 eğitimden damıtıldı. Her skill kendi alanında temel modeli, her adımı kanıtlı bir yapım sırasını, belirtiye göre tuzak tablosunu, değişmezleri ve bitiş listesini verir. `SuperSkill:Router` isteğin zor kısmını bulur ve yalnızca gereken bir ila üç skill'i yükler.

2.0'da Router her skill'i, hangisinin hangisiyle ne zaman açılacağıyla birlikte yazıyor: [güncelleme notları](CHANGELOG.md#türkçe).

Tanıtım videosu ve bütün skill'ler: [Türkçe sayfa](https://terare42.github.io/SuperSkills/tr/).

### Skill'ler

<!-- skills:tr -->

**Giriş**

| Skill | Ne işe yarar |
|---|---|
| [Router](plugins/SuperSkill/skills/Router/SKILL.md) | İsteğini okur, zor kısmını bulur ve ona uyan bir ile üç arası skill'i açar. Hangisinin hangisiyle, ne zaman açılacağını bilir. |
| [Craft](plugins/SuperSkill/skills/Craft/SKILL.md) | Genel yöntem: önce çalışan küçücük bir sürüm, her adımda kanıt, hatada gerçek neden. Başka skill'in kapsamadığı işler için. |

**Veri ve durum**

| Skill | Ne işe yarar |
|---|---|
| [Database](plugins/SuperSkill/skills/Database/SKILL.md) | Depolama motoru, B-ağacı, günlük, indeks ve işlemler. Yavaş sorguyu, kaybolan yazmayı ve bozulan dosyayı açıklar. |
| [Search-Engine](plugins/SuperSkill/skills/Search-Engine/SKILL.md) | Tam metin arama: metni kelimelere ayırma, indeks kurma, sonuçları sıralama, yazım hatasını hoş görme. |
| [Distributed-Systems](plugins/SuperSkill/skills/Distributed-Systems/SKILL.md) | Anlaşması gereken birden çok makine: lider seçimi, kopyalama, dağıtık kilit, kaybolan ya da çiftlenen mesajlar. |
| [Git](plugins/SuperSkill/skills/Git/SKILL.md) | Git geçmişi nasıl saklar, karşılaştırır ve birleştirir. Kayıp commit'i ve kötü giden rebase'i kurtarmaya da yarar. |
| [Blockchain](plugins/SuperSkill/skills/Blockchain/SKILL.md) | Bloklar, cüzdanlar, imzalı işlemler ve iş ispatı. Geçersiz imzayı ve tutmayan bakiyeyi bulur. |
| [BitTorrent-Client](plugins/SuperSkill/skills/BitTorrent-Client/SKILL.md) | Torrent istemcisi ve parçalı indirme: eş bulma, her parçayı doğrulama, kaldığı yerden sürdürme. |
| [Core-Algorithms](plugins/SuperSkill/skills/Core-Algorithms/SKILL.md) | Hash tablosu, ağaç, yığın, graf, sıralama ve önbellek. Fazla yavaş ya da uç durumda yanlış çalışan kod için. |

**Servisler ve ağ**

| Skill | Ne işe yarar |
|---|---|
| [Web-Server](plugins/SuperSkill/skills/Web-Server/SKILL.md) | HTTP ve WebSocket sunucuları, vekil sunucular: isteği doğru okuma, yavaş istemci, takılan ya da sızan bağlantı. |
| [Backend-Services](plugins/SuperSkill/skills/Backend-Services/SKILL.md) | Uygulamanın arkasındaki parçalar: önbellek, yük dengeleyici, sohbet, link kısaltıcı, tek oturum açma. Bayat veriyi ve çift yazmayı çözer. |
| [Network-Stack](plugins/SuperSkill/skills/Network-Stack/SKILL.md) | HTTP'nin altında olanlar: IP, TCP, UDP, tüneller ve VPN. Kopmayı, yeniden göndermeyi ve duran aktarımı açıklar. |
| [Protocols-Parsers](plugins/SuperSkill/skills/Protocols-Parsers/SKILL.md) | JSON, CSV, DNS, MQTT gibi dosya biçimlerini ve ağ mesajlarını okuma ve yazma; bozuk girdi dahil. |
| [Bot](plugins/SuperSkill/skills/Bot/SKILL.md) | Discord, Telegram, Slack ve GitHub botları, webhook'lar: çift cevap, kaçan olay, hız sınırı. |

**Web istemcisi**

| Skill | Ne işe yarar |
|---|---|
| [Frontend-Framework](plugins/SuperSkill/skills/Frontend-Framework/SKILL.md) | React benzeri kütüphaneler ekranı nasıl günceller. Eski kalan state'i, kaybolan odağı ve sonsuz çizimi bulur. |
| [Web-Browser](plugins/SuperSkill/skills/Web-Browser/SKILL.md) | Tarayıcı HTML ve CSS'i nasıl sayfaya çevirir. Kayan sayfayı, takılan yüklemeyi ve CORS hatasını açıklar. |
| [Template-Engine](plugins/SuperSkill/skills/Template-Engine/SKILL.md) | Metni veriyle dolduran şablonlar: döngü, koşul ve çıktıyı güvenle kaçışlama. |

**Diller ve araçlar**

| Skill | Ne işe yarar |
|---|---|
| [Programming-Language](plugins/SuperSkill/skills/Programming-Language/SKILL.md) | Yorumlayıcı ve derleyici: sözcük çözümleyici, ayrıştırıcı, kapsam, closure, tip denetimi, çöp toplayıcı. |
| [Regex-Engine](plugins/SuperSkill/skills/Regex-Engine/SKILL.md) | Desen eşleştirme içeride nasıl çalışır; bazı desenler neden takılır ya da yanlış metni yakalar. |
| [Command-Line-Tool](plugins/SuperSkill/skills/Command-Line-Tool/SKILL.md) | Düzgün davranan terminal araçları: argümanlar, pipe, çıkış kodu, ilerleme çubuğu, JSON çıktısı. |
| [Shell](plugins/SuperSkill/skills/Shell/SKILL.md) | Başka program başlatan programlar: takılan pipe, zombi süreç, yanlış şeyi durduran Ctrl-C. |
| [Text-Editor](plugins/SuperSkill/skills/Text-Editor/SKILL.md) | Terminal editörü ve tam ekran terminal uygulaması: imleç, kaydırma, geri alma, sözdizimi rengi, ortak düzenleme. |
| [Dev-Tools](plugins/SuperSkill/skills/Dev-Tools/SKILL.md) | Paketleyici, derleme sistemi, test çalıştırıcı, paket yöneticisi ve tarayıcı eklentisi. Bayat ve kararsız derlemenin izini sürer. |

**Sistemler**

| Skill | Ne işe yarar |
|---|---|
| [Operating-System](plugins/SuperSkill/skills/Operating-System/SKILL.md) | Çekirdek kodu: açılış, kesmeler, bellek sayfalama, zamanlama, sürücüler. Triple fault'u ve donmayı bulur. |
| [Docker](plugins/SuperSkill/skills/Docker/SKILL.md) | Konteyner Linux'ta bir süreci nasıl yalıtır; neden sinyali duymaz, belleği biter ya da ağı kopar. |
| [Memory-Allocator](plugins/SuperSkill/skills/Memory-Allocator/SKILL.md) | malloc, arena ve havuz yazma. Bellek sızıntısını, bozulan heap'i ve iki kez serbest bırakmayı bulur. |
| [Emulator-VM](plugins/SuperSkill/skills/Emulator-VM/SKILL.md) | CHIP-8, Game Boy gibi emülatörler ve bytecode makineleri; programın saptığı komutu bulma. |
| [Processor](plugins/SuperSkill/skills/Processor/SKILL.md) | Verilog ya da VHDL ile işlemci tasarımı: boru hattı, FPGA kartı, donanımla uyuşmayan simülasyon. |
| [Systems-Tools](plugins/SuperSkill/skills/Systems-Tools/SKILL.md) | Alt düzey Linux araçları: hata ayıklayıcı, sistem çağrısı, terminal emülatörü, pencere yöneticisi, codec. |

**Grafik ve simülasyon**

| Skill | Ne işe yarar |
|---|---|
| [3D-Renderer](plugins/SuperSkill/skills/3D-Renderer/SKILL.md) | 3B sahne çizme: ışın izleme, rasterleştirme, kamera, gölgelendirici, gölge, doku. |
| [Game](plugins/SuperSkill/skills/Game/SKILL.md) | Oyun döngüsü, hareket, çarpışma, bölüm, düşman ve kontroller; motorlu ya da motorsuz. |
| [Physics-Engine](plugins/SuperSkill/skills/Physics-Engine/SKILL.md) | Hareketli cisimler, çarpışma, eklem ve sürtünme. Titreyen, batan ya da duvardan geçen nesneyi düzeltir. |
| [Voxel-Engine](plugins/SuperSkill/skills/Voxel-Engine/SKILL.md) | Minecraft benzeri blok dünyalar: parçalar, arazi üretimi, hızlı mesh, yürüdükçe yükleme. |
| [Augmented-Reality](plugins/SuperSkill/skills/Augmented-Reality/SKILL.md) | Canlı görüntünün üstüne grafik koyma: işaretçi takibi, kamera kalibrasyonu, konum ve açı. |

**Makine öğrenmesi**

| Skill | Ne işe yarar |
|---|---|
| [AI-Model](plugins/SuperSkill/skills/AI-Model/SKILL.md) | Dil modelleri: attention, tokenizer, ince ayar, belgelerden cevap verme, araç kullanan ajanlar. |
| [Neural-Network](plugins/SuperSkill/skills/Neural-Network/SKILL.md) | Sıfırdan sinir ağı; ağ neden öğrenmez, ezberler ya da NaN verir. |
| [Visual-Recognition](plugins/SuperSkill/skills/Visual-Recognition/SKILL.md) | Görüntüde tanıma: yüz, yazı, plaka, trafik işareti, nesne. |
| [Applied-ML](plugins/SuperSkill/skills/Applied-ML/SKILL.md) | Öneri sistemi, spam filtresi, yazım denetleyici, tahmin; tablo ve metin sınıflandırma. |

<!-- /skills:tr -->

Eğitimlerin hepsi baştan sona okunmadı, örneklendi; içlerindeki kodlar çalıştırılmadı.

**Lisans:** Tüm hakları saklıdır. Depoyu GitHub'da okuyabilirsin; kurmak, kullanmak, kopyalamak, değiştirmek, dağıtmak ya da yapay zekâ eğitiminde kullanmak için önce yazılı izin gerekir. İzin için [issue aç](https://github.com/terare42/SuperSkills/issues).
