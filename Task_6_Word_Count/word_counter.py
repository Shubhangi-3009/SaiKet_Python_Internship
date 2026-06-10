# Word Count Tool


try:


    file = open(
        "sample_text.txt",
        "r"
    )


    data = file.read()


    file.close()



    # Count characters

    characters = len(data)



    # Count words

    words = data.split()


    word_count = len(words)



    # Count lines

    lines = data.split("\n")


    line_count = len(lines)



    # Word frequency

    frequency = {}



    for word in words:


        word = word.lower()


        if word in frequency:


            frequency[word] += 1


        else:


            frequency[word] = 1



    print("-----------------------")

    print(" WORD COUNT ANALYSIS ")

    print("-----------------------")



    print(
        "Total Lines:",
        line_count
    )


    print(
        "Total Words:",
        word_count
    )


    print(
        "Total Characters:",
        characters
    )



    print(
        "\nWord Frequency:"
    )



    for word,count in frequency.items():


        print(
            word,
            ":",
            count
        )



except FileNotFoundError:


    print(
        "File not found"
    )



except Exception as e:


    print(
        "Error:",
        e
    )
