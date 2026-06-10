# Basic Web Scraper Program


import requests

from bs4 import BeautifulSoup



try:


    # Website URL

    url = "https://www.bbc.com/news"



    # Send request to website

    response = requests.get(url)



    # Convert HTML data

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )



    print("----------------------")
    print(" Latest News Headlines")
    print("----------------------")



    # Extract headings

    headlines = soup.find_all(
        "h2"
    )



    count = 1


    for headline in headlines:


        text = headline.get_text().strip()


        if text:


            print(
                count,
                ".",
                text
            )


            count = count + 1



except Exception as e:


    print(
        "Error occurred:",
        e
    )
