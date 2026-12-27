---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: scraper-api-com Agentic Access
  operation_count: 149
  slug: scraper-api-com-agentic-access
  summary_line: 149 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Apple Music: read-only. 4 public endpoints, no account needed.'
  name: scraper-api-com Apple Music API
  phrasing_intents:
  - id: applemusic_v1_artist
    intent: Get an Apple Music artist profile and discography
    question: How do I get an artist's top songs and albums from Apple Music?
  - id: applemusic_v1_album
    intent: Get an Apple Music album with its tracklist
    question: What tracks are on a particular Apple Music album?
  - id: applemusic_v1_track
    intent: Get a single Apple Music song
    question: How do I get the metadata for one Apple Music song?
  - id: applemusic_v1_search
    intent: Search the Apple Music catalog
    question: How do I search Apple Music for songs, albums or artists?
  phrasing_ops: 4
  slug: scraper-api-com-apple-music-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Arbeitsagentur: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Arbeitsagentur API
  phrasing_intents:
  - id: arbeitsagentur_v1_search
    intent: Search vocational training places
    question: Which vocational training places are available in a city?
  - id: arbeitsagentur_v1_job
    intent: Get a vocational training place
    question: What does one vocational training place offer, with its description?
  phrasing_ops: 2
  slug: scraper-api-com-arbeitsagentur-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Ausbildung.de: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Ausbildung.de API
  phrasing_intents:
  - id: ausbildungde_v1_search
    intent: Search Ausbildung.de training places
    question: Where can I find apprenticeships for a given occupation in a city?
  - id: ausbildungde_v1_job
    intent: Get a full Ausbildung.de training place
    question: How do I read the full description of an apprenticeship from its URL?
  phrasing_ops: 2
  slug: scraper-api-com-ausbildung-de-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Bayut: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Bayut API
  phrasing_intents:
  - id: bayut_v1_search
    intent: Search Bayut property listings in the UAE
    question: Can I find villas for sale in Dubai under AED 2 million?
  - id: bayut_v1_property
    intent: Get a Bayut property listing
    question: How do I get the full details of one Bayut listing?
  phrasing_ops: 2
  slug: scraper-api-com-bayut-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Bumble: 0 public endpoints, no account needed, plus 9 signed-in routes (login, logout, messages, account, search, profile, like, matches, challenge) behind an `x-session-id`.'
  name: scraper-api-com Bumble API
  phrasing_intents:
  - id: bumble_v1_login
    intent: Log in to a Bumble account
    question: How do I log in to a Bumble account with my email and password?
  - id: bumble_v1_logout
    intent: Log out of a Bumble session
    question: How do I end my Bumble session?
  - id: bumble_v1_messages
    intent: Read Bumble messages
    question: How do I read my Bumble inbox messages?
  - id: bumble_v1_messages_send
    intent: Send a Bumble message
    question: How do I send a message to someone on Bumble?
  - id: bumble_v1_account
    intent: Get a Bumble account profile
    question: How do I view my own Bumble profile?
  - id: bumble_v1_search
    intent: Search Bumble profiles
    question: How do I find Bumble profiles within a certain age range?
  - id: bumble_v1_profile
    intent: Get a Bumble profile
    question: How do I view another Bumble member's profile?
  - id: bumble_v1_like
    intent: Like or pass on Bumble
    question: How do I like a Bumble profile?
  phrasing_ops: 10
  slug: scraper-api-com-bumble-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: The Detail API from scraper-api-com — 1 operation(s) for detail.
  name: scraper-api-com Detail API
  phrasing_intents:
  - id: 11880_v1_detail
    intent: Scrape a single 11880.com business detail page
    question: How do I scrape one business detail page from 11880.com?
  phrasing_ops: 1
  slug: scraper-api-com-detail-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Facebook: read-only. 6 public endpoints, no account needed.'
  name: scraper-api-com Facebook API
  phrasing_intents:
  - id: facebook_v1_profile
    intent: Get a Facebook page's profile
    question: How many likes and followers does a Facebook page have?
  - id: facebook_v1_profile_posts
    intent: Get a Facebook page's posts
    question: What posts has a Facebook page published recently?
  - id: facebook_v1_post
    intent: Get a single Facebook post
    question: How do I read the message and reactions on one Facebook post?
  - id: facebook_v1_post_comments
    intent: Get comments on a Facebook post
    question: What comments have people left on a Facebook post?
  - id: facebook_v1_profile_reels
    intent: Get a Facebook page's reels
    question: Which reels has a Facebook page posted?
  - id: facebook_v1_profile_photos
    intent: Get a Facebook page's photos
    question: What photos has a Facebook page shared?
  phrasing_ops: 6
  slug: scraper-api-com-facebook-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Gelbe Seiten: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Gelbe Seiten API
  phrasing_intents:
  - id: gelbeseiten_v1_search
    intent: Search Gelbe Seiten businesses by keyword
    question: How do I find businesses in the Gelbe Seiten yellow pages for a keyword?
  - id: gelbeseiten_v1_listing
    intent: Get a Gelbe Seiten business listing
    question: How do I get the full details of one Gelbe Seiten business listing?
  phrasing_ops: 2
  slug: scraper-api-com-gelbe-seiten-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Google: read-only. 1 public endpoint, no account needed.'
  name: scraper-api-com Google API
  phrasing_intents:
  - id: google_v1_business
    intent: Get a Google business listing by search
    question: How do I look up a Google business listing by its name and city?
  phrasing_ops: 1
  slug: scraper-api-com-google-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'ImmobilienScout24: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Immobilien Scout24 API
  phrasing_intents:
  - id: immobilienscout24_v1_search
    intent: Search ImmobilienScout24 real estate listings
    question: Which ImmobilienScout24 listings match a price range and number of rooms?
  - id: immobilienscout24_v1_expose
    intent: Get one ImmobilienScout24 listing
    question: How do I get the full details of a single ImmobilienScout24 listing?
  phrasing_ops: 2
  slug: scraper-api-com-immobilienscout24-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'immowelt: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Immowelt API
  phrasing_intents:
  - id: immowelt_v1_search
    intent: Search real estate listings on Immowelt
    question: How do I find apartments for rent or sale in a city on Immowelt?
  - id: immowelt_v1_expose
    intent: Get full detail for one Immowelt listing
    question: How do I get the full price, features and energy label of a single Immowelt listing?
  phrasing_ops: 2
  slug: scraper-api-com-immowelt-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Instagram: read-only. 8 public endpoints, no account needed.'
  name: scraper-api-com Instagram API
  phrasing_intents:
  - id: instagram_v1_profile
    intent: Get a full Instagram profile by handle
    question: How many followers and following does an Instagram handle have?
  - id: instagram_v1_basic_profile
    intent: Get basic public profile info
    question: Is this Instagram profile verified, and is it private?
  - id: instagram_v2_user_posts
    intent: Get an Instagram user's posts
    question: How do I scrape all the posts a handle has made?
  - id: instagram_v1_post
    intent: Get a single Instagram post by URL
    question: How do I scrape the caption and media of one Instagram post without logging in?
  - id: instagram_v1_user_reels
    intent: Get an Instagram user's reels
    question: How do I scrape the reels a handle has posted?
  - id: instagram_v2_post_comments
    intent: Get comments on an Instagram post
    question: How do I scrape the comments on an Instagram post without logging in?
  - id: instagram_v1_reels_trending
    intent: Get trending Instagram reels
    question: What reels are trending on Instagram right now?
  - id: instagram_v1_user_embed
    intent: Get embeddable HTML for a profile
    question: How do I get embeddable HTML for an Instagram profile?
  phrasing_ops: 8
  slug: scraper-api-com-instagram-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Jaumo: 0 public endpoints, no account needed, plus 11 signed-in routes (login, logout, messages, account, search, profile, like, matches, photos, photos/delete, register) behind an `x-session-id`.'
  name: scraper-api-com Jaumo API
  phrasing_intents:
  - id: jaumo_v1_login
    intent: Open a Jaumo session with credentials
    question: How do I log in to a Jaumo account through the API?
  - id: jaumo_v1_logout
    intent: Close a Jaumo session
    question: How do I close my Jaumo session and clear its stored data?
  - id: jaumo_v1_messages
    intent: Read a Jaumo inbox or conversation
    question: How do I read my Jaumo inbox messages?
  - id: jaumo_v1_messages_send
    intent: Send a Jaumo message
    question: How do I reply to a Jaumo conversation?
  - id: jaumo_v1_account
    intent: Get a Jaumo account's profile
    question: How do I see my own Jaumo profile?
  - id: jaumo_v1_search
    intent: Search Jaumo for members
    question: How do I find other Jaumo members by age and distance?
  - id: jaumo_v1_profile
    intent: Get a Jaumo member's full profile
    question: How do I see the full profile of someone I found in a search?
  - id: jaumo_v1_like
    intent: Like, superlike or pass a Jaumo member
    question: How do I like or superlike someone on Jaumo?
  phrasing_ops: 13
  slug: scraper-api-com-jaumo-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Kleinanzeigen: 3 public endpoints, no account needed, plus 4 signed-in routes (login, logout, messages, account) behind an `x-session-id`.'
  name: scraper-api-com Kleinanzeigen API
  phrasing_intents:
  - id: kleinanzeigen_v1_search
    intent: Search Kleinanzeigen listings
    question: How do I find Kleinanzeigen listings for a keyword near a city?
  - id: kleinanzeigen_v1_ad
    intent: Get a Kleinanzeigen listing
    question: How do I fetch the full details of one Kleinanzeigen listing?
  - id: kleinanzeigen_v1_locations
    intent: Resolve a city or ZIP to a location id
    question: How do I turn a city name into a Kleinanzeigen location id?
  - id: kleinanzeigen_v1_login
    intent: Log in to a Kleinanzeigen account
    question: How do I open a session on Kleinanzeigen with my own credentials?
  - id: kleinanzeigen_v1_logout
    intent: Close a Kleinanzeigen session
    question: How do I close my Kleinanzeigen session and clear its stored data?
  - id: kleinanzeigen_v1_messages
    intent: Read a Kleinanzeigen inbox
    question: How do I read the messages in my Kleinanzeigen inbox?
  - id: kleinanzeigen_v1_messages_send
    intent: Send a Kleinanzeigen message
    question: How do I reply to a message conversation on Kleinanzeigen?
  - id: kleinanzeigen_v1_account
    intent: Get my Kleinanzeigen account profile
    question: How do I see my own profile on Kleinanzeigen?
  phrasing_ops: 8
  slug: scraper-api-com-kleinanzeigen-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'LOVOO: 0 public endpoints, no account needed, plus 9 signed-in routes (login, logout, messages, account, search, profile, like, matches, register) behind an `x-session-id`.'
  name: scraper-api-com LOVOO API
  phrasing_intents:
  - id: lovoo_v1_login
    intent: Open a LOVOO session with credentials
    question: How do I log in to a LOVOO account through the API?
  - id: lovoo_v1_logout
    intent: Close a LOVOO session
    question: How do I close my LOVOO session and clear its stored data?
  - id: lovoo_v1_messages
    intent: Read LOVOO messages
    question: How do I read my LOVOO inbox?
  - id: lovoo_v1_messages_send
    intent: Send a LOVOO message
    question: How do I reply to someone in LOVOO?
  - id: lovoo_v1_account
    intent: Get a LOVOO account's profile
    question: How do I see my own LOVOO profile?
  - id: lovoo_v1_search
    intent: Search LOVOO for members
    question: How do I find LOVOO members within a distance of my location?
  - id: lovoo_v1_profile
    intent: Get a LOVOO member's full profile
    question: How do I see the full profile of a LOVOO member I found in search?
  - id: lovoo_v1_like
    intent: Like, superlike or pass a LOVOO member
    question: How do I like a LOVOO member?
  phrasing_ops: 10
  slug: scraper-api-com-lovoo-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'markt.de: 3 public endpoints, no account needed, plus 7 signed-in routes (login, logout, messages, account, listings, register, activate) behind an `x-session-id`.'
  name: scraper-api-com Markt.de API
  phrasing_intents:
  - id: markt_v1_search
    intent: Search markt.de classifieds
    question: How do I find second-hand bikes in Berlin under €500?
  - id: markt_v1_ad
    intent: Get one markt.de listing
    question: How do I see the full details of a markt.de ad, including images and seller?
  - id: markt_v1_profile
    intent: Get a markt.de seller's profile
    question: How do I see a markt.de seller's profile, name and member since date?
  - id: markt_v1_login
    intent: Log in to a markt.de account
    question: How do I open a session on markt.de with my own credentials?
  - id: markt_v1_logout
    intent: Close a markt.de session
    question: How do I close my markt.de session and clear its stored data?
  - id: markt_v1_messages
    intent: Read markt.de messages
    question: How do I read my markt.de inbox messages?
  - id: markt_v1_messages_send
    intent: Send a markt.de message
    question: How do I reply to a seller on markt.de from my account?
  - id: markt_v1_account
    intent: Get a markt.de account profile
    question: How do I see my own markt.de account profile?
  phrasing_ops: 12
  slug: scraper-api-com-markt-de-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'meinestadt.de: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com Meinestadt.de API
  phrasing_intents:
  - id: meinestadt_v1_search
    intent: Search Lehrstellen on meinestadt.de
    question: Which Lehrstellen are available for a keyword in a city?
  - id: meinestadt_v1_job
    intent: Get a full Lehrstelle listing
    question: How do I read the full description of a training place?
  phrasing_ops: 2
  slug: scraper-api-com-meinestadt-de-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'mobile.de: read-only. 3 public endpoints, no account needed.'
  name: scraper-api-com Mobile.de API
  phrasing_intents:
  - id: mobilede_v1_search
    intent: Search used cars on mobile.de
    question: What used cars are for sale on mobile.de under a certain price?
  - id: mobilede_v1_ad
    intent: Get a full mobile.de car listing
    question: How do I pull the full price and specs of one car listing on mobile.de?
  - id: mobilede_v1_makes
    intent: List car makes or models for mobile.de
    question: Which car makes does mobile.de list for a given vehicle class?
  phrasing_ops: 3
  slug: scraper-api-com-mobile-de-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Quoka: 3 public endpoints, no account needed, plus 6 signed-in routes (login, logout, messages, account, listings, register) behind an `x-session-id`.'
  name: scraper-api-com Quoka API
  phrasing_intents:
  - id: quoka_v1_search
    intent: Search Quoka classifieds
    question: How do I find used cars for sale in Berlin?
  - id: quoka_v1_ad
    intent: Get a Quoka listing by ID or URL
    question: How do I fetch the full details of one Quoka ad?
  - id: quoka_v1_profile
    intent: Get a Quoka seller's profile
    question: How do I see a Quoka seller's profile and member since date?
  - id: quoka_v1_login
    intent: Log in to Quoka
    question: How do I open a Quoka session with my credentials?
  - id: quoka_v1_logout
    intent: Close a Quoka session
    question: How do I close my Quoka session and clear its stored data?
  - id: quoka_v1_messages
    intent: Read Quoka messages
    question: How do I read my Quoka inbox?
  - id: quoka_v1_messages_send
    intent: Send a Quoka message
    question: How do I reply to a seller on Quoka?
  - id: quoka_v1_account
    intent: Get a Quoka account profile
    question: How do I see my own Quoka profile?
  phrasing_ops: 11
  slug: scraper-api-com-quoka-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: The Search API from scraper-api-com — 1 operation(s) for search.
  name: scraper-api-com Search API
  phrasing_intents:
  - id: 11880_v1_search
    intent: Search 11880.com business listings
    question: Can I search 11880.com for businesses in a location?
  phrasing_ops: 1
  slug: scraper-api-com-search-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Snapchat: read-only. 1 public endpoint, no account needed.'
  name: scraper-api-com Snapchat API
  phrasing_intents:
  - id: snapchat_v1_profile
    intent: Get a Snapchat profile by username
    question: How do I get a Snapchat user's display name and story count from their handle?
  phrasing_ops: 1
  slug: scraper-api-com-snapchat-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Spotify: read-only. 6 public endpoints, no account needed.'
  name: scraper-api-com Spotify API
  phrasing_intents:
  - id: spotify_v1_artist
    intent: Get a Spotify artist's profile and discography
    question: How do I pull a Spotify artist's stats and albums from a URL?
  - id: spotify_v1_track
    intent: Get a single Spotify track
    question: How do I fetch the details of one Spotify track?
  - id: spotify_v1_album
    intent: Get a Spotify album with its tracks
    question: How do I pull an album's tracks along with its cover and release date?
  - id: spotify_v1_search
    intent: Search Spotify for artists, albums, tracks and more
    question: How do I search Spotify for a playlist by name?
  - id: spotify_v1_podcast
    intent: Get a podcast's metadata
    question: How do I get a podcast's metadata from its URL?
  - id: spotify_v1_podcast_episodes
    intent: Get a podcast's episodes
    question: How do I list all episodes of a podcast?
  phrasing_ops: 6
  slug: scraper-api-com-spotify-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'TikTok: read-only. 3 public endpoints, no account needed.'
  name: scraper-api-com Tik Tok API
  phrasing_intents:
  - id: tiktok_v1_profile
    intent: Get a TikTok profile
    question: How do I get a TikTok user's nickname, bio and follower count?
  - id: tiktok_v1_profile_videos
    intent: Get a TikTok profile's videos
    question: Can I scrape a TikTok user's videos with their description and music?
  - id: tiktok_v1_video
    intent: Get a TikTok video
    question: How do I scrape the description and music of a single TikTok video?
  phrasing_ops: 3
  slug: scraper-api-com-tiktok-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Tinder: 0 public endpoints, no account needed, plus 9 signed-in routes (login, logout, messages, account, search, profile, like, matches, challenge) behind an `x-session-id`.'
  name: scraper-api-com Tinder API
  phrasing_intents:
  - id: tinder_v1_login
    intent: Open a Tinder session with credentials
    question: How do I log in to Tinder with my own credentials?
  - id: tinder_v1_logout
    intent: Close the Tinder session
    question: How do I close my Tinder session and clear its stored data?
  - id: tinder_v1_messages
    intent: Read Tinder messages
    question: How do I read my Tinder inbox?
  - id: tinder_v1_messages_send
    intent: Send a Tinder message
    question: How do I reply to someone in Tinder?
  - id: tinder_v1_account
    intent: Get a Tinder account profile
    question: How do I see my own Tinder profile?
  - id: tinder_v1_search
    intent: Search Tinder members
    question: How do I find Tinder matches within a radius?
  - id: tinder_v1_profile
    intent: Get a Tinder member's full profile
    question: How do I see the full profile of a Tinder match?
  - id: tinder_v1_like
    intent: Like, superlike or pass a Tinder member
    question: How do I like or superlike someone on Tinder?
  phrasing_ops: 10
  slug: scraper-api-com-tinder-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'Twitter: read-only. 3 public endpoints, no account needed.'
  name: scraper-api-com Twitter API
  phrasing_intents:
  - id: twitter_v1_profile
    intent: Get a Twitter user's profile
    question: How do I get a Twitter user's follower count and verification status?
  - id: twitter_v1_user_tweets
    intent: Get a Twitter user's tweets
    question: How do I fetch the latest tweets from a handle?
  - id: twitter_v1_tweet
    intent: Get a single tweet
    question: How do I fetch the text and engagement of one tweet?
  phrasing_ops: 3
  slug: scraper-api-com-twitter-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'WG-Gesucht: read-only. 2 public endpoints, no account needed.'
  name: scraper-api-com WG Gesucht API
  phrasing_intents:
  - id: wggesucht_v1_search
    intent: Search shared-flat ads on WG-Gesucht
    question: How do I find WG rooms in Berlin?
  - id: wggesucht_v1_ad
    intent: Get full details of one WG-Gesucht ad
    question: What are the costs and coordinates of a specific WG ad?
  phrasing_ops: 2
  slug: scraper-api-com-wg-gesucht-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'YouTube: read-only. 16 public endpoints, no account needed.'
  name: scraper-api-com YouTube API
  phrasing_intents:
  - id: youtube_v1_channel
    intent: Get a YouTube channel's details
    question: How do I get the details of a YouTube channel by its handle or URL?
  - id: youtube_v1_channel_videos
    intent: List a channel's videos
    question: How do I pull a channel's videos, including shorts?
  - id: youtube_v1_channel_playlists
    intent: List a channel's playlists
    question: Which playlists does a YouTube channel have?
  - id: youtube_v1_channel_lives
    intent: List a channel's live streams
    question: What live streams is a YouTube channel currently running?
  - id: youtube_v1_channel_community_posts
    intent: List a channel's community posts
    question: How do I get a channel's community posts?
  - id: youtube_v1_channel_shorts
    intent: List a channel's shorts
    question: Which shorts has a YouTube channel posted?
  - id: youtube_v1_video
    intent: Get a YouTube video or short
    question: How do I get the details of a YouTube video or short by its URL?
  - id: youtube_v1_video_transcript
    intent: Get a video's transcript
    question: Can I get the transcript of a YouTube video?
  phrasing_ops: 16
  slug: scraper-api-com-youtube-api
