mod model;
mod store;

use crate::store::memory::MemoryStore;

fn main() {
    let mut s = MemoryStore::default();
    s.add("hello");
    println!("{:?}", s.all());
}
