
# Import the requests library to make HTTP requests
import requests

try:
    # Send a GET request to httpbin.org to get your public IP
    response = requests.get('https://httpbin.org/ip', timeout=5)
    # Raise an exception if the HTTP request returned an unsuccessful status code
    response.raise_for_status()
    # Parse the response as JSON
    data = response.json()
    # Extract the 'origin' field which contains the IP address
    origin = data.get('origin')
    if origin:
        # Print the IP address if found
        print(f'Your IP is {origin}')
    else:
        # Print a message if the IP address is not found in the response
        print('IP not found in response:', data)
except requests.exceptions.RequestException as e:
    # Handle network-related errors (connection, timeout, HTTP errors)
    print('Network error:', e)
except ValueError as e:
    # Handle errors in JSON decoding
    print('Invalid JSON:', e)
