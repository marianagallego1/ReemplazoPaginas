def lru(reference_string, frames):

    memory = []

    references = len(reference_string)

    page_faults = 0

    for page in reference_string:

        if page in memory:

            memory.remove(page)

            memory.append(page)

            continue

        page_faults += 1

        if len(memory) < frames:

            memory.append(page)

        else:

            memory.pop(0)

            memory.append(page)

    fault_rate = page_faults / references

    return {
        "algorithm": "LRU",
        "frames": frames,
        "references": references,
        "page_faults": page_faults,
        "fault_rate": fault_rate
    }