# Sharp MZ-80K 원본 ROM (비교용 참조)

이 기계의 ROM 덤프(`rom/`)와 바이트 단위로 비교하기 위해 보관하는 **Sharp 원본 ROM**입니다. 저작권은 Sharp에 있습니다. 비교·보존 목적으로만 둡니다.

- 내려받은 곳: [sharpmz.net MZ-80K ROM 페이지](https://www.sharpmz.net/mz-80k/dldrom.htm) (2026-12-07)
- 확인: SHA-1이 [MAME `mz80.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/sharp/mz80.cpp)에 등록된 값과 같음 → 원본으로 판단
- 파일 이름은 MAME 이름에 맞췄습니다.

| 파일 | 내용 | 크기 | CRC32 | SHA-1 | 받은 파일 (sharpmz.net) |
| --- | --- | --- | --- | --- | --- |
| `sp1002.rom` | 모니터 SP-1002 | 4096 | `2223E677` | `518ffbe2333582ab36e6d76d1e03879a246ffa1c` | `80kmoni.zip` → `80kmoni.rom`. `mz80k2e rom.zip`(일본판 MZ-80K2E 모니터)도 **같은 파일** |
| `80kcg.rom` | CG-ROM 유럽판 | 2048 | `9B2FB88B` | `6d4d120bd0e3a8c781c581e3c379a39db610a4d2` | `80kcg.zip` → `80KCG.ROM` |
| `80kcgj.rom` | CG-ROM 일본판 (MZ-80K2E) | 2048 | `7767F11E` | `8dc88d088b2e7d3198bf856bd44d364fb6e5cfa4` | `mz80k2e jap cg.zip` → `MZ80K2E Jap CG` |

비교 결과: [`docs/06-rom-comparison.md`](../../docs/06-rom-comparison.md). 다시 비교하려면 `python tools/compare_rom.py`.
