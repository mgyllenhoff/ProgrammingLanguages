(* Quicksort algorithm implementation in SML *)

(* Function to partition the list around a pivot element *)
fun partition (pivot, []) = ([], [])  (* If the list is empty, return two empty lists *)
  | partition (pivot, x::xs) =
      if x < pivot then
        let val (left, right) = partition (pivot, xs)
        in (x::left, right) end
      else
        let val (left, right) = partition (pivot, xs)
        in (left, x::right) end;

(* Function to implement the Quicksort algorithm *)
fun quicksort [] = []  (* An empty list is already sorted *)
  | quicksort (x::xs) = 
      let val (left, right) = partition (x, xs)  (* Partition the list into two parts *)
      in quicksort left @ [x] @ quicksort right  (* Recursively sort the two parts and combine them *)
      end;

(* Test the quicksort function with the given list *)
val test_list = [12, 3, 5, 67, 1, 2, 3, 5, 712, 3, 5, 67, 1, 2, 3, 5, 7];
val sorted_list = quicksort test_list;  (* Run the quicksort on the test list *)

(* Output the sorted list *)
val _ = print ("Sorted list: " ^ Int.toString (hd sorted_list) ^ "\n");
