---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: captapi-com Agentic Access
  operation_count: 190
  slug: captapi-com-agentic-access
  summary_line: 190 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Credit balance, plan limits and recent usage for the calling key.
  name: captapi-com Account API
  phrasing_intents:
  - id: account_balance
    intent: Check my credit balance and plan
    question: How many credits do I have left on my Captapi plan?
  - id: account_request_history
    intent: Review my recent API requests
    question: Which requests did my key make recently?
  - id: account_daily_usage
    intent: See my daily credit usage
    question: How many credits have I used each day?
  - id: account_most_used_routes
    intent: See which routes I call most
    question: Which Captapi routes does my key call most?
  - id: get_usage
    intent: Check my credit balance and recent requests
    question: What is my current credit balance and which requests used credits?
  - id: get_limits
    intent: See my plan quotas and rate limit
    question: What is my monthly quota and per-minute rate limit?
  phrasing_ops: 6
  slug: captapi-com-account-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Amazon Shop.
  name: captapi-com Amazon Shop API
  phrasing_intents:
  - id: amazon_shop_page
    intent: List a seller's storefront products
    question: How do I scrape every product a third-party seller has on Amazon?
  phrasing_ops: 1
  slug: captapi-com-amazon-shop-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Run several endpoint calls in one request.
  name: captapi-com Batch API
  phrasing_intents:
  - id: run_batch
    intent: Run up to 20 endpoint calls in one request
    question: How do I run up to 20 Captapi calls in a single request?
  phrasing_ops: 1
  slug: captapi-com-batch-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Bluesky.
  name: captapi-com Bluesky API
  phrasing_intents:
  - id: bluesky_profile
    intent: Get a Bluesky profile
    question: How do I get a Bluesky handle's profile, bio and counts?
  - id: bluesky_user_posts
    intent: Get a Bluesky user's posts
    question: How do I pull a Bluesky user's public posts and reposts?
  - id: bluesky_post_details
    intent: Get a Bluesky post and its thread
    question: How do I read a Bluesky post with all its replies?
  phrasing_ops: 3
  slug: captapi-com-bluesky-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Facebook Ad Library.
  name: captapi-com Facebook Ad Library API
  phrasing_intents:
  - id: facebook_ad_library_search
    intent: Search Meta Ad Library for ads
    question: Which ads are my competitors running right now?
  - id: facebook_ad_library_company_ads
    intent: List a company's ads from Ad Library
    question: What ads is a particular company currently running?
  - id: facebook_ad_library_search_companies
    intent: Find companies in Meta Ad Library
    question: Which Meta Ad Library pages belong to a brand?
  - id: facebook_ad_library_ad_details
    intent: Get one ad's details from Ad Library
    question: What creative and delivery breakdown does a single ad have?
  - id: facebook_ad_library_ad_transcript
    intent: Get an ad's written copy
    question: What headline, body and CTA does a Meta ad contain?
  phrasing_ops: 5
  slug: captapi-com-facebook-ad-library-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Facebook.
  name: captapi-com Facebook API
  phrasing_intents:
  - id: facebook_details
    intent: Get details of a Facebook post or Reel
    question: How many likes and comments does a Facebook post have?
  - id: facebook_summarize
    intent: Summarize a Facebook video with AI
    question: Can I get an AI summary of a Facebook video?
  - id: facebook_comments
    intent: Get comments on a Facebook post
    question: How do I fetch the top-level comments on a Facebook post?
  - id: facebook_page_details
    intent: Get a Facebook page's profile and metrics
    question: How many likes and followers does a Facebook page have?
  - id: facebook_profile_posts
    intent: List a page's latest posts and Reels
    question: What are the latest posts from a Facebook page?
  - id: facebook_profile_reels
    intent: List a page's latest Reels
    question: What are the newest Reels from a Facebook page?
  - id: facebook_group_posts
    intent: List a public group's newest posts
    question: How do I get the newest posts from a public Facebook group?
  - id: facebook_comment_replies
    intent: Get replies to a Facebook comment
    question: How do I read the replies under a Facebook comment?
  phrasing_ops: 9
  slug: captapi-com-facebook-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Facebook Events.
  name: captapi-com Facebook Events API
  phrasing_intents:
  - id: facebook_event_search
    intent: Search public Facebook events by topic and location
    question: What comedy events are happening in London this weekend?
  - id: facebook_event_details
    intent: Get details of one Facebook event
    question: How do I get the start time, venue and host of a Facebook event?
  - id: facebook_profile_events
    intent: List a Facebook Page's events
    question: Which events has a Facebook Page posted?
  phrasing_ops: 3
  slug: captapi-com-facebook-events-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Facebook Marketplace.
  name: captapi-com Facebook Marketplace API
  phrasing_intents:
  - id: facebook_marketplace_search
    intent: Search Facebook Marketplace by keyword
    question: How do I find used furniture for sale in a city on Facebook Marketplace?
  - id: facebook_marketplace_location_search
    intent: Resolve a city name to Marketplace hubs
    question: Which Facebook Marketplace hub ID and coordinates match a city name like Austin?
  - id: facebook_marketplace_item
    intent: Get a Marketplace listing by URL
    question: How do I scrape a single Facebook Marketplace listing into clean JSON?
  phrasing_ops: 3
  slug: captapi-com-facebook-marketplace-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from GitHub.
  name: captapi-com GitHub API
  phrasing_intents:
  - id: github_user
    intent: Get a GitHub user's public profile
    question: What is a GitHub user's public profile, including followers and email?
  - id: github_repositories
    intent: List a GitHub user's repositories
    question: Which repositories does a GitHub user own or contribute to?
  - id: github_pull_requests
    intent: List pull requests in a GitHub repository
    question: What pull requests have been opened or merged in a repository?
  - id: github_activity
    intent: Get recent public activity for a GitHub user
    question: What has a GitHub user been doing recently on public repositories?
  - id: github_followers
    intent: List who a GitHub user follows
    question: Who is a GitHub user following?
  - id: github_following
    intent: List who follows a GitHub user
    question: Who follows a GitHub user on the platform?
  - id: github_contributions
    intent: Get a GitHub user's contribution calendar
    question: How many contributions has a GitHub user made in the last year?
  - id: github_repository
    intent: Get a GitHub repository's details
    question: How many stars and forks does a GitHub repository have?
  phrasing_ops: 10
  slug: captapi-com-github-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Google Ad Library.
  name: captapi-com Google Ad Library API
  phrasing_intents:
  - id: google_ad_library_company_ads
    intent: List a company's public ads
    question: Which ads has a company like Nike run on Google?
  - id: google_ad_library_ad_details
    intent: Get one ad's details
    question: What does a single Google ad look like?
  - id: google_ad_library_advertiser_search
    intent: Find a company in Google's ad library
    question: Which advertiser IDs match a brand name?
  phrasing_ops: 3
  slug: captapi-com-google-ad-library-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Google Maps.
  name: captapi-com Google Maps API
  phrasing_intents:
  - id: google_maps_business_search
    intent: Search local businesses on Google Maps
    question: How do I find plumbers near a location using Google Maps?
  phrasing_ops: 1
  slug: captapi-com-google-maps-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Stored metric time series for tracked profiles and posts.
  name: captapi-com History API
  phrasing_intents:
  - id: metric_history
    intent: Get follower and view counts over time
    question: How has a profile's follower count changed over time?
  phrasing_ops: 1
  slug: captapi-com-history-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Instagram.
  name: captapi-com Instagram API
  phrasing_intents:
  - id: instagram_transcript
    intent: Transcribe an Instagram Reel's speech
    question: Can I turn an Instagram Reel's spoken words into a clean text transcript?
  - id: instagram_summarize
    intent: Summarize an Instagram Reel
    question: Can I get a short summary of an Instagram Reel without watching it?
  - id: instagram_details
    intent: Get an Instagram post or Reel's details
    question: Can I get the caption, likes and comments of an Instagram post or Reel?
  - id: instagram_comments
    intent: List comments on an Instagram post or Reel
    question: Can I read the comments on an Instagram post?
  - id: instagram_channel_details
    intent: Get Instagram profile stats
    question: Can I get the follower count and bio of an Instagram profile?
  - id: instagram_channel_posts
    intent: List recent posts from an Instagram profile
    question: Can I get the latest posts from a public Instagram profile?
  - id: instagram_channel_reels
    intent: List recent Reels from an Instagram profile
    question: Can I get only the Reels a profile has posted?
  - id: instagram_reels_search
    intent: Search trending Reels by hashtag
    question: Can I find trending Reels for a hashtag?
  phrasing_ops: 17
  slug: captapi-com-instagram-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Kick.
  name: captapi-com Kick API
  phrasing_intents:
  - id: kick_clip
    intent: Get a Kick clip or recent clips
    question: How do I get the video and creator of a Kick clip?
  phrasing_ops: 1
  slug: captapi-com-kick-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Komi.
  name: captapi-com Komi API
  phrasing_intents:
  - id: komi_page
    intent: Get a Komi link-in-bio page
    question: How do I get a Komi link-in-bio page as clean JSON?
  phrasing_ops: 1
  slug: captapi-com-komi-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Kwai.
  name: captapi-com Kwai API
  phrasing_intents:
  - id: kwai_profile
    intent: Get a Kwai profile as structured JSON
    question: How do I get a Kwai creator's display name, bio and follower count?
  - id: kwai_user_posts
    intent: List a Kwai creator's public posts
    question: How do I pull a Kwai creator's public videos with captions and engagement?
  - id: kwai_post
    intent: Get one Kwai video post
    question: How do I get the caption and transcript of a single Kwai video?
  phrasing_ops: 3
  slug: captapi-com-kwai-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Linkbio.
  name: captapi-com Linkbio API
  phrasing_intents:
  - id: linkbio_page
    intent: Get a lnk.bio page as JSON
    question: How do I turn an lnk.bio link into clean JSON?
  phrasing_ops: 1
  slug: captapi-com-linkbio-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from LinkedIn Ad Library.
  name: captapi-com LinkedIn Ad Library API
  phrasing_intents:
  - id: linkedin_ad_library_search_ads
    intent: Search ads in the LinkedIn Ad Library
    question: Which political ads are running in the US right now?
  - id: linkedin_ad_library_ad_details
    intent: Get one ad's details from the Ad Library
    question: What does a specific LinkedIn ad say and who ran it?
  phrasing_ops: 2
  slug: captapi-com-linkedin-ad-library-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Linkme.
  name: captapi-com Linkme API
  phrasing_intents:
  - id: linkme_profile
    intent: Get a Linkme profile
    question: How do I get the public profile from a link.me URL?
  phrasing_ops: 1
  slug: captapi-com-linkme-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Linktree.
  name: captapi-com Linktree API
  phrasing_intents:
  - id: linktree_page
    intent: Get a Linktree creator page
    question: How do I get a Linktree profile's links and social accounts as JSON?
  phrasing_ops: 1
  slug: captapi-com-linktree-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Scheduled re-runs of an endpoint that POST new items to your webhook.
  name: captapi-com Monitors API
  phrasing_intents:
  - id: list_monitors
    intent: List my data monitors
    question: Which data monitors are set up on my account?
  - id: create_monitor
    intent: Create a monitor that posts new items to a webhook
    question: How do I get new items from an endpoint posted to my webhook automatically?
  - id: get_monitor
    intent: Get a monitor with its webhook secret
    question: Where do I find the HMAC secret my monitor uses?
  - id: update_monitor
    intent: Update a monitor
    question: Can I change a monitor's interval or webhook URL?
  - id: delete_monitor
    intent: Delete a monitor
    question: How do I stop a monitor from polling?
  - id: test_monitor
    intent: Send a test payload to a monitor's webhook
    question: How do I check that my webhook receives signed monitor payloads?
  phrasing_ops: 6
  slug: captapi-com-monitors-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Pillar.
  name: captapi-com Pillar API
  phrasing_intents:
  - id: pillar_page
    intent: Get a Pillar link-in-bio page
    question: How do I turn a Pillar bio link into clean JSON?
  phrasing_ops: 1
  slug: captapi-com-pillar-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Pinterest.
  name: captapi-com Pinterest API
  phrasing_intents:
  - id: pinterest_pin_details
    intent: Get details of a Pinterest pin
    question: How do I get the title, description and link of a Pinterest pin from its URL?
  - id: pinterest_user_pins
    intent: List public pins from a Pinterest profile
    question: How do I pull all the public pins from a Pinterest profile?
  - id: pinterest_search
    intent: Search public Pinterest pins by keyword
    question: How do I search public Pinterest pins for a keyword as a logged-out visitor?
  - id: pinterest_board
    intent: List the pins on a Pinterest board
    question: How do I get the pins on a Pinterest board along with their saves?
  - id: pinterest_user_boards
    intent: List public boards on a Pinterest profile
    question: How do I list the public boards of a Pinterest profile?
  phrasing_ops: 5
  slug: captapi-com-pinterest-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Reddit.
  name: captapi-com Reddit API
  phrasing_intents:
  - id: reddit_subreddit_posts
    intent: List posts from a subreddit
    question: How do I get the latest posts from r/technology?
  - id: reddit_post_details
    intent: Get a Reddit post and its comments
    question: How do I pull the full text of a Reddit post and its comment count?
  - id: reddit_post_comments
    intent: Get the top-level comments of a post
    question: How do I get the top-level comments of a Reddit post as a flat list?
  - id: reddit_post_transcript
    intent: Get the written text of a post and its top comments
    question: How do I get just the written text of a Reddit post and its top comments?
  - id: reddit_search
    intent: Search Reddit posts site-wide
    question: How do I search Reddit for a keyword across the whole site?
  - id: reddit_subreddit_details
    intent: Get a subreddit's card details
    question: How many weekly visitors and contributions does a subreddit have?
  - id: reddit_subreddit_search
    intent: Search posts inside one subreddit
    question: How do I search only the posts in one subreddit for a keyword?
  phrasing_ops: 7
  slug: captapi-com-reddit-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Rumble.
  name: captapi-com Rumble API
  phrasing_intents:
  - id: rumble_video_details
    intent: Get Rumble video metadata
    question: How many likes and comments does a Rumble video have?
  - id: rumble_video_transcript
    intent: Get Rumble video captions as text
    question: Can I get the full caption text of a Rumble video in a given language?
  - id: rumble_channel_videos
    intent: List a Rumble channel's videos
    question: What videos has a Rumble channel uploaded?
  - id: rumble_search
    intent: Search Rumble videos by keyword
    question: Which Rumble videos match a keyword search?
  - id: rumble_comments
    intent: Get top-level comments on a Rumble video
    question: What are the top comments on a Rumble video?
  phrasing_ops: 5
  slug: captapi-com-rumble-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Snapchat.
  name: captapi-com Snapchat API
  phrasing_intents:
  - id: snapchat_user_profile
    intent: Get a Snapchat user's public profile
    question: Can I get a Snapchat user's bio, followers and verified badge as clean JSON?
  phrasing_ops: 1
  slug: captapi-com-snapchat-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from SoundCloud.
  name: captapi-com Sound Cloud API
  phrasing_intents:
  - id: soundcloud_artist
    intent: Get a SoundCloud artist profile
    question: How do I get a SoundCloud artist's handle, name and subscription tier?
  - id: soundcloud_artist_tracks
    intent: List a SoundCloud artist's tracks
    question: How do I list every track by a SoundCloud artist?
  - id: soundcloud_track
    intent: Get a SoundCloud track
    question: How do I get the plays, likes and license of a SoundCloud track?
  phrasing_ops: 3
  slug: captapi-com-soundcloud-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Spotify.
  name: captapi-com Spotify API
  phrasing_intents:
  - id: spotify_artist
    intent: Get a Spotify artist profile
    question: How many monthly listeners does a Spotify artist have?
  - id: spotify_track
    intent: Get a Spotify track's play count and details
    question: How many times has a Spotify track been played?
  - id: spotify_album
    intent: Get a Spotify album and its tracks
    question: How many tracks are on a Spotify album?
  - id: spotify_search
    intent: Search Spotify for tracks, albums or artists
    question: Can I search Spotify for a track by name?
  - id: spotify_podcast
    intent: Get a Spotify podcast show profile
    question: Who publishes a Spotify podcast and what topics does it cover?
  - id: spotify_podcast_episodes
    intent: List a podcast's episodes
    question: Can I get the episode preview and release date for a podcast?
  phrasing_ops: 6
  slug: captapi-com-spotify-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Live API health per platform.
  name: captapi-com Status API
  phrasing_intents:
  - id: api_status
    intent: Check platform health
    question: Is Captapi's platform up right now?
  phrasing_ops: 1
  slug: captapi-com-status-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Threads.
  name: captapi-com Threads API
  phrasing_intents:
  - id: threads_profile
    intent: Get a Threads profile
    question: What is a Threads user's bio, followers and verified status?
  - id: threads_user_posts
    intent: Get recent posts from a Threads profile
    question: How many views and likes has a Threads profile's recent posts got?
  - id: threads_post_details
    intent: Get a Threads post with its comments
    question: How many views and replies does a specific Threads post have?
  - id: threads_search
    intent: Search public Threads posts by keyword
    question: Which public Threads posts mention a given keyword?
  - id: threads_search_users
    intent: Find Threads creators by keyword
    question: Who are the Threads creators behind posts about a keyword?
  phrasing_ops: 5
  slug: captapi-com-threads-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from TikTok Ad Library.
  name: captapi-com TikTok Ad Library API
  phrasing_intents:
  - id: tiktok_ad_library_search
    intent: Search the TikTok Commercial Content Library
    question: How do I find TikTok ads that mention a keyword in the Commercial Content Library?
  - id: tiktok_ad_library_top_ads
    intent: Get the Creative Center top ads leaderboard
    question: Which ads are trending right now in the Creative Center leaderboard?
  - id: tiktok_ad_library_ad_details
    intent: Get one ad from the Commercial Content Library
    question: How do I get the first and last shown dates for a single ad?
  phrasing_ops: 3
  slug: captapi-com-tiktok-ad-library-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from TikTok.
  name: captapi-com Tik Tok API
  phrasing_intents:
  - id: tiktok_transcript
    intent: Extract a TikTok video's transcript
    question: Can I get a timestamped transcript of a TikTok video?
  - id: tiktok_summarize
    intent: Summarize a TikTok video
    question: Can I get an AI summary of a TikTok video?
  - id: tiktok_video_details
    intent: Get details of a TikTok video
    question: How many views, likes and comments does a TikTok video have?
  - id: tiktok_comments
    intent: Get comments on a TikTok video
    question: What are the comments on a TikTok video?
  - id: tiktok_channel_details
    intent: Resolve a TikTok handle to id and profile
    question: How do I turn a TikTok @handle into a secUid and follower count?
  - id: tiktok_profile_region
    intent: Estimate a TikTok profile's region and language
    question: Where is a TikTok creator likely based and what language do they use?
  - id: tiktok_audience_demographics
    intent: Get a TikTok creator's audience geography
    question: What countries and languages make up a TikTok creator's audience?
  - id: tiktok_search_suggestions
    intent: Get TikTok search suggestions for a keyword
    question: What does TikTok suggest when I type a keyword into its search bar?
  phrasing_ops: 23
  slug: captapi-com-tiktok-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from TikTok Shop.
  name: captapi-com TikTok Shop API
  phrasing_intents:
  - id: tiktok_shop_search
    intent: Search TikTok Shop products by keyword
    question: How do I find products on TikTok Shop by keyword?
  - id: tiktok_shop_products
    intent: Get a store's TikTok Shop catalog
    question: How do I pull a TikTok Shop store's public catalog?
  - id: tiktok_shop_product_details
    intent: Get the price and stock of a TikTok Shop product
    question: How do I get the price and sold count of a product on TikTok Shop?
  - id: tiktok_shop_product_reviews
    intent: Get customer reviews for a TikTok Shop product
    question: How do I read customer reviews for a product on TikTok Shop?
  - id: tiktok_shop_user_showcase
    intent: Get a creator's TikTok Shop showcase
    question: How do I see the products a TikTok creator is featuring in their shop?
  phrasing_ops: 5
  slug: captapi-com-tiktok-shop-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Twitch.
  name: captapi-com Twitch API
  phrasing_intents:
  - id: twitch_profile
    intent: Get a Twitch channel's profile
    question: Is a given Twitch streamer live right now?
  - id: twitch_user_videos
    intent: List a Twitch channel's VODs
    question: How do I list a streamer's VODs?
  - id: twitch_user_schedule
    intent: Get a Twitch channel's schedule
    question: When is a streamer scheduled to go live next?
  - id: twitch_clip
    intent: Get a Twitch clip
    question: How do I get the signed video URL for a Twitch clip?
  phrasing_ops: 4
  slug: captapi-com-twitch-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Twitter / X.
  name: captapi-com Twitter / X API
  phrasing_intents:
  - id: twitter_tweet_details
    intent: Get a tweet's details
    question: How many likes and retweets did a public tweet get?
  - id: twitter_transcript
    intent: Get a tweet as plain text
    question: Can I get just the text of a public tweet without the retweet wrapper?
  - id: twitter_profile
    intent: Get a Twitter profile
    question: What does a public Twitter profile look like with its bio and follower count?
  - id: twitter_user_tweets
    intent: Get a profile's most popular tweets
    question: Which of a profile's public posts are the most popular?
  - id: twitter_community
    intent: Get an X Community's metadata
    question: What are the rules and creation date of an X Community?
  - id: twitter_community_tweets
    intent: Get posts from an X Community
    question: What are the recent posts in an X Community?
  phrasing_ops: 6
  slug: captapi-com-twitter-x-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Endpoints that are not tied to one platform.
  name: captapi-com Utilities API
  phrasing_intents:
  - id: analytics_post
    intent: Get unified analytics for one social post
    question: How many views, likes and comments does a single post have across platforms?
  - id: analytics_compare
    intent: Compare analytics across several posts
    question: How do the views and engagement of several posts compare?
  - id: video_transcript
    intent: Transcribe an uploaded video or audio file
    question: Can I get a word-for-word transcript of an audio file?
  - id: video_summarize
    intent: Summarize an uploaded video or audio file
    question: Can I get both a transcript and a summary of a long video?
  phrasing_ops: 4
  slug: captapi-com-utilities-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from YouTube.
  name: captapi-com YouTube API
  phrasing_intents:
  - id: youtube_transcript
    intent: Get YouTube captions with timestamps
    question: How do I get the published captions from a YouTube video?
  - id: youtube_audio_transcript
    intent: Transcribe a YouTube video's audio
    question: Can I get speech-to-text for a YouTube video that has no captions?
  - id: youtube_summarize
    intent: Summarize a YouTube video from its captions
    question: Can I get an AI summary of a YouTube video from its captions?
  - id: youtube_video_details
    intent: Get YouTube video metadata and stats
    question: How many views and likes does a YouTube video have?
  - id: youtube_comments
    intent: Get comments on a YouTube video
    question: Can I pull the comments under a YouTube video?
  - id: youtube_channel_details
    intent: Get YouTube channel stats
    question: How many subscribers does a YouTube channel have?
  - id: youtube_search
    intent: Search YouTube videos
    question: Can I search YouTube for a keyword and sort by views?
  - id: youtube_channel_videos
    intent: List a YouTube channel's uploads
    question: What has a YouTube channel uploaded recently?
  phrasing_ops: 23
  slug: captapi-com-youtube-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from LinkedIn.
  name: captapi-com Linked In API
  phrasing_intents:
  - id: linkedin_profile
    intent: Get a public LinkedIn profile
    question: What headline and location does a public LinkedIn profile show?
  - id: linkedin_company
    intent: Get a public LinkedIn company page
    question: What specialties and employee count does a public company page show?
  - id: linkedin_post_details
    intent: Get a LinkedIn post's text and reactions
    question: How many likes and comments does a public LinkedIn post have?
  - id: linkedin_post_transcript
    intent: Get a LinkedIn post as a transcript
    question: Can I get a LinkedIn post broken into paragraphs with word counts?
  - id: linkedin_company_posts
    intent: List recent posts from a company page
    question: What are the most recent posts a public company page shows?
  - id: linkedin_search_posts
    intent: Search public LinkedIn posts
    question: Can I search public LinkedIn posts by keyword?
  phrasing_ops: 6
  slug: captapi-com-linked-in-api
