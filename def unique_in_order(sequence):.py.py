def unique_in_order(sequence):
    # 1. Create the empty list we will return
    res = []
    
    # 2. Iterate through whatever was given to us (String, List, or Tuple)
    for item in sequence:
        
        # 3. Two checks combined:
        # A: Is the list empty? (len(res) == 0) -> If yes, always add the item.
        # B: Is the current item DIFFERENT from the last stored item? (item != res[-1])
        if len(res) == 0 or item != res[-1]:
            res.append(item)
            
    return res