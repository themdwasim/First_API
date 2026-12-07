import requests
# Technology category fact endpoint
url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
#Function to fetch and display a random technology-related fact
def get_ramdom_technology_fact():
    response = requests.get(url)
    if response.status_code == 200:
        fact_date = response.json()
        print(f"Did you know?  {fact_date[ 'text']}")
    else:
        print("Failed to fetch fact")

#Main loop to interact with the user
while True:
    user_input = input("Press Enter to get a random technology fact or type 'q' to quit...")
    if user_input.lower() == 'q':
        break
    get_ramdom_technology_fact()