# Currency Converter Application


import requests


try:


    print("--------------------------")
    print(" Currency Converter")
    print("--------------------------")


    amount = float(
        input(
            "Enter Amount: "
        )
    )


    from_currency = input(
        "Convert From Currency (USD, INR, EUR): "
    ).upper()


    to_currency = input(
        "Convert To Currency (USD, INR, EUR): "
    ).upper()



    # API URL

    url = (
        "https://open.er-api.com/v6/latest/"
        + from_currency
    )


    response = requests.get(url)


    data = response.json()



    if data["result"] == "success":


        rate = data["rates"][to_currency]


        converted_amount = amount * rate



        print("--------------------------")


        print(
            amount,
            from_currency,
            "=",
            round(converted_amount,2),
            to_currency
        )


        print("--------------------------")


    else:


        print(
            "Currency conversion failed"
        )



except KeyError:


    print(
        "Invalid Currency Code Entered"
    )


except ValueError:


    print(
        "Please enter valid amount"
    )



except Exception as e:


    print(
        "Error:",
        e
    )
