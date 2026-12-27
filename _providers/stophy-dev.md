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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 2
  name: stophy-dev Agentic Access
  operation_count: 138
  slug: stophy-dev-agentic-access
  summary_line: 138 operations · 137 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Airbnb API from stophy-dev — 3 operation(s) for airbnb.
  name: stophy-dev Airbnb API
  phrasing_intents:
  - id: airbnbSearch
    intent: Search Airbnb listings by location and dates
    question: How do I find vacation rentals in Lisbon for a weekend in June?
  - id: airbnbListing
    intent: Get the details of one Airbnb listing
    question: What are the amenities, host details and price of a specific Airbnb listing?
  - id: airbnbReviews
    intent: Get guest reviews for an Airbnb listing
    question: What do guests say about a particular Airbnb listing?
  phrasing_ops: 3
  slug: stophy-dev-airbnb-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Amazon API from stophy-dev — 5 operation(s) for amazon.
  name: stophy-dev Amazon API
  phrasing_intents:
  - id: amazonSearch
    intent: Scrape Amazon search results
    question: How do I scrape the top Amazon products for a keyword in a country?
  - id: amazonProduct
    intent: Scrape an Amazon product page
    question: How do I scrape the details of one Amazon product page?
  - id: amazonReviews
    intent: Scrape Amazon reviews for a product
    question: How do I scrape only the 5-star reviews for an Amazon product?
  - id: amazonBestsellers
    intent: Scrape Amazon Best Sellers lists
    question: How do I scrape the Amazon Best Sellers list for a category?
  - id: amazonSuggest
    intent: Scrape Amazon search suggestions
    question: What search suggestions does Amazon show for a keyword?
  phrasing_ops: 5
  slug: stophy-dev-amazon-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Booking API from stophy-dev — 3 operation(s) for booking.
  name: stophy-dev Booking API
  phrasing_intents:
  - id: bookingSearch
    intent: Scrape Booking.com search results
    question: How do I scrape Booking.com hotel search results with prices?
  - id: bookingHotel
    intent: Scrape a Booking.com hotel page
    question: How do I scrape the details page of a Booking.com hotel?
  - id: bookingHotelReviews
    intent: Scrape a Booking.com hotel's guest reviews
    question: How do I scrape guest reviews from a Booking.com hotel page?
  phrasing_ops: 3
  slug: stophy-dev-booking-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Careers API from stophy-dev — 2 operation(s) for careers.
  name: stophy-dev Careers API
  phrasing_intents:
  - id: careersJobs
    intent: Scrape a company's careers page for jobs
    question: How do I scrape every open job from a company's careers page?
  - id: careersJob
    intent: Scrape one job listing from a careers page
    question: How do I scrape the details of a single job from a careers page?
  phrasing_ops: 2
  slug: stophy-dev-careers-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Chatgpt API from stophy-dev — 1 operation(s) for chatgpt.
  name: stophy-dev Chatgpt API
  phrasing_intents:
  - id: chatgptSearch
    intent: Scrape ChatGPT's answer and its cited pages
    question: Can I scrape the pages ChatGPT cites when answering a question?
  phrasing_ops: 1
  slug: stophy-dev-chatgpt-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Craigslist API from stophy-dev — 1 operation(s) for craigslist.
  name: stophy-dev Craigslist API
  phrasing_intents:
  - id: craigslistSearch
    intent: Scrape the newest Craigslist listings near a ZIP code
    question: What's the newest stuff for sale near a ZIP code?
  phrasing_ops: 1
  slug: stophy-dev-craigslist-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Ebay API from stophy-dev — 2 operation(s) for ebay.
  name: stophy-dev eBay API
  phrasing_intents:
  - id: ebaySearch
    intent: Scrape eBay search results
    question: Can I scrape the top listings for a keyword on eBay?
  - id: ebayItem
    intent: Scrape an eBay item page
    question: Can I scrape the details of one eBay listing?
  phrasing_ops: 2
  slug: stophy-dev-ebay-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Endpoints API from stophy-dev — 1 operation(s) for endpoints.
  name: stophy-dev Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List every endpoint with its cost and input schema
    question: Which endpoints does the API offer and how much does each cost?
  phrasing_ops: 1
  slug: stophy-dev-endpoints-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Expedia API from stophy-dev — 1 operation(s) for expedia.
  name: stophy-dev Expedia API
  phrasing_intents:
  - id: expediaHotels
    intent: Scrape Expedia hotel search results
    question: How do I scrape Expedia hotel prices for a city and dates?
  phrasing_ops: 1
  slug: stophy-dev-expedia-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Facebook API from stophy-dev — 5 operation(s) for facebook.
  name: stophy-dev Facebook API
  phrasing_intents:
  - id: facebookPage
    intent: Scrape a public Facebook page
    question: How do I get the details of a public Facebook page?
  - id: facebookPost
    intent: Scrape a public Facebook post, reel or video
    question: How do I scrape the text and comments of a public Facebook reel or video?
  - id: facebookPostComments
    intent: Scrape the comments on a public Facebook post
    question: How do I get all the comments on a public Facebook post?
  - id: facebookPagePosts
    intent: Scrape a public Facebook page's posts
    question: How do I scrape every post a public Facebook page has published?
  - id: facebookMarketplaceSearch
    intent: Search Facebook Marketplace
    question: How do I search Facebook Marketplace for a bike in Austin?
  phrasing_ops: 5
  slug: stophy-dev-facebook-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Gemini API from stophy-dev — 1 operation(s) for gemini.
  name: stophy-dev Gemini API
  phrasing_intents:
  - id: geminiSearch
    intent: Search Gemini and cite its pages
    question: Can Gemini answer my question and list the pages it read?
  phrasing_ops: 1
  slug: stophy-dev-gemini-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Glassdoor API from stophy-dev — 3 operation(s) for glassdoor.
  name: stophy-dev Glassdoor API
  phrasing_intents:
  - id: glassdoorCompany
    intent: Scrape a company's Glassdoor ratings
    question: How do I get Glassdoor ratings for a company?
  - id: glassdoorCompanyReviews
    intent: Scrape a company's employee reviews
    question: What do employees actually say about a company on Glassdoor?
  - id: glassdoorCompanySalaries
    intent: Scrape a company's salaries by job title
    question: What salaries are reported for a company's jobs?
  phrasing_ops: 3
  slug: stophy-dev-glassdoor-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Google API from stophy-dev — 21 operation(s) for google.
  name: stophy-dev Google API
  phrasing_intents:
  - id: googleSearch
    intent: Scrape Google search results
    question: How do I scrape the top Google search results with their full page text?
  - id: googleNews
    intent: Scrape Google News headlines
    question: How do I scrape the top headlines from Google News?
  - id: googleImages
    intent: Scrape Google Images results
    question: How do I scrape Google Images for a keyword?
  - id: googleSuggest
    intent: Scrape Google search suggestions
    question: What search suggestions does Google give for a keyword?
  - id: googleAdsSearch
    intent: Search the Google Ads Library
    question: How do I find ads in the Google Ads Library by domain?
  - id: googleAdsAd
    intent: Get a Google ad's details
    question: How do I scrape the details of a specific Google ad?
  - id: googleAdsAdvertisers
    intent: Search advertisers in the Google Ads Library
    question: How do I find advertisers in the Google Ads Library?
  - id: googleScholar
    intent: Scrape Google Scholar results
    question: How do I scrape Google Scholar results for a keyword?
  phrasing_ops: 21
  slug: stophy-dev-google-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Indeed API from stophy-dev — 2 operation(s) for indeed.
  name: stophy-dev Indeed API
  phrasing_intents:
  - id: indeedSearch
    intent: Scrape Indeed job search results
    question: How do I scrape Indeed job listings for a given location?
  - id: indeedJob
    intent: Scrape an Indeed job page
    question: How do I scrape the full details of one Indeed job listing?
  phrasing_ops: 2
  slug: stophy-dev-indeed-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Instagram API from stophy-dev — 5 operation(s) for instagram.
  name: stophy-dev Instagram API
  phrasing_intents:
  - id: instagramComments
    intent: Scrape the comments on an Instagram post
    question: How do I get every comment on an Instagram post?
  - id: instagramPost
    intent: Scrape an Instagram post or reel
    question: How do I scrape the caption and media of an Instagram post?
  - id: instagramProfile
    intent: Scrape an Instagram profile and its posts
    question: How do I scrape a whole Instagram profile with its posts?
  - id: instagramProfileReels
    intent: Scrape an Instagram profile's reels
    question: How do I get only the reels a profile has posted?
  - id: instagramTranscript
    intent: Scrape an Instagram video's transcript
    question: How do I get a caption transcript for an Instagram reel?
  phrasing_ops: 5
  slug: stophy-dev-instagram-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Luma API from stophy-dev — 2 operation(s) for luma.
  name: stophy-dev Luma API
  phrasing_intents:
  - id: lumaEvents
    intent: Scrape upcoming events in a city
    question: What events are coming up in a city on Luma?
  - id: lumaEvent
    intent: Scrape an event's details and tickets
    question: How do I get the description and ticket details for one event?
  phrasing_ops: 2
  slug: stophy-dev-luma-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Meta API from stophy-dev — 3 operation(s) for meta.
  name: stophy-dev Meta API
  phrasing_intents:
  - id: metaAdsPage
    intent: Scrape ads a page runs
    question: Which ads is a Facebook page currently running?
  - id: metaAdsSearch
    intent: Search the Meta ad library
    question: What ads mention a given word in the Meta Ad Library?
  - id: metaAdsAd
    intent: Get one ad's details
    question: What are the details of a specific Meta ad?
  phrasing_ops: 3
  slug: stophy-dev-meta-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Pinterest API from stophy-dev — 4 operation(s) for pinterest.
  name: stophy-dev Pinterest API
  phrasing_intents:
  - id: pinterestSearch
    intent: Scrape Pinterest search results
    question: How do I scrape the pins returned by a Pinterest search?
  - id: pinterestPin
    intent: Scrape a Pinterest pin
    question: How do I scrape the details of one Pinterest pin?
  - id: pinterestBoard
    intent: Scrape a Pinterest board and its pins
    question: How do I scrape every pin on a Pinterest board?
  - id: pinterestProfile
    intent: Scrape a Pinterest profile and its pins
    question: How do I scrape a Pinterest user's profile and all their pins?
  phrasing_ops: 4
  slug: stophy-dev-pinterest-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Realtor API from stophy-dev — 2 operation(s) for realtor.
  name: stophy-dev Realtor API
  phrasing_intents:
  - id: realtorSearch
    intent: Scrape home listings from Realtor.com
    question: How do I find homes for sale in a city or ZIP code?
  - id: realtorProperty
    intent: Scrape one property with history and schools
    question: How do I get the sale history, taxes and school ratings for a home?
  phrasing_ops: 2
  slug: stophy-dev-realtor-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Reddit API from stophy-dev — 6 operation(s) for reddit.
  name: stophy-dev Reddit API
  phrasing_intents:
  - id: redditSearch
    intent: Scrape Reddit search results
    question: How do I scrape the top Reddit posts about a given topic?
  - id: redditPost
    intent: Scrape a Reddit post and its comments
    question: How do I scrape a single Reddit post with all its comments?
  - id: redditSubreddit
    intent: Scrape a subreddit and its posts
    question: How do I scrape every post from a subreddit?
  - id: redditUser
    intent: Scrape a Reddit user's profile, posts and comments
    question: How do I scrape a Reddit user's profile and posts?
  - id: redditDiscussions
    intent: Scrape where else a link was shared on Reddit
    question: How do I find every other Reddit post that links to a given URL?
  - id: redditSubreddits
    intent: Scrape Reddit's popular communities
    question: Which Reddit communities are trending right now?
  phrasing_ops: 6
  slug: stophy-dev-reddit-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Threads API from stophy-dev — 3 operation(s) for threads.
  name: stophy-dev Threads API
  phrasing_intents:
  - id: threadsProfile
    intent: Scrape a Threads profile
    question: How do I scrape a Threads profile's bio and posts?
  - id: threadsProfilePosts
    intent: Scrape a Threads profile's posts
    question: How do I scrape every post a Threads profile has made?
  - id: threadsPost
    intent: Scrape a Threads post and its replies
    question: How do I scrape a single Threads post and its replies?
  phrasing_ops: 3
  slug: stophy-dev-threads-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Tiktok API from stophy-dev — 13 operation(s) for tiktok.
  name: stophy-dev Tiktok API
  phrasing_intents:
  - id: tiktokProfile
    intent: Scrape a TikTok profile and its videos
    question: How do I scrape every video from a TikTok profile?
  - id: tiktokVideo
    intent: Scrape a TikTok video
    question: How do I scrape the caption and comments of one TikTok video?
  - id: tiktokHashtag
    intent: Scrape videos for a hashtag
    question: How do I scrape all videos that use a particular hashtag?
  - id: tiktokSound
    intent: Scrape a sound and its videos
    question: How do I find every video that uses a particular sound?
  - id: tiktokComments
    intent: Scrape a video's comments
    question: How do I scrape the comments on a TikTok video?
  - id: tiktokSearch
    intent: Scrape TikTok search results
    question: How do I scrape TikTok videos for a keyword?
  - id: tiktokTranscript
    intent: Scrape a video's captions
    question: How do I get the captions of a TikTok video?
  - id: tiktokAdsSearch
    intent: Search the TikTok ad library
    question: How do I find ads by keyword in the TikTok ad library?
  phrasing_ops: 13
  slug: stophy-dev-tiktok-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Tripadvisor API from stophy-dev — 3 operation(s) for tripadvisor.
  name: stophy-dev Tripadvisor API
  phrasing_intents:
  - id: tripadvisorSearch
    intent: Search Tripadvisor listings
    question: How do I find hotels and restaurants on Tripadvisor by keyword?
  - id: tripadvisorPlace
    intent: Scrape a Tripadvisor place page
    question: How do I scrape the details of a single hotel or restaurant from Tripadvisor?
  - id: tripadvisorReviews
    intent: Scrape Tripadvisor reviews
    question: How do I get the reviews for a hotel on Tripadvisor?
  phrasing_ops: 3
  slug: stophy-dev-tripadvisor-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Trustpilot API from stophy-dev — 3 operation(s) for trustpilot.
  name: stophy-dev Trustpilot API
  phrasing_intents:
  - id: trustpilotCompany
    intent: Scrape a company's Trustpilot page
    question: How do I scrape a company's Trustpilot profile page?
  - id: trustpilotCompanyReviews
    intent: Scrape a company's reviews
    question: How do I scrape a company's reviews from Trustpilot?
  - id: trustpilotSearch
    intent: Scrape Trustpilot search results
    question: How do I scrape the companies Trustpilot returns for a search?
  phrasing_ops: 3
  slug: stophy-dev-trustpilot-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Upwork API from stophy-dev — 2 operation(s) for upwork.
  name: stophy-dev Upwork API
  phrasing_intents:
  - id: upworkSearch
    intent: Scrape Upwork job search results
    question: How do I find Upwork jobs matching a skill and hourly rate?
  - id: upworkJob
    intent: Scrape an Upwork job page
    question: How do I scrape the details of one Upwork job?
  phrasing_ops: 2
  slug: stophy-dev-upwork-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Web API from stophy-dev — 14 operation(s) for web.
  name: stophy-dev Web API
  phrasing_intents:
  - id: webSearch
    intent: Scrape web search results
    question: Can I scrape the top results of a Google search and get each page's text?
  - id: webNews
    intent: Scrape news search results
    question: Can I scrape news articles about a topic and get each article's text?
  - id: webImages
    intent: Scrape image search results
    question: Can I scrape images from a search and filter out explicit ones?
  - id: webScrape
    intent: Read a web page or pages as markdown
    question: Can I scrape a single web page and keep only the main content?
  - id: webParse
    intent: Turn a PDF or document into markdown
    question: Can I turn a PDF or Word document into clean markdown text?
  - id: webMap
    intent: List the pages on a website
    question: Can I get a list of every page on a website?
  - id: webContacts
    intent: Find a website's emails and phone numbers
    question: Can I scrape a website to find its contact emails and phone numbers?
  - id: webCrawl
    intent: Crawl a website and scrape its pages
    question: Can I crawl a website and scrape its pages as markdown in one call?
  phrasing_ops: 14
  slug: stophy-dev-web-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The X API from stophy-dev — 3 operation(s) for x.
  name: stophy-dev X API
  phrasing_intents:
  - id: xProfile
    intent: Scrape an X profile
    question: How do I scrape the bio and posts of an X profile?
  - id: xProfilePosts
    intent: Scrape an X profile's posts
    question: How do I scrape every post from an X profile?
  - id: xPost
    intent: Scrape an X post
    question: How do I scrape the text and engagement of an X post?
  phrasing_ops: 3
  slug: stophy-dev-x-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Yelp API from stophy-dev — 3 operation(s) for yelp.
  name: stophy-dev Yelp API
  phrasing_intents:
  - id: yelpSearch
    intent: Scrape Yelp search results
    question: How do I scrape the top businesses for a search term in a location?
  - id: yelpBusiness
    intent: Scrape a Yelp business page
    question: How do I scrape the details of one business from its Yelp page?
  - id: yelpBusinessReviews
    intent: Scrape a business's reviews
    question: How do I scrape the reviews left on a business's Yelp page?
  phrasing_ops: 3
  slug: stophy-dev-yelp-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Youtube API from stophy-dev — 8 operation(s) for youtube.
  name: stophy-dev YouTube API
  phrasing_intents:
  - id: youtubeSuggest
    intent: Get YouTube search suggestions
    question: What autocomplete suggestions does YouTube show for a search term?
  - id: youtubeSearch
    intent: Scrape YouTube search results
    question: How do I scrape the videos YouTube returns for a search?
  - id: youtubeTranscript
    intent: Scrape a video's transcript
    question: How do I get the subtitles or transcript of a YouTube video?
  - id: youtubeVideo
    intent: Scrape a video page
    question: How do I scrape the full page of a YouTube video, including title and description?
  - id: youtubeComments
    intent: Scrape a video's comments
    question: How do I scrape the comments on a YouTube video?
  - id: youtubeChannel
    intent: Scrape a channel and its videos
    question: How do I scrape a YouTube channel's videos and details?
  - id: youtubePost
    intent: Scrape a community post and comments
    question: How do I scrape a YouTube Community post and its comments?
  - id: youtubePlaylist
    intent: Scrape a playlist and its videos
    question: How do I scrape a YouTube playlist and the videos in it?
  phrasing_ops: 8
  slug: stophy-dev-youtube-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Zillow API from stophy-dev — 2 operation(s) for zillow.
  name: stophy-dev Zillow API
  phrasing_intents:
  - id: zillowSearch
    intent: Scrape Zillow search results
    question: How do I find homes for sale or rent in a location under a certain price?
  - id: zillowProperty
    intent: Scrape a Zillow property page
    question: How do I scrape the details of one home from its Zillow URL?
  phrasing_ops: 2
  slug: stophy-dev-zillow-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The App Store API from stophy-dev — 4 operation(s) for app store.
  name: stophy-dev App Store API
  phrasing_intents:
  - id: appstoreApp
    intent: Scrape an App Store app page
    question: How do I scrape the App Store page for a specific app?
  - id: appstoreSearch
    intent: Search the App Store
    question: How do I search the App Store for an app by keyword?
  - id: appstoreReviews
    intent: Scrape an app's App Store reviews
    question: How do I scrape the reviews for an app on the App Store?
  - id: appstoreTop
    intent: Scrape App Store top charts
    question: How do I get the App Store's top apps?
  phrasing_ops: 4
  slug: stophy-dev-app-store-api
