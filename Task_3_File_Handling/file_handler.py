# Basic File Handling Program


try:

    # Open and read file

    file = open(
        "sample.txt",
        "r"
    )

    data = file.read()

    file.close()


    print("----- Original File Data -----")

    print(data)



    old_word = input(
        "\nEnter word you want to replace: "
    )


    new_word = input(
        "Enter new word: "
    )



    updated_data = data.replace(
        old_word,
        new_word
    )


    file = open(
        "sample.txt",
        "w"
    )


    file.write(
        updated_data
    )


    file.close()



    print(
        "\nFile Updated Successfully!"
    )


    print(
        "\n----- Updated Data -----"
    )


    print(
        updated_data
    )


except FileNotFoundError:


    print(
        "Error: File not found"
    )


except Exception as e:


    print(
        "Something went wrong:",
        e
    )
