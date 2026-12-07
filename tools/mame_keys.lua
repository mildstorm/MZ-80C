-- MAME autoboot script: hold/press MZ-80K matrix keys on a frame schedule, then snapshot and exit.
-- KEYS env var: space-separated steps "frame:action", actions:
--   +LINEn/Name   hold field Name of port :LINEn      -LINEn/Name   release it
--   snap          take a snapshot                     exit          quit
-- Field names are MAME's (e.g. LINE4/A has no name: use the bit, written as LINE4/#01).
-- Example: KEYS="120:+LINE4/#01 300:-LINE4/#01 400:snap 402:exit"
local steps = {}
for f, a in (os.getenv("KEYS") or ""):gmatch("(%d+):(%S+)") do steps[#steps + 1] = {tonumber(f), a} end
local function field(spec)
  local port, fname = spec:match("^(LINE%d)/(.+)$")
  local p = manager.machine.ioport.ports[":" .. port]
  local mask = fname:match("^#(%x+)$")
  for _, fl in pairs(p.fields) do
    if (mask and fl.mask == tonumber(mask, 16)) or fl.name == fname then return fl end
  end
  error("no field " .. spec)
end
local n, i = 0, 1
_G.sub_keys = emu.add_machine_frame_notifier(function()
  n = n + 1
  while steps[i] and steps[i][1] == n do
    local a = steps[i][2]
    if a == "snap" then manager.machine.video:snapshot()
    elseif a == "exit" then manager.machine:exit()
    elseif a:sub(1, 1) == "+" then field(a:sub(2)):set_value(1)
    elseif a:sub(1, 1) == "-" then field(a:sub(2)):clear_value() end
    i = i + 1
  end
end)
