const std = @import("std");
const Store = @import("store.zig").Store;

pub fn main() !void {
    var s = Store.init(std.heap.page_allocator);
    try s.add("hello");
    std.debug.print("{d} notes\n", .{s.items.items.len});
}
