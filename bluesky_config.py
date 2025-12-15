#!/usr/bin/env python
# Bluesky Booster Bot Configuration
# bluesky_config.py

class auth:
	# Your Bluesky handle (e.g., 'username.bsky.social')
	handle = 'your-handle.bsky.social'

	# App password (NOT your main password!)
	# Generate at: https://bsky.app/settings/app-passwords
	app_password = 'xxxx-xxxx-xxxx-xxxx'

class settings:
	# Keywords/hashtags to search for and use in boost posts
	# These are popular on Bluesky for mutual follows and engagement
	keywords = [
		'followback',
		'mutuals',
		'bskyfollow',
		'followme',
		'newhere',
		'introduction',
		'introductions',
		'bluesky',
		'bsky',
		'newonbsky',
		'followfriday',
		'ff',
		'community',
		'connect'
	]

	# Hashtags to search for popular posts to repost
	# Add topics you're interested in - these are generic examples
	# Customize this list based on your interests and niche
	repost_keywords = [
		'art',
		'photography',
		'tech',
		'coding',
		'music',
		'books',
		'gaming',
		'fitness',
		'food',
		'travel',
		'nature',
		'science',
		'news',
		'community'
	]

	# SPAM PREVENTION SETTINGS
	# ========================

	# Enable/disable follow-for-follow boost posts
	# Set to False if these posts are getting flagged as spam
	# RECOMMENDED: Start with False and enable cautiously
	enable_boost_posts = False

	# Enable/disable direct messages to new followers
	# RECOMMENDED: Keep False - unsolicited DMs often trigger spam flags
	send_messages = False

	# Message to send (if enabled)
	# Keep it personal and avoid promotional language
	message = 'Thanks for the follow!'

	# RATE LIMITING (implement these in your main bot script)
	# =======================================================
	# Recommended values to avoid spam detection:
	# - Max follows per hour: 10-15
	# - Max reposts per hour: 5-10
	# - Max posts per hour: 3-5
	# - Wait time between actions: 60-120 seconds
	# - Daily follow limit: 50-100
	# - Daily repost limit: 20-30
