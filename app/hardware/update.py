import requests
import time

# The URL you want to make a GET request to
url = 'http://192.168.0.190:5000/update'

while True:
    try:
        # Make a GET request to the URL
        response = requests.get(url)
        
        # Check if the request was successful
        if response.status_code == 200:
            # Print the response text
            print(response.text)
        else:
            print(f"Failed to fetch data, status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    # Wait for 3 seconds before making the next request
    time.sleep(3)