- baseURL: https://api.captapi.com
  baseurl_source: declared
  description: Public data from Truth Social.
  name: captapi-com Truthsocial API
  phrasing_intents:
  - id: truth_social_profile
    intent: Get a Truth Social profile
    question: Is a Truth Social profile private or a bot?
  - id: truth_social_user_posts
    intent: Get recent Truth Social posts
    question: What has a Truth Social account posted recently?
  - id: truth_social_post
    intent: Get one Truth Social post
    question: What does a single Truth Social post say?
  phrasing_ops: 3
  slug: captapi-com-truthsocial-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/captapi-com/capabilities/captapi-com-capability-edges.yml
  title: captapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/captapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/captapi-com/agentic-access/captapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/captapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/captapi-com/rules/captapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/captapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/captapi-com/json-ld/captapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/captapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/captapi-com/vocabulary/captapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/captapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/captapi-com/data-model/captapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/captapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/captapi-com/errors/captapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/captapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/captapi-com/conformance/captapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/captapi-com/llms/captapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/captapi-com/well-known/captapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/captapi-com/hosts/captapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/captapi-com/vendors/captapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/captapi-com/packages/captapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/captapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://captapi.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://captapi.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@captapi/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://captapi.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://captapi.com/for/developers
- group: auth
  href: https://artifacts.apis.io/captapi-com/authentication/captapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/captapi-com/security/captapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/captapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captapi-com/security/captapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://captapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://captapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://captapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://captapi.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://captapi.com/status
