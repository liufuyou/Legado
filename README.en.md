# Legado third-party builds

<p align="center">Community forks that took over after the official repo was emptied: which ones still ship, and who each is for.</p>

<p align="center"><a href="https://github.com/liufuyou/Legado">⭐️ star for support, thank you!</a></p>

**Last checked 2027-01-01** ｜ 7 builds, 5 updated within 60 days

**Contents**: [Why this list](#why-this-list) · [Builds](#builds) · [Which MD3 package](#which-md3-package) · [Before you install](#before-you-install) · [Switching and migrating](#switching-and-migrating) · [FAQ](#faq) · [Disclaimer](#disclaimer)

## Why this list

The original repo `gedoor/legado` was emptied in 2026: code, releases and tags all deleted, leaving only a notice. The author said the project involved infringement, accepted legal responsibility, and asked people to stop distributing it.

Since then, community forks have taken over. This list does one thing: show each fork, which ones still release, which have slowed down or stopped, and who each one is for.

No installers are hosted here — every link goes to that fork's own Releases page.

## Builds

Newest release first. **"Released" is the release date, not the last commit date** — the two often differ by weeks, and mixing them up makes a live fork look abandoned.

| Build | Platform | Latest | Released | Who it suits |
|---|---|---|---|---|
| [legado-with-MD3](https://github.com/HapeLee/legado-with-MD3/releases) | Android | 3.26.34<br><sub>beta channel 3.26.35-beta.1 · 2026-12-31</sub> | 2026-12-05 | MD3 redesign; different package name, coexists with the original |
| [LegadoTeam](https://github.com/LegadoTeam/legado/releases) | Android | 3.26123120<br><sub>beta channel 3.26123113 · 2026-12-31</sub> | 2026-12-31 | Closest to the original, restrained changes |
| [legadoT](https://github.com/skybbk1001/legadoT/releases) | Android | 3.26.120402<br><sub>beta channel 3.26.123113 · 2026-12-31</sub> | 2026-12-03 | Scheduled bookshelf refresh |
| [huajideshutiao](https://github.com/huajideshutiao/legado/releases) | Android | 3.26.120121<br><sub>beta channel 3.26.12251710 · 2026-12-25</sub> | 2026-12-01 | Cross-platform rewrite in progress; worth watching, not a daily driver |
| [legado-E（Sigma）](https://github.com/Luoyacheng/legado-E/releases) | Android | 3.26.030717<br><sub>beta channel 3.26.122502 · 2026-12-24</sub> | 2026-03-07 | A different direction; stable line is old, beta still ships |
| [legado-Harmony](https://github.com/mgz0227/legado-Harmony/releases) | HarmonyOS | V1.0.6.218 | 2026-10-26<br><sub>Less active · 67 d</sub> | Native HarmonyOS client, the only option so far |
| [Legado-Tauri](https://github.com/LegadoTeam/Legado-Tauri-Release/releases)<br><sub>pre-release only</sub> | Windows / macOS / Linux | 0.9.11 | 2026-05-28<br><sub>Dormant · 218 d</sub> | Desktop branch, pre-release only so far |

## Which MD3 package

Only legado-with-MD3 ships several packages; the others generally ship one universal build.

| Package | Difference |
|---|---|
| `core` | Base build, cloud OCR works, smaller download |
| `comic` | Bundled local OCR and watermark removal, much larger — pick this for manga |

Take `arm64-v8a` unless the device is very old; 32-bit builds are only needed on pre-2017 hardware.

## Before you install

1. **Most forks reuse the package name `io.legado.app`** but are signed differently, so installing over the original fails — you must uninstall first. Sources, bookshelf and reading progress go with it, so export a backup from the old build before switching.
2. **MD3 is the exception**, with the package name `io.legato.kazusa`. It installs alongside the original, so you can try it and delete it later without touching your data.
3. **You cannot verify that the APK matches the source.** These repos are open, but whether the binary you install was built from them is unverifiable unless you compile it yourself. Take builds from the Releases pages above, not from random file-sharing links.

## Switching and migrating

- Export from the old build first: sources, bookshelf and reading history are backed up separately.
- Two builds with the same package name cannot coexist; confirm the backup file opens before uninstalling.
- Import sources first, then the bookshelf — progress travels with the bookshelf, and the reverse order loses it.
- Databases differ between forks. Cross-fork imports may keep only titles, losing chapters and progress.

## FAQ

**It crashes on launch.** Make sure the old build was fully removed — leftovers under the same package name break signature checks. Otherwise try another fork; stability varies a lot.

**Sources import but search finds nothing.** Usually one dead source, not the app. Disable the ones that error out after a bulk update.

**Desktop?** Only Legado-Tauri, and it is pre-release only, so treat it as a supplement.

**Will my old data carry over?** Between forks sharing a package name, usually yes. Across different package names (MD3, for example) you have to export and import.

## Disclaimer

- This page only indexes public links. No installers are hosted or distributed here.
- Each build belongs to its own author; this project is not affiliated with any of them.
- Safety and usability of each build are for the user to judge; no endorsement is implied.
- Follow the laws of your jurisdiction. For personal study only.

Spotted an outdated release or a dead link? [Open an issue](https://github.com/liufuyou/Legado/issues).
