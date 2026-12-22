defmodule Notes do
  alias Notes.Store
  alias Notes.Note

  def add(text), do: Store.put(%Note{text: text})
  def all, do: Store.all()
end
