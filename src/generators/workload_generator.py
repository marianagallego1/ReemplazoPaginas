import random


#-------> SECUENCIAS ALEATORIAS
def generate_random_sequence(length, max_page):

    return [
        random.randint(1, max_page)
        for _ in range(length)
    ]


#-------> SECUENCIAS CON LOCALIDAD TEMPORAL
def generate_temporal_locality_sequence(length, max_page):

    hot_pages = random.sample(
        range(1, max_page + 1),
        k=max(2, max_page // 5)
    )

    sequence = []

    for _ in range(length):

        if random.random() < 0.8:

            sequence.append(
                random.choice(hot_pages)
            )

        else:

            sequence.append(
                random.randint(1, max_page)
            )

    return sequence


#-------> SECUENCIAS CON LOCALIDAD ESPACIAL
def generate_spatial_locality_sequence(length, max_page):

    sequence = []

    current_page = random.randint(
        1,
        max_page
    )

    for _ in range(length):

        sequence.append(current_page)

        if random.random() < 0.8:

            move = random.choice(
                [-1, 0, 1]
            )

            current_page += move

            current_page = max(
                1,
                min(max_page, current_page)
            )

        else:

            current_page = random.randint(
                1,
                max_page
            )

    return sequence


#-------> SECUENCIAS MIXTAS
def generate_mixed_sequence(length, max_page):

    sequence = []

    current_page = random.randint(
        1,
        max_page
    )

    hot_pages = random.sample(
        range(1, max_page + 1),
        k=max(2, max_page // 5)
    )

    for _ in range(length):

        behavior = random.random()

        # Localidad temporal
        if behavior < 0.4:

            page = random.choice(hot_pages)

        # Localidad espacial
        elif behavior < 0.7:

            move = random.choice(
                [-1, 0, 1]
            )

            current_page += move

            current_page = max(
                1,
                min(max_page, current_page)
            )

            page = current_page

        # Aleatorio
        else:

            page = random.randint(
                1,
                max_page
            )

        sequence.append(page)

    return sequence