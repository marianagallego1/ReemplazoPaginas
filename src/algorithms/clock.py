def clock(reference_string, frames):

    memory = []

    references = len(reference_string)

    reference_bits = []

    pointer = 0

    page_faults = 0

    for page in reference_string:

        if page in memory:

            index = memory.index(page)

            reference_bits[index] = 1

            continue

        page_faults += 1

        if len(memory) < frames:

            memory.append(page)

            reference_bits.append(1)

        else:

            while True:

                if reference_bits[pointer] == 0:

                    memory[pointer] = page

                    reference_bits[pointer] = 1

                    pointer = (pointer + 1) % frames

                    break

                reference_bits[pointer] = 0

                pointer = (pointer + 1) % frames

    fault_rate = page_faults / references

    return {
        "algorithm": "Clock",
        "frames": frames,
        "references": references,
        "page_faults": page_faults,
        "fault_rate": fault_rate
    }