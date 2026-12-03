def count_all [n] (k: i64) (xs: [n]i64) : [k]i64 =
  hist (+) 0 k xs (replicate n 1)

-- ==
-- entry: part1
-- script input { $loadbytes "example.txt" }
-- output { 11i64 }
entry part1 (s: []u8) : i64 =
  let k = length s
  let (l, r) = columns s
  in i64.sum (map2 (\a b -> i64.abs (a - b)) (sort l) (sort r))
