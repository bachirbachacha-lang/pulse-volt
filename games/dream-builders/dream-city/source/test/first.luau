local W = require("./roblox")
local t = os.clock()
local w = W.new("../DreamBuilders_TEST_City.rbxl")
print("loaded", os.clock() - t); t = os.clock()
for _, s in w.services.ServerScriptService.children do print("run", s.props.Name); w:run(w.server, s) end
print("server ran", os.clock() - t, #w.errors, #w.warnings); t = os.clock()
w:advance(1)
print("1 s", os.clock() - t); t = os.clock()
print("prompts", #w:findAll(w.server, w.workspace, function(n) return n.class == "ProximityPrompt" end), "clicks", #w:findAll(w.server, w.workspace, function(n) return n.class == "ClickDetector" end), "water", #w.water)
local me = w:join("Sam")
print("joined", os.clock() - t); t = os.clock()
w:advance(5)
print("5 s", os.clock() - t)
for i, e in w.errors do if i < 12 then print("ERROR", e) end end
for i, e in w.warnings do if i < 30 then print("WARN", e) end end
for i, e in w.notes do if i < 30 then print("NOTE", e) end end
print(#w.errors, #w.warnings, #w.notes)
for k in w.old do print("OLD", k) end; for k in w.guessed do print("guessed", k) end
