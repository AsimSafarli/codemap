local store = require("notes.store")

store.add("hello")
for _, n in ipairs(store.all()) do print(n.id, n.text) end
