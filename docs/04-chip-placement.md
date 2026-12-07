# 04. 칩 배치와 방향 (다시 꽂기용)

기준 사진 [`photos/20261207_190744.jpg`](../photos/20261207_190744.jpg) 방향 (CN1 에지 커넥터 오른쪽, 전원 입력 아래쪽). 가로 칩은 글씨가 왼쪽→오른쪽으로 읽혀 **노치 왼쪽·1번 핀 왼쪽 아래**, 세로 칩은 글씨가 위→아래로 읽혀 **노치 위쪽·1번 핀 왼쪽 위**입니다. 방향은 기준 사진의 글씨 방향으로 판단했고, 칩을 뺄 때 노치를 직접 확인해 표를 고치세요.

그림: [`analysis/chip_placement_map.jpg`](../analysis/chip_placement_map.jpg) (`python tools/draw_chip_map.py`로 다시 생성).

| 자리 | 부품 | 표기 | 놓인 방향 | 노치 | 같은 부품이 있는 자리 |
| --- | --- | --- | --- | --- | --- |
| U1 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U2 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U3 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U4 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U5 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U6 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U7 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U8 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U9 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U10 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U11 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U12 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U13 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U14 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U15, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U15 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U16, U17, U18, U19, U20, U21, U22, U23, U24 |
| U16 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U17, U18, U19, U20, U21, U22, U23, U24 |
| U17 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U18, U19, U20, U21, U22, U23, U24 |
| U18 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U19, U20, U21, U22, U23, U24 |
| U19 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U20, U21, U22, U23, U24 |
| U20 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U21, U22, U23, U24 |
| U21 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U22, U23, U24 |
| U22 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U23, U24 |
| U23 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U24 |
| U24 | 4116 DRAM | NEC D416C-2 | 가로 | 왼쪽 | U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15, U16, U17, U18, U19, U20, U21, U22, U23 |
| U25 | 74LS00 | NS DM74LS00N · SP250* | 가로 | 왼쪽 | U65, U67 |
| U26 | 74LS157 | Mitsubishi M74LS157P · 830201 | 가로 | 왼쪽 | U27, U38, U39, U40 |
| U27 | 74LS157 | 74LS157 · 2N9 · 삼각 로고 | 가로 | 왼쪽 | U26, U38, U39, U40 |
| U28 | 74150 | Fairchild F74150PC · 7922 SINGAPORE | 가로 | 왼쪽 | - |
| U29 | 74LS04 | Mitsubishi M74LS04P · 824601 | 가로 | 왼쪽 | U64, U83 |
| U30 | 74LS74 | NS DM74LS74AN · S+P8308* | 가로 | 왼쪽 | U74, U81 |
| U31 | 74LS154 | NS DM74LS154N · SB8229* | 가로 | 왼쪽 | - |
| U32 | 74LS20 | Hitachi HD74LS20P · 2M4 8 | 가로 | 왼쪽 | U33, U57 |
| U33 | 74LS20 | Hitachi HD74LS20P · 2M4 8 | 가로 | 왼쪽 | U32, U57 |
| U34 | 74LS244 | NS DM74LS244N · SB8250* | 가로 | 왼쪽 | U44, U45, U51 |
| U35 | 2732 EPROM | NEC D2732D · 8247EX040 · 라벨 V4 | 가로 | 왼쪽 | - |
| U36 | 7425 | Hitachi HD7425P · 2H1 T | 가로 | 왼쪽 | - |
| U37 | 74LS02 | Mitsubishi M74LS02P · 8246A1 | 가로 | 왼쪽 | U66 |
| U38 | 74LS157 | 74LS157 · 2N9 · 삼각 로고 | 가로 | 왼쪽 | U26, U27, U39, U40 |
| U39 | 74LS157 | 74LS157 · 297 · 삼각 로고 | 가로 | 왼쪽 | U26, U27, U38, U40 |
| U40 | 74LS157 | 74LS157 · 2N9 · 삼각 로고 | 가로 | 왼쪽 | U26, U27, U38, U39 |
| U41 | 2114 SRAM | NEC µPD2114LC · 830485 | 가로 | 왼쪽 | U42 |
| U42 | 2114 SRAM | NEC µPD2114LC · 830485 | 가로 | 왼쪽 | U41 |
| U43 | 74LS245 | Motorola SN74LS245N · I8220 | 가로 | 왼쪽 | - |
| U44 | 74LS244 | NS DM74LS244N · SB8250* | 가로 | 왼쪽 | U34, U45, U51 |
| U45 | 74LS244 | NS DM74LS244N · SB8250* | 가로 | 왼쪽 | U34, U44, U51 |
| U46 | Z80 CPU | NEC D780C · P21056-204 | 가로 | 왼쪽 | - |
| U47 | 74100 | TI SN74100N · MALAYSIA 8201C | 가로 | 왼쪽 | - |
| U48 | 74197 | TI SN74197N · J8005B | 가로 | 왼쪽 | U49 |
| U49 | 74197 | TI SN74197N · J8005B | 가로 | 왼쪽 | U48 |
| U50 | 2716 EPROM | Hitachi HN462716 · JAPAN 0G1 · 손글씨 라벨 MZ CG? | 가로 | 왼쪽 | - |
| U51 | 74LS244 | NS DM74LS244N · SB8250* | 가로 | 왼쪽 | U34, U44, U45 |
| U52 | 74LS241 | Mitsubishi M74LS241P · 820200 | 가로 | 왼쪽 | U53 |
| U53 | 74LS241 | Mitsubishi M74LS241P · 820200 | 가로 | 왼쪽 | U52 |
| U54 | 74LS107 | Hitachi HD74LS107P · 2E4 7 | 가로 | 왼쪽 | U62, U70, U71, U79 |
| U55 | 74LS86 | Hitachi HD74LS86P · 2H4 2 | 가로 | 왼쪽 | - |
| U56 | 74LS93 | Mitsubishi M74LS93P · 8232A0 | 가로 | 왼쪽 | U69, U78 |
| U57 | 74LS20 | Hitachi HD74LS20P · 2M4 8 | 가로 | 왼쪽 | U32, U33 |
| U58 | 74LS165 | Mitsubishi M74LS165P · 8230A0 | 가로 | 왼쪽 | - |
| U59 | 74LS42 | NS DM74LS42N · SP223* | 가로 | 왼쪽 | - |
| U60 | 74LS145 | Hitachi HD74LS145P · 2C3 7 | 세로 | 위 | - |
| U61 | 74121 | TI SN74121N · MALAYSIA 218X | 가로 | 왼쪽 | U84 |
| U62 | 74LS107 | Hitachi HD74LS107P · 2E4 7 | 가로 | 왼쪽 | U54, U70, U71, U79 |
| U63 | 74LS08 | TI SN74LS08N · T306BJ | 가로 | 왼쪽 | - |
| U64 | 74LS04 | Hitachi HD74LS04P · 3A3 1 | 가로 | 왼쪽 | U29, U83 |
| U65 | 74LS00 | NS DM74LS00N · SP250* | 가로 | 왼쪽 | U25, U67 |
| U66 | 74LS02 | Mitsubishi M74LS02P · 8246A1 | 가로 | 왼쪽 | U37 |
| U67 | 74LS00 | NS DM74LS00N · SP250* | 가로 | 왼쪽 | U25, U65 |
| U68 | 8255 PPI | Mitsubishi M5L8255AP-5 · JAPAN 820501 | 세로 | 위 | - |
| U69 | 74LS93 | Mitsubishi M74LS93P · 8232A0 | 가로 | 왼쪽 | U56, U78 |
| U70 | 74LS107 | NS DM74LS107AN · SP8304* | 가로 | 왼쪽 | U54, U62, U71, U79 |
| U71 | 74LS107 | NS DM74LS107AN · SP8304* | 가로 | 왼쪽 | U54, U62, U70, U79 |
| U72 | 74LS10 | Hitachi HD74LS10P · 2E3 4 | 가로 | 왼쪽 | - |
| U73 | 8253 PIT | Mitsubishi M5L8253P-5 · JAPAN 823801 | 가로 | 왼쪽 | - |
| U74 | 74LS74 | NS DM74LS74AN · S+P8308* | 세로 | 위 | U30, U81 |
| U75 | 7406 | NS DM7406N · P243 | 세로 | 위 | - |
| U76 | 74LS14 | Motorola SN74LS14N · K8250 | 세로 | 위 | - |
| U77 | 555 | NS LM555CN · M234 | 세로 | 위 | U82 |
| U78 | 74LS93 | Mitsubishi M74LS93P · 8232A0 | 가로 | 왼쪽 | U56, U69 |
| U79 | 74LS107 | NS DM74LS107AN · SP8304* | 가로 | 왼쪽 | U54, U62, U70, U71 |
| U80 | 74LS126 | Hitachi HD74LS126AP · 2E3 T | 가로 | 왼쪽 | - |
| U81 | 74LS74 | NS DM74LS74AN · S+P8308* | 가로 | 왼쪽 | U30, U74 |
| U82 | 555 | NS LM555CN · M234 | 가로 | 왼쪽 | U77 |
| U83 | 74LS04 | Mitsubishi M74LS04P · 824601 | 가로 | 왼쪽 | U29, U64 |
| U84 | 74121 | TI SN74121N · MALAYSIA 218X | 가로 | 왼쪽 | U61 |

같은 품번끼리는 전기적으로 바꿔 꽂을 수 있는 경우가 많지만, **ROM(U35 M-ROM 2732, U50 CG-ROM 2716)은 내용이 달라 반드시 제자리**에 꽂아야 합니다. 4116 DRAM(U1–U24)도 소켓에 꽂혀 있습니다 (사용자 확인). 뺄 때 위치와 방향을 기록해 두십시오.