- baseURL: https://api.stophy.dev
  baseurl_source: declared
  description: The Linked In API from stophy-dev — 7 operation(s) for linked in.
  name: stophy-dev Linked In API
  phrasing_intents:
  - id: linkedinJobsSearch
    intent: Search LinkedIn jobs
    question: How do I find jobs on LinkedIn matching a keyword and location?
  - id: linkedinJobsJob
    intent: Scrape a LinkedIn job posting
    question: How do I scrape the full details of one LinkedIn job listing?
  - id: linkedinCompany
    intent: Scrape a LinkedIn company page
    question: How do I scrape a company's LinkedIn page for its overview and employees?
  - id: linkedinProfile
    intent: Scrape a public LinkedIn profile
    question: How do I scrape a public person's LinkedIn profile?
  - id: linkedinPosts
    intent: Scrape public posts from a person or company
    question: How do I scrape the public posts a person or company has shared?
  - id: linkedinAdsSearch
    intent: Search the LinkedIn ad library
    question: How do I search ads in the LinkedIn ad library by keyword?
  - id: linkedinAdsAd
    intent: Scrape a LinkedIn ad's details
    question: How do I scrape the full details of one LinkedIn ad?
  phrasing_ops: 7
  slug: stophy-dev-linked-in-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/stophy-dev/capabilities/stophy-dev-capability-edges.yml
  title: stophy-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/stophy-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stophy-dev/agentic-access/stophy-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stophy-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stophy-dev/rules/stophy-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stophy-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stophy-dev/json-ld/stophy-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stophy-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/stophy-dev/vocabulary/stophy-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stophy-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stophy-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stophy-dev/data-model/stophy-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stophy-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/stophy-dev/security/stophy-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stophy-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stophy-dev/authentication/stophy-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stophy-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/stophy-dev/errors/stophy-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stophy-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stophy-dev/conformance/stophy-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stophy-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stophy-dev/llms/stophy-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stophy-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/stophy-dev/a2a/stophy-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stophy-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/stophy-dev/mcp/stophy-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stophy-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stophy-dev/well-known/stophy-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stophy-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/stophy-dev/well-known/stophy-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stophy-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stophy-dev/hosts/stophy-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stophy-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stophy-dev/vendors/stophy-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stophy-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/stophy-dev/packages/stophy-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/stophy-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/stophy-dev/packages/stophy-dev-packages.yml
  title: ''
  type: Packages
  url: packages/stophy-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stophy.dev/tos
