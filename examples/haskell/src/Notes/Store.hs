module Notes.Store (empty, add) where

import Notes.Types

empty :: [Note]
empty = []

add :: String -> [Note] -> [Note]
add t ns = ns ++ [Note (length ns + 1) t]