- group: operate
  title: ''
  type: Changelog
  url: https://captapi.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://captapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://captapi.com/login
- group: commercial
  href: https://artifacts.apis.io/captapi-com/terms/captapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captapi-com/privacy/captapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captapi-com/eligibility/captapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captapi-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://captapi.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Captapi provides a unified API platform that aggregates social media video, post, comment, and engagement data across dozens of major platforms such as YouTube, TikTok, Instagram, Facebook, Twitter, Reddit, and more. Developers can retrieve transcripts, AI‑generated summaries, follower counts, and detailed metrics with a single request, enabling rapid integration of social insights into apps, dashboards, and services. The service offers free credits, tiered pricing, and extensive documentation for easy onboarding.
image: https://captapi.com/opengraph-image?ae7fc76d7b9dba07
json_schemas:
- name: BatchRequest
  property_count: 1
  slug: captapi-com-batch-request
- name: Body_video_summarize_v1_video_summarize_post
  property_count: 4
  slug: captapi-com-body-video-summarize-v1-video-summarize-post
- name: Body_video_transcript_v1_video_transcript_post
  property_count: 4
  slug: captapi-com-body-video-transcript-v1-video-transcript-post
- name: MonitorCreate
  property_count: 6
  slug: captapi-com-monitor-create
- name: MonitorUpdate
  property_count: 5
  slug: captapi-com-monitor-update
jsonld:
- class_count: 7
  name: Captapi Com Context
  property_count: 15
  slug: captapi-com-context
layout: provider
modified: '2026-10-30'
name: captapi-com
nav: Providers
network: true
overview: 'captapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Account API, Amazon Shop API, Batch API, and 36 more. Tagged areas include Company, Social Media, Data Aggregation, and Video.


  The captapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  captapi-com''s developer surface includes authentication, documentation, pricing, engineering blog, changelog, signup flow, and 27 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: captapi-com API Rules
  rule_count: 19
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 1
  slug: captapi-com-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/captapi-com/captapi-com-2026-11-03T123222.png
security:
- kind: authentication
  name: captapi-com Authentication
  slug: captapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: captapi-com Domain Security
  slug: captapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: captapi-com Vulnerability Disclosure
  slug: captapi-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: captapi-com
tags:
- Company
- Social Media
- Data Aggregation
- Video
website: https://captapi.com/
---
