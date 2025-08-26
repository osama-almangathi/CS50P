import requests
import json
import sys


def main():
	try:
		response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json").json()
		rate = response["bpi"]["USD"]["rate_float"]
		try:
		    if len(sys.argv) == 2:
		    	n = float(sys.argv[1])
		    	result = n * rate
		    	print(f"${result:,.4f}")
		    else:
		    	sys.exit("Missing command-line argument")
		except ValueError:
			sys.exit("Command-line argument is not a number")
	except requests.RequestException:
	    ...

main()