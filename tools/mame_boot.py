# -*- coding: utf-8 -*-
"""Boot this machine's ROMs in MAME, next to the original Sharp ROMs, and save screenshots.

    python tools/mame_boot.py [MAME_EXE] [--seconds N]

  -> analysis/mame_boot_mz80c.png   driver mz80c: U35 monitor VER4.0 + U50 CG (this machine)
     analysis/mame_boot_sharp.png   driver mz80kj: SP-1002 + Japanese CG (reference)
     analysis/mame_chars_*.png      same, after writing codes 00-FF into VRAM rows 4-11

MAME_EXE defaults to D:/msys64/home/milds/mame/mz80.exe: MAME with the patch in
mame/ applied and built as SUBTARGET=mz80 (see mame/README.md).

mz80c (added by mame/mz80c.patch) takes the dumps as they are:
  u35_m-rom_v4.bin  <- rom/U35_M-ROM_V4.bin      u50_cg-rom.bin <- rom/U50_CG-ROM.bin
  The checksums match the driver, so MAME runs it without warnings.

mz80kj (stock MAME) is fed what we have of the original set:
  sp1002.rom     <- ref/sharp/sp1002.rom
  mz80k.jpn      <- ref/sharp/80kcgj.rom with each byte bit-reversed (the mz80kj screen draws from
                    this file with bit 0 as the leftmost dot; the real mz80k.jpn dump is not available)
  80kcgj.rom     <- ref/sharp/80kcgj.rom
  mz80kfdif.rom  <- 1 KB of FF (floppy interface ROM, not available)
  MAME reports wrong checksums for the two stand-ins and runs anyway.
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = list(sys.argv[1:])
secs = 6
if '--seconds' in args:
    i = args.index('--seconds')
    secs = int(args[i + 1])
    del args[i:i + 2]
MAME = args[0] if args else 'D:/msys64/home/milds/mame/mz80.exe'
BUILD = os.path.join(ROOT, 'build', 'mame')


def rd(p):
    return open(os.path.join(ROOT, p), 'rb').read()


def rev(b):
    return bytes(int('{:08b}'.format(x)[::-1], 2) for x in b)


cgj = rd('ref/sharp/80kcgj.rom')
RUNS = {  # name: (driver, {file: data})
    'mz80c': ('mz80c', {'u35_m-rom_v4.bin': rd('rom/U35_M-ROM_V4.bin'),
                        'u50_cg-rom.bin': rd('rom/U50_CG-ROM.bin')}),
    'sharp': ('mz80kj', {'sp1002.rom': rd('ref/sharp/sp1002.rom'), 'mz80k.jpn': rev(cgj),
                         '80kcgj.rom': cgj, 'mz80kfdif.rom': b'\xff' * 1024}),
}

LUA = r'''
local frames, n = %d, 0
local function tick()
  n = n + 1
  if n == frames then manager.machine.video:snapshot() end          -- 0000.png: boot screen
  if n == frames + 2 then                                           -- put codes 00-FF in VRAM rows 4-11
    local sp = manager.machine.devices[":maincpu"].spaces["program"]
    for c = 0, 255 do
      sp:write_u8(0xD000 + (4 + c // 32) * 40 + 4 + c %% 32, c)
    end
  end
  if n == frames + 10 then manager.machine.video:snapshot() end     -- 0001.png: character chart
  if n == frames + 12 then manager.machine:exit() end
end
-- keep the subscription in a global, or it is garbage-collected and the notifier stops
if emu.add_machine_frame_notifier then _G.snap_sub = emu.add_machine_frame_notifier(tick)
else emu.register_frame_done(tick) end
'''

os.makedirs(BUILD, exist_ok=True)
lua = os.path.join(BUILD, 'snap.lua')
open(lua, 'w').write(LUA % (secs * 60))

for name, (driver, files) in RUNS.items():
    rompath = os.path.join(BUILD, name)
    d = os.path.join(rompath, driver)
    shutil.rmtree(rompath, ignore_errors=True)
    os.makedirs(d)
    for fn, data in files.items():
        open(os.path.join(d, fn), 'wb').write(data)
    snapdir = os.path.join(rompath, 'snap')
    cmd = [MAME, driver, '-rompath', rompath, '-snapshot_directory', snapdir,
           '-snapname', '%i', '-snapsize', '640x400', '-skip_gameinfo', '-window', '-nomaximize',
           '-sound', 'none', '-nothrottle', '-autoboot_script', lua,
           # -seconds_to_run <= 300 also suppresses the "wrong checksum" warning screen that
           # would otherwise wait for a key press; it is a safety stop too
           '-seconds_to_run', str(secs + 30),
           '-cfg_directory', os.path.join(BUILD, 'cfg'), '-nvram_directory', os.path.join(BUILD, 'nvram')]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(MAME))
    print('[%s: %s] exit %d' % (name, driver, r.returncode))
    for line in (r.stdout + r.stderr).splitlines():
        if line.strip() and 'Average speed' not in line:
            print('   ', line)
    for i, what in ((0, 'boot'), (1, 'chars')):
        src = os.path.join(snapdir, '%04d.png' % i)
        if os.path.exists(src):
            dst = os.path.join(ROOT, 'analysis', 'mame_%s_%s.png' % (what, name))
            shutil.copy(src, dst)
            print('    ->', os.path.relpath(dst, ROOT))
