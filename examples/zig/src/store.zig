const std = @import("std");
const Note = @import("note.zig").Note;

pub const Store = struct {
    items: std.ArrayList(Note),
    pub fn init(a: std.mem.Allocator) Store { return .{ .items = std.ArrayList(Note).init(a) }; }
    pub fn add(self: *Store, text: []const u8) !void {
        try self.items.append(.{ .id = self.items.items.len + 1, .text = text });
    }
};
