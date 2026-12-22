defmodule Notes.Store do
  use Agent
  def start_link(_), do: Agent.start_link(fn -> [] end, name: __MODULE__)
  def put(note), do: Agent.update(__MODULE__, &[note | &1])
  def all, do: Agent.get(__MODULE__, & &1)
end
