# MAME에서 MZ-80C 구동

이 기계의 ROM 덤프를 MAME에서 그대로 돌리기 위한 드라이버 추가분입니다. MAME 소스에 `mz80c` 세트를 하나 더하고, mz80 드라이버만 넣은 MAME(`mz80.exe`)를 빌드합니다.

| 파일 | 내용 |
| --- | --- |
| [`mz80c.patch`](mz80c.patch) | MAME 소스 패치: `src/mame/sharp/mz80.cpp`에 `mz80c` ROM 세트와 `COMP` 줄 추가, `src/mame/mame.lst`에 `mz80c` 등록 |
| [`build_mz80.ps1`](build_mz80.ps1) | 패치 적용(이미 적용돼 있으면 건너뜀) + UCRT64 환경에서 빌드 |

패치를 만든 기준은 MAME `mame0289-1789-g1e75d693fb3`(커밋 `1e75d693fb35553a789bc9a48bb56ac54f8550ff`)입니다. 더 새 MAME에서는 줄 위치가 달라 `git apply`가 실패할 수 있습니다. 그때는 패치 내용(아래)을 손으로 옮기면 됩니다.

## 추가한 드라이버 `mz80c`

```
ROM_START( mz80c )
	ROM_REGION( 0x10000, "maincpu", 0 )
	ROM_LOAD( "u35_m-rom_v4.bin", 0x0000, 0x1000, CRC(749cccf4) SHA1(8a3e742827f02a0fa0d8baeafe4e120210c169b8) )
	ROM_REGION( 0x1000, "chargen", ROMREGION_ERASEFF )
	ROM_LOAD( "u50_cg-rom.bin",   0x0000, 0x0800, CRC(c6349fa4) SHA1(38439c047be175174235304ef7677c49002696d1) )
ROM_END

COMP( 1983, mz80c, mz80kj, 0, mz80k, mz80k, mz80_state, init_mz80k, "<unknown>", "MZ-80C (Korean MZ-80K clone)", 0 )
```

| 결정 | 이유 |
| --- | --- |
| 하드웨어 설정은 `mz80k`를 그대로 씀 | 보드 구성(Z80, 4116 48KB, 2114 VRAM, 8255, 8253, 메모리 맵)이 MZ-80K와 같음 |
| 화면은 `mz80kj`가 아니라 `mz80k` 쪽 | U50은 비트 7이 왼쪽 점입니다. `mz80k` 화면이 이 순서이고, `mz80kj` 화면은 비트를 거꾸로 읽음 |
| FDIF ROM(`$F000`) 없음 | 보드에 EPROM 소켓이 U35, U50 두 개뿐 |
| 부모 세트 `mz80kj` | 일본판 CG와 SP-1002 모니터를 바탕으로 고친 ROM이므로 |
| ROM 파일 이름 | `rom/`의 파일 이름을 소문자로 바꾼 것 |

## 빌드

```powershell
powershell -File mame\build_mz80.ps1
```

- MSYS2 UCRT64 툴체인이 필요합니다. 셸을 띄우기 **전에** `MSYSTEM=UCRT64`를 설정해야 합니다. 이유는 스크립트 주석에 있습니다.
- `-j12`에서는 `emumem_mview.cpp`를 컴파일하다 메모리가 부족했습니다. 기본값은 `-j4`입니다.
- 결과물은 MAME 소스 폴더의 `mz80.exe`입니다.

## 실행

ROM 두 개를 `<rompath>\mz80c\` 폴더에 소문자 이름으로 두고 실행합니다.

```powershell
mz80.exe mz80c -rompath <rompath>
```

체크섬이 드라이버와 같아서 경고 없이 실행됩니다. 스크린샷까지 자동으로 하려면 저장소 루트에서 아래를 실행합니다.

```powershell
python tools/mame_boot.py
```

이 스크립트는 ROM을 `build/mame/`에 복사하고 `mz80c`와 원본 `mz80kj`를 차례로 부팅합니다. 결과 그림은 `analysis/mame_*.png`로 저장됩니다.

결과: [docs/07 9절](../docs/07-analysis-log.md#9-mame-에뮬레이터-부팅-시험)

![MAME mz80c](../analysis/mame_chars_mz80c.png)