- baseURL: https://api.scraper-api.com
  baseurl_source: declared
  description: 'LinkedIn: read-only. 6 public endpoints, no account needed.'
  name: scraper-api-com Linked In API
  phrasing_intents:
  - id: linkedin_v1_profile
    intent: Get a member's public profile
    question: How do I scrape a LinkedIn member's public profile from a URL?
  - id: linkedin_v1_company
    intent: Get a company page
    question: How do I scrape a company's LinkedIn page?
  - id: linkedin_v1_company_posts
    intent: Get a company's posts
    question: How do I scrape a company's posts from its page URL?
  - id: linkedin_v1_post
    intent: Get a single post or article
    question: How do I scrape a single LinkedIn post or article?
  - id: linkedin_v1_post_transcript
    intent: Get a video post's transcript
    question: How do I get the transcript of a LinkedIn video post?
  - id: linkedin_v1_search_posts
    intent: Search LinkedIn posts by keyword
    question: How do I search LinkedIn posts by keyword?
  phrasing_ops: 6
  slug: scraper-api-com-linked-in-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/scraper-api-com/capabilities/scraper-api-com-capability-edges.yml
  title: scraper-api-com Business Capability Map
  type: CapabilityMap
  url: capabilities/scraper-api-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scraper-api-com/agentic-access/scraper-api-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scraper-api-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scraper-api-com/plans/scraper-api-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scraper-api-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scraper-api-com/rules/scraper-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scraper-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scraper-api-com/vocabulary/scraper-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scraper-api-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scraper-api-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/scraper-api-com/authentication/scraper-api-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scraper-api-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scraper-api-com/errors/scraper-api-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scraper-api-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scraper-api-com/conformance/scraper-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scraper-api-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scraper-api-com/llms/scraper-api-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scraper-api-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scraper-api-com/well-known/scraper-api-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scraper-api-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scraper-api-com/hosts/scraper-api-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scraper-api-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scraper-api-com/vendors/scraper-api-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scraper-api-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/scraper-api-com/packages/scraper-api-com-packages.yml
  title: ''
  type: SDKs
  url: packages/scraper-api-com-packages.yml
