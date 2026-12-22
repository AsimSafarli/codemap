require_relative 'note'

module Notes
  class Store
    def initialize = @notes = []
    def all = @notes

    def add(text)
      Note.new(id: @notes.size + 1, text: text).tap { |n| @notes << n }
    end
  end
end
