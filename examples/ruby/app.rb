require 'sinatra'
require 'json'
require_relative 'lib/notes/store'

STORE = Notes::Store.new

get('/notes') { STORE.all.map(&:to_h).to_json }
post('/notes') { STORE.add(params['text']).to_h.to_json }