- group: build
  href: https://artifacts.apis.io/scraper-api-com/packages/scraper-api-com-packages.yml
  title: ''
  type: Packages
  url: packages/scraper-api-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/scraper-api-com/security/scraper-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scraper-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scraper-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scraper-api.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scraper-api.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scraper-api.com
- group: operate
  title: ''
  type: Support
  url: https://scraper-api.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://scraper-api.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scraper-api.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scraper-api.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scraper-api.com
- group: commercial
  href: https://artifacts.apis.io/scraper-api-com/terms/scraper-api-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scraper-api-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scraper-api-com/privacy/scraper-api-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scraper-api-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scraper-api-com/eligibility/scraper-api-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scraper-api-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://scraper-api.com/openapi.json
  - status: null
    url: https://docs.scraper-api.com/openapi.json
  - status: 401
    url: https://api.scraper-api.com/mcp
  - status: 200
    url: https://scraper-api.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Scraper API provides a single API key that gives access to data from many major platforms such as Instagram, TikTok, YouTube, Facebook, LinkedIn, Twitter, Spotify, and more. It returns clean, real‑time JSON without the need for individual logins, proxies, or rate limits. Users can retrieve profiles, posts, videos, comments, ads and listings across these platforms via a consistent endpoint, with pricing that scales from a free tier of 100 requests to enterprise plans.
