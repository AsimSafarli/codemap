local note = require("notes.note")
local M, items = {}, {}

function M.add(text) items[#items + 1] = note.new(#items + 1, text) end
function M.all() return items end

return M
