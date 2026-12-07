-- MAME autoboot script: type text slowly into the emulated MZ-80 keyboard, then snapshot and exit.
-- The text comes from the CMDS environment variable. Special characters:
--   ~  wait 2 s        ^  press the "SML CAP" key (row 6 bit 5) = Hangul/kana mode toggle
--   \r CR              \b DEL
-- Example (PowerShell, in the MAME folder; ROMs in <rompath>\mz80c\):
--   $env:CMDS = "@`r~M1200`r"
--   .\mz80.exe mz80c -rompath <rompath> -autoboot_script <repo>\tools\mame_type.lua `
--       -seconds_to_run 200 -snapname test -nothrottle -sound none -window
-- Keys are posted 12 frames apart: posted at full speed, the monitor drops characters.
local script = os.getenv("CMDS") or "@\r"
local q, n, wait = {}, 0, 120
for c in script:gmatch(".") do q[#q + 1] = c end
local i, nextf, done = 1, wait, nil
_G.sub_cmd = emu.add_machine_frame_notifier(function()
  n = n + 1
  if i <= #q and n >= nextf then
    local c = q[i]
    if c == "~" then nextf = n + 120
    elseif c == "^" then
      local f = manager.machine.ioport.ports[":LINE6"].fields["SML CAP"]
      f:set_value(1); _G.rel = n + 6; nextf = n + 20
    else manager.machine.natkeyboard:post(c); nextf = n + 12 end
    i = i + 1
    if i > #q then done = n + 240 end
  end
  if _G.rel and n == _G.rel then manager.machine.ioport.ports[":LINE6"].fields["SML CAP"]:clear_value(); _G.rel = nil end
  if done and n == done then manager.machine.video:snapshot() end
  if done and n == done + 2 then manager.machine:exit() end
end)