finops:
- has_sources: true
  method: derived
  name: scraper-api-com Finops
  primary_unit: ''
  service_category: ''
  slug: scraper-api-com-finops
  template: true
image: https://scraper-api.com/favicon.ico
layout: provider
modified: '2026-10-31'
name: scraper-api-com
nav: Providers
network: true
overview: 'scraper-api-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Apple Music API, Arbeitsagentur API, Ausbildung.de API, and 25 more. Tagged areas include Web Scraping, Data API, Social Media, JSON, and Real-Time.


  The scraper-api-com catalog on APIs.io includes 1 Spectral governance ruleset.


  scraper-api-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 22 more developer resources.'
plans:
- name: scraper-api-com Plans Pricing
  plan_count: 5
  slug: scraper-api-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: scraper-api-com Rate Limits
  slug: scraper-api-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: scraper-api-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: scraper-api-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.47
  coverage:
    artifact_dirs: 30
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scraper-api-com/scraper-api-com-2026-11-03T142832.png
security:
- kind: authentication
  name: scraper-api-com Authentication
  slug: scraper-api-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: scraper-api-com Domain Security
  slug: scraper-api-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-instagram-profile
  slug: scraper-api-com-get-instagram-profile
  url: https://artifacts.apis.io/scraper-api-com/skills/scraper-api-com-get-instagram-profile.md
slug: scraper-api-com
tags:
- Web Scraping
- Data API
- Social Media
- JSON
- Real-Time
website: https://scraper-api.com/
---
