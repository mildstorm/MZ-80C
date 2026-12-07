# -*- coding: utf-8 -*-
"""Boot the MAME 'mz80kj' (Sharp MZ-80K, Japanese) driver with the original Sharp ROMs
and with this machine's ROM dumps, and save a screenshot of each.

    python tools/mame_boot.py [MAME_EXE] [--seconds N]

  -> analysis/mame_boot_sharp.png   (SP-1002 + Japanese CG, the reference)
     analysis/mame_boot_mz80c.png   (U35 monitor VER4.0 + U50 CG)
     analysis/mame_chars_*.png      (same, after writing codes 00-FF into VRAM rows 4-11)

MAME_EXE defaults to D:/msys64/home/milds/mame/mz80.exe, a MAME build with
SUBTARGET=mz80 SOURCES=src/mame/sharp/mz80.cpp.

How the ROM set is made (build/mame/<set>/mz80kj/):
  sp1002.rom     monitor, 4 KB at $0000        <- ref/sharp/sp1002.rom or rom/U35_M-ROM_V4.bin
  mz80k.jpn      CG the screen code draws from  <- CG with every byte bit-reversed, because MAME's
                 mz80kj screen_update reads bit 0 as the leftmost dot; our dumps have bit 7 leftmost
  80kcgj.rom     second CG bank (not drawn)     <- same CG, as dumped
  mz80kfdif.rom  floppy interface ROM at $F000  <- 1 KB of FF (not present on this board; no dump)
MAME warns about wrong checksums for the replaced files and runs anyway.
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:]]
secs = 8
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


SETS = {
    'sharp': (rd('ref/sharp/sp1002.rom'), rd('ref/sharp/80kcgj.rom')),
    'mz80c': (rd('rom/U35_M-ROM_V4.bin'), rd('rom/U50_CG-ROM.bin')),
}

LUA = r'''
local frames, n = %d, 0
-- keep the subscription in a global, or it is garbage-collected and the notifier stops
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
if emu.add_machine_frame_notifier then _G.snap_sub = emu.add_machine_frame_notifier(tick)
else emu.register_frame_done(tick) end
'''

os.makedirs(BUILD, exist_ok=True)
lua = os.path.join(BUILD, 'snap.lua')
open(lua, 'w').write(LUA % (secs * 60))

for name, (mon, cg) in SETS.items():
    d = os.path.join(BUILD, name, 'mz80kj')
    os.makedirs(d, exist_ok=True)
    for fn, data in (('sp1002.rom', mon), ('mz80k.jpn', rev(cg)), ('80kcgj.rom', cg), ('mz80kfdif.rom', b'\xff' * 1024)):
        open(os.path.join(d, fn), 'wb').write(data)
    snapdir = os.path.join(BUILD, name, 'snap')
    shutil.rmtree(snapdir, ignore_errors=True)
    cmd = [MAME, 'mz80kj', '-rompath', os.path.join(BUILD, name), '-snapshot_directory', snapdir,
           '-snapname', '%i','-snapsize', '640x400', '-skip_gameinfo', '-window', '-nomaximize',
           '-sound', 'none', '-nothrottle', '-autoboot_script', lua,
           # -seconds_to_run <= 300 also suppresses the "wrong checksum" warning screen that
           # would otherwise wait for a key press; it is a safety stop too
           '-seconds_to_run', str(secs + 30),
           '-cfg_directory', os.path.join(BUILD, 'cfg'), '-nvram_directory', os.path.join(BUILD, 'nvram')]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(MAME))
    print('[%s] exit %d' % (name, r.returncode))
    for line in (r.stdout + r.stderr).splitlines():
        if line.strip():
            print('   ', line)
    for i, what in ((0, 'boot'), (1, 'chars')):
        src = os.path.join(snapdir, '%04d.png' % i)
        if os.path.exists(src):
            dst = os.path.join(ROOT, 'analysis', 'mame_%s_%s.png' % (what, name))
            shutil.copy(src, dst)
            print('    ->', os.path.relpath(dst, ROOT))
