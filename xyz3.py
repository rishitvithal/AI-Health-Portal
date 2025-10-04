def solution(A, B):
   max_possible = min(max(A, B), (A + B) // 4)
   
   for length in range(max_possible, 0, -1):
       pieces_from_A = A // length
       pieces_from_B = B // length
       
       if pieces_from_A + pieces_from_B >= 4:
           return length
           
   return 0