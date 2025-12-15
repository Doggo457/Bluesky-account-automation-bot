#!/usr/bin/env python
# Booster Twitter Bot - Developed by acidvegas in Python (https://acid.vegas/booster)
# config.py

class api:
	# Get your Twitter API credentials from: https://developer.twitter.com/en/portal/dashboard
	# You'll need to create a Twitter Developer account and app
	consumer_key        = 'YOUR_CONSUMER_KEY_HERE'
	consumer_secret     = 'YOUR_CONSUMER_SECRET_HERE'
	access_token        = 'YOUR_ACCESS_TOKEN_HERE'
	access_token_secret = 'YOUR_ACCESS_TOKEN_SECRET_HERE'

class throttle:
	# Time delays (in seconds) between actions to avoid rate limiting and spam detection
	# Adjust these based on Twitter's current rate limits
	favorite = 75   # Wait 75 seconds between favoriting tweets
	follow   = 75   # Wait 75 seconds between follows
	message  = 750  # Wait 750 seconds (12.5 min) between DMs
	tweet    = 750  # Wait 750 seconds (12.5 min) between tweets
	unfollow = 75   # Wait 75 seconds between unfollows

class settings:
	# Keywords/hashtags to search for mutual follows and engagement
	# Customize this list based on your niche and target audience
	keywords = [
		'500aday',
		'autofollow',
		'autofollowback',
		'f4f',
		'follow',
		'follow4follow',
		'followback',
		'followtrain',
		'instantfollow',
		'instantfollowback',
		'teamfollowback',
		'wefollowback'
	]

	# Direct message to send to new followers
	# Set to None to disable sending messages (recommended to avoid spam flags)
	# Keep it short, genuine, and non-promotional
	message = 'Thank you for following me'

	# Where On Earth ID for location-based trending topics
	# Find your WOEID at: http://www.woeidlookup.com/
	# Default: 23424975 (United Kingdom)
	# Common WOEIDs:
	#   - 1 (Worldwide)
	#   - 23424977 (United States)
	#   - 23424975 (United Kingdom)
	#   - 23424829 (Germany)
	#   - 23424819 (France)
	woeid = 1  # Worldwide
