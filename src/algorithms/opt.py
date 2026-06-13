def opt(reference_string, frames):

    memory = []

    references = len(reference_string)

    page_faults = 0

    for i, page in enumerate(reference_string):

        if page in memory:
            continue

        page_faults += 1

        if len(memory) < frames:

            memory.append(page)

        else:

            future_uses = []

            for mem_page in memory:

                try:

                    next_use = reference_string[i + 1:].index(mem_page)

                except ValueError:

                    next_use = float('inf')

                future_uses.append(next_use)

            victim_index = future_uses.index(max(future_uses))

            memory[victim_index] = page

    fault_rate = page_faults / references

    return {
        "algorithm": "OPT",
        "frames": frames,
        "references": references,
        "page_faults": page_faults,
        "fault_rate": fault_rate
    }