- group: start
  title: ''
  type: Sandbox
  url: https://stophy.dev/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://stophy.dev/changelog
- group: start
  title: ''
  type: SignUp
  url: https://stophy.dev/signup
- group: auth
  href: https://artifacts.apis.io/stophy-dev/security/stophy-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stophy-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stophy-dev/security/stophy-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stophy-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stophy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stophy.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stophy.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stophy.dev/quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://stophy.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stophydotdev
- group: commercial
  title: ''
  type: Pricing
  url: https://stophy.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stophy.dev/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/stophydotdev
- group: commercial
  href: https://artifacts.apis.io/stophy-dev/terms/stophy-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stophy-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stophy-dev/privacy/stophy-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stophy-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stophy-dev/eligibility/stophy-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stophy-dev-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stophydotdev/stophy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.stophy.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.stophy.dev/.well-known/skills/index.json
created: '2026-10-31'
description: Stophy provides a powerful web scraping API tailored for AI agents, enabling searches across the web, news, images, scholarly articles, and patents. It aggregates data from platforms like Google, YouTube, Reddit, Instagram, TikTok, Amazon, Zillow, and many more, delivering structured results with citations. Users can start with a free credit allowance and pay per use, with no subscription required. The service emphasizes ease of integration via TypeScript, Python, cURL, and a CLI, supporting pagination, error handling, and rate limits.
image: https://stophy.dev/logo.png
json_schemas:
- name: EndpointCatalog
  property_count: 2
  slug: stophy-dev-endpoint-catalog
jsonld:
- class_count: 2
  name: Stophy Dev Context
  property_count: 4
  slug: stophy-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.stophy.dev.
  name: stophy-dev MCP Server
  slug: stophy-dev-mcp-yml
modified: '2026-10-31'
name: stophy-dev
nav: Providers
network: true
overview: 'stophy-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Airbnb API, Amazon API, Booking API, and 29 more. Tagged areas include Company, Web Scraping, AI Agents, SERP, and Data Extraction.


  The stophy-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stophy-dev''s developer surface includes authentication, sandbox, changelog, signup flow, documentation, API reference, getting-started guide, and 34 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: stophy-dev API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 9
  slug: stophy-dev-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.27
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stophy-dev/stophy-dev-2026-11-03T143947.png
security:
- kind: authentication
  name: stophy-dev Authentication
  slug: stophy-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: stophy-dev Domain Security
  slug: stophy-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: stophy-dev Vulnerability Disclosure
  slug: stophy-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-web
  slug: stophy-dev-search-web
  url: https://artifacts.apis.io/stophy-dev/skills/stophy-dev-search-web.md
slug: stophy-dev
tags:
- Company
- Web Scraping
- AI Agents
- SERP
- Data Extraction
website: https://stophy.dev/
---
