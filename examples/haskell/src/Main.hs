module Main where

import Notes.Store (add, empty)
import Notes.Types (Note (..))

main :: IO ()
main = print (add "hello" empty)
