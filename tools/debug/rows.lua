-- emu.py --script, run by rows.py. Two modes:
-- BOOT=1 (with --debugger, hooks miss calls under JIT): play the opening to its third line and keep ready.dst, a state
--   taken 2-4 frames before that line is fetched by 0x2069ed4(mgr, dst, slot 2, row 2).
-- else (--state-in ready.dst): for each row in ROWS ("table row hexbytes") load the state, write our row over the
--   loaded table's entry 2, tap once to finish the typewriter, take the picture.
local ROW = 2

if BOOT then
  local seen, ring, k = {}, {}, 0
  L.on_exec(0x2069ed4, function()
    if memory.getregister("arm9.r2") ~= 2 then return end
    local r = memory.getregister("arm9.r3")
    L.log(string.format("fetch %d row %d", L.frame, r))
    if r == ROW and seen[ROW - 1] and seen[0] and ring[1] then found = true end
    if r == 0 then seen = {} end
    seen[r] = true
  end)
  L.on_frame(function(n)
    if n < 2300 then return end
    if found then
      L.log("ready " .. ring[1]); os.remove(OUT .. "ready.dst"); os.rename(OUT .. ring[1], OUT .. "ready.dst"); L.stop(); found = nil
      return
    end
    if n % 24 == 2 then L.press("t128,96", 3); L.press("-", 3) end
    if seen[0] and seen[ROW - 1] and n % 2 == 0 then
      k = k + 1
      ring = { ring[2], "ring" .. k % 3 .. ".dst" }
      L.save_state("ring" .. k % 3 .. ".dst")
    end
  end)
  return
end

local todo, at, p = {}, 1, 0
for l in io.lines(ROWS) do
  local t, r, h = l:match("(%d+) (%d+) (%x+)")
  todo[#todo + 1] = { t = t, r = r, h = h }
end
local TAP, SHOT = TAP_AT or 24, SHOT_AT or 34

local function poke(h)
  local mgr = memory.readdword(0x2047354) -- the literal the bubble code (0x20472a0) passes as mgr
  local head, base = memory.readdword(mgr + 8), memory.readdword(mgr + 0x1c + 2 * 16)
  local off = memory.readdword(head + 8 * (ROW + 1)) -- over the text of the rows after it, never fetched from here
  for i = 0, #h / 2 - 1 do memory.writebyte(base + off + i, tonumber(h:sub(2 * i + 1, 2 * i + 2), 16)) end
  memory.writedword(head + 8 * ROW, off)
  memory.writedword(head + 8 * ROW + 4, #h / 2)
end

L.on_frame(function()
  p = p + 1
  local c = todo[at]
  if p == 1 then poke(c.h)
  elseif p == TAP then L.press("t128,96", 3); L.press("-", 2)
  elseif p == SHOT then
    L.shot(c.t .. "_" .. c.r .. ".png")
    L.log(string.format("TEXT %X", tonumber(c.t) * 65536 + tonumber(c.r)))
    at, p = at + 1, 0
    if at > #todo then L.stop(); at = #todo; p = 1000 else L.load_state(STATE_IN) end
  end
end)
