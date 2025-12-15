# Bluesky Booster Bot

A follower growth automation bot for Bluesky Social, adapted from the original Twitter Booster Bot.

## Features

- **Auto-posting boost messages** - Posts periodic "follow for follow" messages with hashtags
- **Auto-follow back** - Automatically follows back anyone who follows you
- **Auto-like timeline posts** - Randomly likes posts from your timeline
- **Keyword search & follow** - Searches for posts with specific hashtags and follows/likes them
- **Unfollow non-followers** - Can unfollow users who don't follow you back (use with caution)

## Installation

1. Install the required Python library:
```bash
pip install atproto
```

2. Create a Bluesky account at https://bsky.app

3. Generate an App Password:
   - Go to https://bsky.app/settings/app-passwords
   - Click "Add App Password"
   - Give it a name (e.g., "Booster Bot")
   - Copy the generated password (you won't see it again!)

4. Edit `bluesky_config.py`:
   - Replace `YOUR_HANDLE.bsky.social` with your actual handle
   - Replace `YOUR_APP_PASSWORD_HERE` with the app password you just generated

## Configuration

Edit `bluesky_config.py` to customize:

- **handle** - Your Bluesky handle (e.g., 'myname.bsky.social')
- **app_password** - Your app password (NOT your main password!)
- **keywords** - List of hashtags to search for and use in boost posts

## Usage

Run the bot:
```bash
python bluesky_booster.py
```

The bot will:
1. Log in and display your account stats
2. Start multiple loops in parallel:
   - **Boost loop**: Posts a boost message every 5 minutes
   - **Favorite loop**: Checks timeline and likes posts every 15 minutes
   - **Follow loop**: Follows back new followers every 15 minutes
   - **Search loop**: Searches hashtags and interacts every 20 minutes

Press `Ctrl+C` to stop the bot.

## Features Breakdown

### loop_boost
- Posts "Follow for follow!" messages with random hashtags every 5 minutes
- Automatically deletes the previous boost post before creating a new one
- Prevents timeline spam

### loop_favorite
- Checks your timeline every 15 minutes
- Randomly likes posts (20% chance per post)
- Only likes posts you haven't liked before
- Helps increase engagement

### loop_follow
- Checks for new followers every 15 minutes
- Automatically follows back anyone who follows you
- Includes delays to avoid rate limits

### loop_search
- Searches for posts with your configured keywords every 20 minutes
- Likes and follows users posting those hashtags
- Helps you find and connect with like-minded users
- Includes longer delays to be respectful of the API

### loop_unfollow (optional, not auto-started)
- Can be called manually to unfollow users who don't follow you back
- Use cautiously - aggressive unfollowing can hurt your reputation

## Important Notes

### Rate Limits
- Bluesky has rate limits to prevent spam
- The bot includes delays between actions
- If you get rate limited, the bot will log errors but keep running

### Best Practices
- Don't run multiple instances of the bot simultaneously
- Be respectful of the community
- Don't spam or harass users
- Consider the keywords you use - avoid controversial topics

### Security
- NEVER share your app password
- Use an app password, not your main account password
- App passwords can be revoked at any time from settings


## Troubleshooting

### "Failed to import the atproto library"
Install it with: `pip install atproto`

### "Failed to login to Bluesky"
- Check your handle is correct (include .bsky.social)
- Make sure you're using an app password, not your main password
- Generate a new app password if needed

### Rate limit errors
- The bot includes delays, but you can increase them if needed
- Edit the `time.sleep()` values in the code to wait longer between actions

### No activity
- Check your keywords are relevant to the Bluesky community
- Make sure your account is public
- Engage manually first to bootstrap your network

## Customization

You can customize the bot by editing `bluesky_booster.py`:

- Adjust timing delays in `time.sleep()` calls
- Change like probability (currently 20%) in `loop_favorite`
- Modify boost post text in `loop_boost`
- Add more features using the atproto library

## Credits

- inspired by Twitter bot by acidvegas
- Adapted for Bluesky/AT Protocol
- Uses the official atproto Python library

## License

Use responsibly and follow Bluesky's Terms of Service.
