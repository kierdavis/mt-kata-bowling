from collections import defaultdict

def score(input_str: str) -> int:
    # List of the number of pins knocked down on each throw.
    throws = []
    # Dictionary that maps an index into `throws` to an integer that
    # denotes how many times the value of that throw (the number of pins)
    # is counted in the final score sum.
    throw_mults = defaultdict(lambda: 1)

    frame_strs = input_str.split()
    for frame_index, frame_str in enumerate(frame_strs):
        is_last_frame = frame_index == len(frame_strs)-1
        for char in frame_str:
            throw_index = len(throws)
            if char == "/":
                n_pins = 10 - throws[throw_index-1]
                if not is_last_frame:
                    throw_mults[throw_index+1] += 1
            elif char == "X":
                n_pins = 10
                if not is_last_frame:
                    throw_mults[throw_index+1] += 1
                    throw_mults[throw_index+2] += 1
            elif char == "-":
                n_pins = 0
            else:
                n_pins = int(char)
            throws.append(n_pins)

    return sum(n_pins * throw_mults[idx] for idx, n_pins in enumerate(throws))
