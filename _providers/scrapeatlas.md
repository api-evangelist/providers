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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: OD. Media & Technology Agentic Access
  operation_count: 371
  slug: scrapeatlas-agentic-access
  summary_line: 371 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read your account’s recorded API usage and request activity.
  name: OD. Media & Technology Account usage API
  phrasing_intents:
  - id: accountUsage
    intent: Get daily request and error totals per platform
    question: How many requests and errors has my account made each day?
  - id: accountActivity
    intent: List account request activity
    question: What requests has my account made recently?
  phrasing_ops: 2
  slug: scrapeatlas-account-usage-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read public Amazon creator storefronts, products, reviews, sellers, search, best sellers and deals.
  name: OD. Media & Technology Amazon API
  phrasing_intents:
  - id: amazonShop
    intent: Get a creator's Amazon shop
    question: How do I read a public Amazon creator storefront?
  - id: amazonProduct
    intent: Get a product's details from its ASIN
    question: What is the price, rating and availability of an Amazon product?
  - id: amazonReviews
    intent: Get a product's customer reviews
    question: What do customers say about a product, and how many helpful votes did each review get?
  - id: amazonSellers
    intent: Get the buy-box offer for a product
    question: Who is selling a product and what price are they offering?
  - id: amazonProductSearch
    intent: Search Amazon products
    question: What products come up when I search a keyword on Amazon?
  - id: amazonBestSellers
    intent: Get Amazon's best-selling products in a category
    question: What are the top-selling products in a category?
  - id: amazonDeals
    intent: Get current Amazon deals
    question: What deals are currently running on Amazon?
  - id: amazonSeller
    intent: Get an Amazon seller's profile
    question: What is a seller's lifetime feedback rating and count?
  phrasing_ops: 8
  slug: scrapeatlas-amazon-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Bluesky profiles, paginated account feeds, post conversations, and batches of selected profiles or posts.
  name: OD. Media & Technology Bluesky API
  phrasing_intents:
  - id: blueskyProfile
    intent: Get a Bluesky profile by handle
    question: How do I get a Bluesky user's profile, bio and follower count by handle?
  - id: blueskyPosts
    intent: Get a Bluesky user's posts
    question: How do I fetch the latest public posts from a Bluesky handle?
  - id: blueskyPost
    intent: Get a Bluesky post by URL
    question: How do I fetch a single Bluesky post and its replies from a bsky.app URL?
  - id: blueskyProfilesBatch
    intent: Look up several Bluesky profiles at once
    question: How do I fetch public profiles for a batch of Bluesky handles in one request?
  - id: blueskyPostsBatch
    intent: Look up several Bluesky posts at once
    question: How do I fetch up to 25 Bluesky post views in a single request?
  phrasing_ops: 5
  slug: scrapeatlas-bluesky-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Cosmos profiles, elements, collections and keyword search results.
  name: OD. Media & Technology Cosmos API
  phrasing_intents:
  - id: cosmosProfile
    intent: Get a Cosmos profile
    question: How do I get a Cosmos user's bio, image and audience counts?
  - id: cosmosUserPosts
    intent: Browse a Cosmos curator's saved elements
    question: How do I see the media and product metadata a Cosmos curator has saved?
  - id: cosmosUserClusters
    intent: Browse a Cosmos curator's collections
    question: How do I list the public collections a Cosmos curator has?
  - id: cosmosPost
    intent: Get a Cosmos element
    question: How do I read the content and media of a Cosmos element from its URL?
  - id: cosmosCluster
    intent: Get a Cosmos collection
    question: How do I read the elements and followers of a Cosmos collection?
  - id: cosmosClusterPosts
    intent: Browse a Cosmos collection's elements
    question: How do I see every element saved in a Cosmos collection?
  - id: cosmosSearch
    intent: Search Cosmos elements
    question: How do I search Cosmos for visual references by keyword?
  phrasing_ops: 7
  slug: scrapeatlas-cosmos-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read public Couchsurfing member profiles, community events, city event listings, location search and the hosts and travelers of a city with source fields preserved.
  name: OD. Media & Technology Couchsurfing API
  phrasing_intents:
  - id: couchsurfingProfile
    intent: Get a Couchsurfing profile
    question: How do I get a Couchsurfing member's profile by handle?
  - id: couchsurfingEvent
    intent: Get a Couchsurfing event
    question: How do I retrieve a Couchsurfing community event by its URL?
  - id: couchsurfingEvents
    intent: List upcoming Couchsurfing events in a location
    question: What events are happening in a city on Couchsurfing?
  - id: couchsurfingLocations
    intent: Search Couchsurfing locations by name
    question: How do I find Couchsurfing cities and countries by name?
  - id: couchsurfingHosts
    intent: Search Couchsurfing hosts in a location
    question: Which Couchsurfing hosts in a location allow pets or wheelchair access?
  - id: couchsurfingTravelers
    intent: List travelers with trips to a location
    question: Which Couchsurfing travelers are visiting a city on an upcoming trip?
  phrasing_ops: 6
  slug: scrapeatlas-couchsurfing-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: The Dashboard API from OD. Media & Technology — 3 operation(s) for dashboard.
  name: OD. Media & Technology Dashboard API
  phrasing_intents:
  - id: billingCheckout
    intent: Buy a credit pack through Stripe Checkout
    question: How do I buy 10k credits through Stripe Checkout?
  - id: referralDashboard
    intent: Open the partner referral dashboard
    question: How do I open the partner dashboard after signing up?
  - id: referralSignup
    intent: Attribute a verified signup to a referral visit
    question: How do I attribute a signup to a referral visit?
  phrasing_ops: 3
  slug: scrapeatlas-dashboard-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve Depop shops, selling and sold listings, reviews and full product details with pricing components, shipping promotions and image formats. Search products by brand and size, find sellers, and l
  name: OD. Media & Technology Depop API
  phrasing_intents:
  - id: depopShop
    intent: Get a Depop seller's shop profile
    question: What does a Depop seller's shop profile include, like bio and follower counts?
  - id: depopShopProducts
    intent: List a Depop shop's items for sale
    question: What items are a Depop seller currently offering for sale?
  - id: depopShopSold
    intent: List a Depop shop's sold items
    question: Which items has a Depop seller sold recently?
  - id: depopShopReviews
    intent: List a Depop seller's reviews
    question: What feedback has a Depop seller received as a buyer or seller?
  - id: depopProduct
    intent: Get a Depop product listing
    question: What are the prices, shipping and material details of a Depop item?
  - id: depopProductSimilar
    intent: Get similar Depop products
    question: What similar items does Depop recommend for a product?
  - id: depopSearch
    intent: Search Depop products
    question: How do I find Depop items by keyword, price or brand?
  - id: depopSearchUsers
    intent: Find Depop sellers by keyword
    question: Which Depop seller accounts match a search term?
  phrasing_ops: 12
  slug: scrapeatlas-depop-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve Dribbble designer profiles, portfolio shots and public collections.
  name: OD. Media & Technology Dribbble API
  phrasing_intents:
  - id: dribbbleProfile
    intent: Get a Dribbble profile
    question: What headline, skills and languages does a Dribbble designer show?
  - id: dribbbleShots
    intent: List a Dribbble user's shots
    question: What shots has a Dribbble designer posted?
  - id: dribbbleCollections
    intent: List a Dribbble user's collections
    question: What collections has a Dribbble designer created?
  - id: dribbbleCollection
    intent: Get a Dribbble collection
    question: What shots are in a particular Dribbble collection?
  phrasing_ops: 4
  slug: scrapeatlas-dribbble-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Etsy shop profiles, shop listings, shop reviews, full listing pages, listing reviews, similar listings, search results and search suggestions as structured JSON with prices pinned to a
  name: OD. Media & Technology Etsy API
  phrasing_intents:
  - id: etsyShop
    intent: Get an Etsy shop profile
    question: What is a shop's headline, location and star seller status?
  - id: etsyShopListings
    intent: List an Etsy shop's items
    question: What items are in an Etsy shop?
  - id: etsyShopReviews
    intent: List an Etsy shop's reviews
    question: What do buyers say about an Etsy shop?
  - id: etsyListing
    intent: Get an Etsy listing
    question: What does a single Etsy listing show?
  - id: etsyListingReviews
    intent: Get an Etsy listing's reviews
    question: What do buyers say about one listing?
  - id: etsyListingSimilar
    intent: Get similar Etsy listings
    question: What does Etsy recommend next to a listing?
  - id: etsySearch
    intent: Search Etsy listings
    question: What listings match a search?
  - id: etsySearchSuggestions
    intent: Get Etsy search suggestions
    question: What does Etsy autocomplete when I start typing a search?
  phrasing_ops: 8
  slug: scrapeatlas-etsy-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Public Facebook profiles, posts, reels, photos, comments, groups and hashtag posts.
  name: OD. Media & Technology Facebook API
  phrasing_intents:
  - id: facebookProfile
    intent: Get a public Facebook profile
    question: How do I get the public profile of a Facebook page or person?
  - id: facebookProfileReels
    intent: List a Facebook profile's reels
    question: How do I get the reels a Facebook page has posted?
  - id: facebookProfilePhotos
    intent: List a Facebook profile's photos
    question: How do I get the photos a Facebook page has posted?
  - id: facebookProfilePosts
    intent: List a Facebook profile's feed posts
    question: How do I get the feed posts of a Facebook page?
  - id: facebookPost
    intent: Get a Facebook post or reel
    question: How do I get the full text, media and engagement of a single Facebook post?
  - id: facebookPostComments
    intent: List comments on a Facebook post
    question: How do I read the top-level comments on a Facebook post?
  - id: facebookPostCommentReplies
    intent: Expand replies to a Facebook comment
    question: How do I read the replies to a comment on a Facebook post?
  - id: facebookGroup
    intent: Get a public Facebook group
    question: How do I get the summary and activity of a public Facebook group?
  phrasing_ops: 10
  slug: scrapeatlas-facebook-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Public Facebook page events, city discovery, event search and event details.
  name: OD. Media & Technology Facebook Events API
  phrasing_intents:
  - id: facebookProfileEvents
    intent: List events published by a Facebook page
    question: How do I get the events a public Facebook page has posted?
  - id: facebookEventsList
    intent: Explore events in a city
    question: What events are happening in a city right now?
  - id: facebookEventsSearch
    intent: Search public Facebook events
    question: How do I find public Facebook events about a keyword in a city?
  - id: facebookEventDetails
    intent: Get details of one public Facebook event
    question: How do I get the schedule, venue and attendance for a public Facebook event?
  phrasing_ops: 4
  slug: scrapeatlas-facebook-events-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Public Facebook Marketplace location search, filtered listings, category browsing and item details.
  name: OD. Media & Technology Facebook Marketplace API
  phrasing_intents:
  - id: facebookMarketplaceLocationSearch
    intent: Resolve a Marketplace location
    question: How do I turn a city name into coordinates for Marketplace searches?
  - id: facebookMarketplaceSearch
    intent: Search Marketplace listings
    question: How do I search Facebook Marketplace listings by keyword and coordinates?
  - id: facebookMarketplaceCategories
    intent: List Marketplace categories
    question: What are the top-level categories on Facebook Marketplace?
  - id: facebookMarketplaceCategory
    intent: Browse a Marketplace category
    question: How do I browse a Marketplace category at specific coordinates?
  - id: facebookMarketplaceItem
    intent: Get a Marketplace listing
    question: How do I fetch the details of one Marketplace listing?
  phrasing_ops: 5
  slug: scrapeatlas-facebook-marketplace-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: GitHub search, profiles, repositories, trending projects, pull-request sections, code activity and repository reports.
  name: OD. Media & Technology GitHub API
  phrasing_intents:
  - id: githubUser
    intent: Get a GitHub user or organization profile
    question: How do I get a GitHub profile with its biography, location and account age?
  - id: githubUserRepositories
    intent: List a GitHub user's public repositories
    question: Which public repositories does a GitHub user own?
  - id: githubPullRequests
    intent: List a GitHub user's authored pull requests
    question: How many pull requests has a GitHub user authored?
  - id: githubConnections
    intent: List a GitHub user's followers or following
    question: Who is following a GitHub user or who is a user following?
  - id: githubContributions
    intent: Get a GitHub user's contribution calendar
    question: How many commits did a GitHub user make each day of a year?
  - id: githubRepository
    intent: Get a GitHub repository's details
    question: What are the stars, forks and license of a GitHub repository?
  - id: githubTrending
    intent: Find trending GitHub repositories or developers
    question: Which repositories are trending in a given programming language?
  - id: githubReleases
    intent: Get a GitHub repository's releases and tags
    question: What releases and tags exist for a repository?
  phrasing_ops: 16
  slug: scrapeatlas-github-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read the ranked Hacker News front page, search stories and comments by relevance or date, retrieve a story, read its comment tree, and look up user profiles.
  name: OD. Media & Technology Hacker News API
  phrasing_intents:
  - id: hackernewsSearch
    intent: Search Hacker News stories and comments
    question: How do I find Hacker News stories about a given topic?
  - id: hackernewsStories
    intent: List Hacker News ranked story IDs
    question: What are the top Hacker News stories right now?
  - id: hackernewsStory
    intent: Get a Hacker News story or comment
    question: How do I read the full text of a Hacker News story?
  - id: hackernewsStoryComments
    intent: Get the comment tree of a Hacker News story
    question: How do I read the full comment thread under a Hacker News story?
  - id: hackernewsProfile
    intent: Get a Hacker News user profile
    question: What is a Hacker News user's karma and account age?
  phrasing_ops: 5
  slug: scrapeatlas-hacker-news-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Instagram profiles, posts and reels feeds, single posts and reels, first-page comments, highlight albums and exact post counts as Instagram's own web client receives them, without an a
  name: OD. Media & Technology Instagram API
  phrasing_intents:
  - id: instagramProfile
    intent: Get a public Instagram profile
    question: How do I get the bio, follower count and profile picture of an Instagram account?
  - id: instagramBasicProfile
    intent: Get Instagram user fields at the top level
    question: Can I get an Instagram user's fields at the top level instead of nested?
  - id: instagramProfilePostCount
    intent: Read an Instagram profile's post count
    question: How many posts does an Instagram profile show?
  - id: instagramUserPosts
    intent: List an Instagram user's public posts
    question: How do I list all public photos and videos a profile has posted?
  - id: instagramUserReels
    intent: List an Instagram user's reels
    question: What reels has an Instagram profile posted recently?
  - id: instagramPost
    intent: Get an Instagram post or reel
    question: How do I get the media URLs, caption and engagement for an Instagram post?
  - id: instagramPostComments
    intent: List comments on an Instagram post
    question: How do I read the comments on a public Instagram post?
  - id: instagramUserHighlights
    intent: List an Instagram user's story highlights
    question: Which story highlight albums does an Instagram profile have?
  phrasing_ops: 8
  slug: scrapeatlas-instagram-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search Kalshi prediction markets and read markets, events, series, order books, trades and price history, plus public trader profiles, comments and the leaderboard.
  name: OD. Media & Technology Kalshi API
  phrasing_intents:
  - id: kalshiSearch
    intent: Search Kalshi events and markets
    question: How do I find Kalshi events about a keyword like inflation?
  - id: kalshiMarkets
    intent: List Kalshi markets
    question: What markets are open for a particular event?
  - id: kalshiMarket
    intent: Get one Kalshi market
    question: What are the Yes and No bid and ask prices for a market?
  - id: kalshiEvents
    intent: List Kalshi events
    question: Which events are open or settled right now?
  - id: kalshiEvent
    intent: Get a Kalshi event and its markets
    question: What does one Kalshi event cover, and what are its markets?
  - id: kalshiSeries
    intent: Get a Kalshi series
    question: What are the contract terms and settlement sources of a series?
  - id: kalshiOrderbook
    intent: Get the order book of a market
    question: What resting bids and asks does a market have?
  - id: kalshiTrades
    intent: List trades of a market
    question: What trades have executed in a market recently?
  phrasing_ops: 12
  slug: scrapeatlas-kalshi-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve a public Kick clip with media URLs, counts, timestamps, category, creator, and channel details.
  name: OD. Media & Technology Kick API
  phrasing_intents:
  - id: kickClip
    intent: Get a Kick clip's metadata
    question: How do I get the current view and like counts for a Kick clip?
  phrasing_ops: 1
  slug: scrapeatlas-kick-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve creator profiles, social accounts, and rich links from public Komi pages.
  name: OD. Media & Technology Komi API
  phrasing_intents:
  - id: komiProfile
    intent: Get a Komi profile
    question: How do I get a Komi profile's data from its URL?
  phrasing_ops: 1
  slug: scrapeatlas-komi-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Kwai profiles, paginated user posts and individual video posts.
  name: OD. Media & Technology Kwai API
  phrasing_intents:
  - id: kwaiProfile
    intent: Get a Kwai profile
    question: What public metadata and follower counts does a Kwai profile expose?
  - id: kwaiPosts
    intent: Get a Kwai user's posts
    question: How do I pull a Kwai user's public feed?
  - id: kwaiPost
    intent: Get a Kwai video post
    question: How do I fetch the music and tags on a Kwai video?
  phrasing_ops: 3
  slug: scrapeatlas-kwai-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search LinkedIn ads and retrieve creative and transparency details.
  name: OD. Media & Technology LinkedIn Ads Library API
  phrasing_intents:
  - id: linkedinAdsSearch
    intent: Search ads in the public library
    question: How do I find ads that mention a keyword in the public library?
  - id: linkedinAdsAd
    intent: Get one ad's details
    question: How do I see the creative and targeting of a single ad?
  - id: linkedinAdsLibrarySearch
    intent: Search ads in the unified library
    question: How do I search the unified ad library for a company's ads?
  - id: linkedinAdsLibraryAd
    intent: Get one ad from the unified library
    question: How do I get a single ad's creative and impressions from the unified library?
  phrasing_ops: 4
  slug: scrapeatlas-linkedin-ads-library-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve a public Linkme profile with grouped contact links, social links, and page settings.
  name: OD. Media & Technology Linkme API
  phrasing_intents:
  - id: linkmeProfile
    intent: Get a public Linkme profile
    question: How do I get the public profile behind a link.me URL?
  phrasing_ops: 1
  slug: scrapeatlas-linkme-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve profiles, product collections and a paginated creator directory.
  name: OD. Media & Technology Linktree API
  phrasing_intents:
  - id: linktreeProfile
    intent: Get a Linktree profile
    question: How do I get the display name, verification and links from a Linktree profile?
  - id: linktreeShop
    intent: Get a Linktree shop
    question: How do I get the products and collections on a Linktree shop?
  - id: linktreeDirectory
    intent: Browse the Linktree creator directory
    question: How do I find Linktree creators in a category?
  phrasing_ops: 3
  slug: scrapeatlas-linktree-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve a public Lnk.Bio page's identity, social icons and published links in one request.
  name: OD. Media & Technology Lnk.Bio API
  phrasing_intents:
  - id: linkbioProfile
    intent: Get a Lnk.Bio page
    question: How do I scrape the links from a Lnk.Bio profile page?
  phrasing_ops: 1
  slug: scrapeatlas-lnk-bio-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Mastodon profiles, posts, replies, boosts and favourites, followers, hashtags, search, trends and server details.
  name: OD. Media & Technology Mastodon API
  phrasing_intents:
  - id: mastodonProfile
    intent: Get a Mastodon account profile
    question: What are the bio, follower count and profile fields of a Mastodon account?
  - id: mastodonUserPosts
    intent: Get a Mastodon user's public posts
    question: What are the latest public posts and boosts from a Mastodon account?
  - id: mastodonUserConnections
    intent: Get Mastodon followers or following
    question: Who follows a Mastodon account or who is it following?
  - id: mastodonPost
    intent: Get a Mastodon post
    question: What does a specific public Mastodon post contain, with media and poll?
  - id: mastodonPostReplies
    intent: Get replies to a Mastodon post
    question: What replies have been posted to a Mastodon post?
  - id: mastodonPostInteractions
    intent: List who boosted or favourited a Mastodon post
    question: Which accounts boosted a particular public Mastodon post?
  - id: mastodonHashtag
    intent: Get posts with a Mastodon hashtag
    question: What public posts are using a given hashtag?
  - id: mastodonSearch
    intent: Search Mastodon accounts and hashtags
    question: How do I find Mastodon accounts or hashtags by keyword?
  phrasing_ops: 10
  slug: scrapeatlas-mastodon-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: The MCP OAuth API from OD. Media & Technology — 10 operation(s) for mcp oauth.
  name: OD. Media & Technology MCP OAuth API
  phrasing_intents:
  - id: mcpOAuthResource
    intent: Discover the MCP protected resource
    question: Where is the MCP protected resource endpoint?
  - id: mcpOAuthResourceRoot
    intent: Discover the MCP resource root
    question: What is the root MCP resource location?
  - id: mcpOAuthMetadata
    intent: Discover OAuth endpoints
    question: Where are the OAuth registration, authorization, token and revocation endpoints?
  - id: mcpOAuthMetadataPath
    intent: Discover OAuth endpoints from the MCP path
    question: Can I discover OAuth endpoints through the MCP path?
  - id: mcpOAuthRegister
    intent: Register an MCP client
    question: How do I register an MCP client with redirect URIs?
  - id: mcpOAuthAuthorize
    intent: Start browser authorization with PKCE
    question: How do I start browser authorization with PKCE for an MCP client?
  - id: mcpOAuthRequest
    intent: Read an authorization request
    question: What permissions did an authorization request ask for?
  - id: mcpOAuthDecision
    intent: Approve or decline an authorization request
    question: How do I approve an MCP authorization request?
  phrasing_ops: 10
  slug: scrapeatlas-mcp-oauth-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Public Medium stories, profiles, publications and reading lists.
  name: OD. Media & Technology Medium API
  phrasing_intents:
  - id: mediumProfile
    intent: Get a Medium writer profile
    question: What are the follower and following counts of a Medium writer?
  - id: mediumProfilePosts
    intent: List a Medium writer's stories
    question: How many stories has a Medium writer published?
  - id: mediumPublication
    intent: Get a Medium publication
    question: What are the subscriber counts of a Medium publication?
  - id: mediumPublicationPosts
    intent: List a Medium publication's stories
    question: Which stories are published in a Medium publication?
  - id: mediumPost
    intent: Get a Medium story
    question: How long does a Medium story take to read and how many claps does it have?
  - id: mediumPostResponses
    intent: List a Medium story's responses
    question: Who has responded to a Medium story and what did they write?
  - id: mediumTagPosts
    intent: List Medium stories by topic
    question: What stories are tagged with a given Medium topic?
  - id: mediumSearch
    intent: Search Medium stories and profiles
    question: Can I search Medium for stories about a keyword?
  phrasing_ops: 12
  slug: scrapeatlas-medium-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search and filter events and groups, page through calendars, and discover locations and categories.
  name: OD. Media & Technology Meetup API
  phrasing_intents:
  - id: meetupGroup
    intent: Get a Meetup group
    question: How do I get the metadata and upcoming events of a Meetup group?
  - id: meetupEvent
    intent: Get a Meetup event
    question: How do I get the date, venue and RSVP count for one Meetup event?
  - id: meetupSearch
    intent: Search Meetup events
    question: Which events near a location match a keyword?
  - id: meetupProfile
    intent: Get a Meetup member summary
    question: How do I get a public member's name, photo and roles from a group or event page?
  - id: meetupGroupSearch
    intent: Search Meetup groups
    question: Which Meetup groups exist near a location?
  - id: meetupGroupEvents
    intent: List a Meetup group's events
    question: What events are coming up or have happened in a group?
  - id: meetupLocations
    intent: Look up Meetup locations
    question: What location slugs can I use for Meetup searches?
  - id: meetupCategories
    intent: List Meetup categories
    question: What category names and IDs can I filter events and groups by?
  phrasing_ops: 8
  slug: scrapeatlas-meetup-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search ads and advertisers, retrieve ad creatives, and list a company’s ads.
  name: OD. Media & Technology Meta Ads Library API
  phrasing_intents:
  - id: metaAdsSearchGet
    intent: Search Facebook ads in the ad library
    question: How do I find Facebook ads by keyword in the ad library?
  - id: metaAdsSearchPost
    intent: Search Facebook ads with a POST body
    question: Can I POST a search body to find Facebook ads instead of using query parameters?
  - id: metaAdsAdGet
    intent: Get details of one Facebook ad
    question: How do I look up a single Facebook ad by its archive ID?
  - id: metaAdsCompaniesGet
    intent: Find advertisers in the ad library
    question: How do I find Facebook advertisers by name in the ad library?
  - id: metaAdsCompanyAdsGet
    intent: List an advertiser's ads
    question: How do I see all the ads run by a particular Facebook advertiser?
  - id: metaAdsCompanyAdsPost
    intent: List an advertiser's ads with a POST body
    question: Can I POST an advertiser name to get their ads instead of using query parameters?
  - id: metaAdsArchiveCompanyAdsPost
    intent: Walk the compact advertiser ad archive
    question: How do I walk the normalized compact archive of an advertiser's ads?
  - id: metaAdsTranscriptGet
    intent: Get a Facebook ad's video transcript
    question: How do I get the plain-text transcript of a Facebook ad's video?
  phrasing_ops: 8
  slug: scrapeatlas-meta-ads-library-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve a public Pillar creator profile, social links, link click counts, and featured products.
  name: OD. Media & Technology Pillar API
  phrasing_intents:
  - id: pillarProfile
    intent: Get a Pillar profile
    question: How do I pull a Pillar profile by its URL?
  phrasing_ops: 1
  slug: scrapeatlas-pillar-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search pins, boards, users and suggestions, retrieve pins, related pins, profiles, user pins, boards and board pins, and count URL saves.
  name: OD. Media & Technology Pinterest API
  phrasing_intents:
  - id: pinterestSearch
    intent: Search public pins for a keyword
    question: How do I find pins on a given keyword?
  - id: pinterestSearchBoards
    intent: Search public boards for a keyword
    question: Can I find boards by keyword?
  - id: pinterestSearchUsers
    intent: Search public Pinterest accounts for a keyword
    question: How do I find a Pinterest user by name?
  - id: pinterestSearchSuggestions
    intent: Get search suggestions for a keyword
    question: What autocomplete suggestions does Pinterest offer for a partial keyword?
  - id: pinterestPin
    intent: Get a public pin's full details
    question: How do I see the full details of a Pinterest pin?
  - id: pinterestPinMetadata
    intent: Get a pin's metadata
    question: Can I get just the metadata of a pin without its full details?
  - id: pinterestPinRelated
    intent: Get pins Pinterest recommends alongside a pin
    question: What pins does Pinterest suggest as similar to a given pin?
  - id: pinterestProfile
    intent: Get a Pinterest profile by username
    question: How do I look up a Pinterest user's profile?
  phrasing_ops: 13
  slug: scrapeatlas-pinterest-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search Polymarket and read events, markets, order books, price history, trades, comments, trader profiles, positions, activity, holders and the leaderboard.
  name: OD. Media & Technology Polymarket API
  phrasing_intents:
  - id: polymarketSearch
    intent: Search Polymarket events and profiles
    question: How do I find Polymarket events about a given keyword?
  - id: polymarketEvents
    intent: List Polymarket events
    question: Which Polymarket events have the most volume?
  - id: polymarketEvent
    intent: Get a Polymarket event
    question: What are the rules and markets of a Polymarket event?
  - id: polymarketMarket
    intent: Get a Polymarket market
    question: What are the prices and token IDs of a Polymarket market's outcomes?
  - id: polymarketOrderbook
    intent: Get a Polymarket order book for an outcome
    question: What are the best bid and ask levels for a Polymarket outcome token?
  - id: polymarketPriceHistory
    intent: Get Polymarket price history for an outcome
    question: How has the price of a Polymarket outcome token changed over time?
  - id: polymarketTrades
    intent: List Polymarket trades
    question: Who has been buying and selling a Polymarket market recently?
  - id: polymarketComments
    intent: List Polymarket comments on an event
    question: What are traders saying about a Polymarket event?
  phrasing_ops: 13
  slug: scrapeatlas-polymarket-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read Product Hunt launches and leaderboards, products with reviews, alternatives and makers, launch and forum comment threads, topics, categories, search, profiles and stories.
  name: OD. Media & Technology Product Hunt API
  phrasing_intents:
  - id: producthuntLaunches
    intent: List Product Hunt launches and leaderboards
    question: Which products launched on Product Hunt this week?
  - id: producthuntProduct
    intent: Get a Product Hunt product
    question: What is the tagline and description of a Product Hunt product?
  - id: producthuntPost
    intent: Get a Product Hunt launch
    question: What are the votes, score and comments on a Product Hunt launch?
  - id: producthuntComments
    intent: List Product Hunt comments
    question: What are the comments on a Product Hunt launch?
  - id: producthuntSearch
    intent: Search Product Hunt
    question: Can I search Product Hunt for a keyword across products and launches?
  - id: producthuntTopics
    intent: List or get Product Hunt topics
    question: What topics exist on Product Hunt and how many followers do they have?
  - id: producthuntCategories
    intent: List or get Product Hunt categories
    question: What product categories does Product Hunt have?
  - id: producthuntForum
    intent: Get a Product Hunt forum or discussion
    question: What threads are in a Product Hunt community forum?
  phrasing_ops: 10
  slug: scrapeatlas-product-hunt-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Quora questions with their embedded answers, single answers, profiles, topics and spaces as structured JSON, and discover questions, answers, posts, profiles, spaces and topics by keyw
  name: OD. Media & Technology Quora API
  phrasing_intents:
  - id: quoraQuestion
    intent: Get a Quora question with its answers
    question: How do I read a Quora question along with all its answers ranked?
  - id: quoraAnswer
    intent: Get a Quora answer
    question: Can I read the full rich-text answer with images and links?
  - id: quoraProfile
    intent: Get a Quora profile
    question: How do I read a public Quora profile with its follower count and expertise?
  - id: quoraTopic
    intent: Get a Quora topic
    question: How do I read a Quora topic page with its follower count?
  - id: quoraSpace
    intent: Get a Quora space
    question: How do I read a Quora space's home page with its contributors?
  - id: quoraSearch
    intent: Search Quora questions
    question: Can I search Quora questions by keyword and sort them by recency?
  - id: quoraAnswers
    intent: Search Quora answers
    question: Can I search public Quora answers by keyword and get them ranked?
  - id: quoraPosts
    intent: Search Quora space posts
    question: How do I search posts from a Quora space by keyword?
  phrasing_ops: 11
  slug: scrapeatlas-quora-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search discussions and communities, retrieve profiles and activity, and read posts and comments.
  name: OD. Media & Technology Reddit API
  phrasing_intents:
  - id: redditDetails
    intent: Get a subreddit's metadata and metrics
    question: What are the rules, images and weekly metrics of a subreddit?
  - id: redditPosts
    intent: List a subreddit's public posts
    question: How do I get the newest posts from a subreddit?
  - id: redditSubredditSearch
    intent: Search a subreddit's posts, comments and media
    question: Can I search a subreddit's posts and comments together?
  - id: redditPost
    intent: Get a Reddit post's details
    question: How do I read the full details of a Reddit post from its URL?
  - id: redditGetComments
    intent: Read a post's comments
    question: How do I fetch the comments on a Reddit post?
  - id: redditTranscript
    intent: Get captions for a Reddit video post
    question: Can I get the captions of a video posted on Reddit?
  - id: redditGlobalSearch
    intent: Search Reddit posts and comments globally
    question: How do I search Reddit posts and comments across the whole platform?
  - id: redditCommunitySearch
    intent: Find public Reddit communities by topic
    question: How do I discover public Reddit communities about a given topic?
  phrasing_ops: 11
  slug: scrapeatlas-reddit-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search public Rumble videos and retrieve paginated channel video listings.
  name: OD. Media & Technology Rumble API
  phrasing_intents:
  - id: rumbleSearch
    intent: Search Rumble videos by keyword
    question: How do I find Rumble videos about a given keyword?
  - id: rumbleChannelVideos
    intent: List videos from a Rumble channel
    question: How do I get the videos from a Rumble channel page?
  phrasing_ops: 2
  slug: scrapeatlas-rumble-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Discover communities, compare prices and reviews, and retrieve public members, posts, media, courses and events.
  name: OD. Media & Technology Skool API
  phrasing_intents:
  - id: skoolCommunity
    intent: Get a Skool community
    question: What are the prices, categories and owner of a Skool community?
  - id: skoolDiscovery
    intent: Discover Skool communities
    question: Which Skool communities exist around a keyword?
  - id: skoolCategories
    intent: List Skool discovery categories
    question: What category IDs can I use to discover communities?
  - id: skoolProfile
    intent: Get a Skool profile
    question: What does a Skool member's profile say about them?
  - id: skoolUserGroups
    intent: List a Skool user's communities
    question: Which communities does a Skool member belong to?
  - id: skoolPosts
    intent: Get a Skool community's posts
    question: What are the latest posts in a Skool community?
  - id: skoolPost
    intent: Get a Skool post
    question: What does a specific Skool post say, and who wrote it?
  - id: skoolCourses
    intent: List a Skool community's courses
    question: What courses are offered in a Skool community?
  phrasing_ops: 11
  slug: scrapeatlas-skool-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Snapchat profiles, stories, highlights, Spotlight videos and comments, feeds, Lenses, search results and topic collections.
  name: OD. Media & Technology Snapchat API
  phrasing_intents:
  - id: snapchatProfile
    intent: Get a Snapchat profile
    question: How many subscribers does a Snapchat user have?
  - id: snapchatSpotlight
    intent: Get a Spotlight video
    question: What sound and hashtags are on a public Spotlight video?
  - id: snapchatSpotlightComments
    intent: Get Spotlight comments
    question: Can I read the comments on a Spotlight video?
  - id: snapchatSpotlightFeed
    intent: Browse the Spotlight feed
    question: What videos are trending on Snapchat Spotlight?
  - id: snapchatLens
    intent: Get a Snapchat Lens
    question: Who created a public Snapchat Lens?
  - id: snapchatSearch
    intent: Search Snapchat content
    question: Can I search public Snapchat content and get Lens, Spotlight and topic results?
  - id: snapchatTopic
    intent: Get a topic collection
    question: What videos are in a public Snapchat topic collection?
  phrasing_ops: 7
  slug: scrapeatlas-snapchat-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Substack publications, posts, writer profiles, Notes and replies.
  name: OD. Media & Technology Substack API
  phrasing_intents:
  - id: substackPublication
    intent: Get a Substack publication
    question: How do I get the description, author and subscriber count of a Substack publication?
  - id: substackPosts
    intent: List a Substack publication's posts
    question: How do I list the posts of a Substack newsletter?
  - id: substackPost
    intent: Get a Substack post
    question: How do I read the full text of a Substack post?
  - id: substackPostComments
    intent: Get a Substack post's comments
    question: How do I read the comments on a Substack post?
  - id: substackProfile
    intent: Get a Substack writer profile
    question: How do I get a Substack writer's bio, audience counts and profile links?
  - id: substackSearch
    intent: Search Substack publications
    question: How do I find Substack newsletters by name or description?
  - id: substackProfileFeed
    intent: Get a Substack writer's activity feed
    question: How do I see the public posts and Notes a Substack writer has published?
  - id: substackNote
    intent: Get a Substack Note
    question: How do I read a public Substack Note?
  phrasing_ops: 10
  slug: scrapeatlas-substack-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve Telegram profiles, channel posts and individual messages.
  name: OD. Media & Technology Telegram API
  phrasing_intents:
  - id: telegramChannel
    intent: Get a Telegram channel's metadata
    question: How do I read the description and audience count of a public Telegram channel?
  - id: telegramProfile
    intent: Get a Telegram profile via /profile
    question: Is there a /profile endpoint for Telegram that returns metadata and audience counts?
  - id: telegramChannelPosts
    intent: Get posts from a Telegram channel
    question: How do I read the latest posts from a Telegram channel?
  - id: telegramProfilePosts
    intent: Get Telegram posts via /profile/posts
    question: Is there a /profile/posts endpoint for Telegram posts?
  - id: telegramPost
    intent: Get a Telegram post by permalink
    question: How do I read the text, reactions and media of a single Telegram post?
  phrasing_ops: 5
  slug: scrapeatlas-telegram-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Threads profiles, a profile's recent posts and replies, single posts with their replies and related posts, keyword search results, topic suggestions and account discovery, exactly as T
  name: OD. Media & Technology Threads API
  phrasing_intents:
  - id: threadsProfile
    intent: Get a Threads profile by handle
    question: How do I get the bio, follower count and profile pictures of a Threads user?
  - id: threadsUserPosts
    intent: List a Threads user's recent posts
    question: How do I read the latest public posts from a Threads account?
  - id: threadsUserReplies
    intent: List a Threads user's recent replies
    question: How do I see the replies a Threads user has posted?
  - id: threadsPost
    intent: Get a Threads post by permalink
    question: How do I read a public Threads post with its view count and replies?
  - id: threadsPostComments
    intent: List comments on a Threads post
    question: How do I read the public replies to a Threads post?
  - id: threadsSearch
    intent: Search public Threads posts
    question: How do I search public Threads posts by keyword?
  - id: threadsSearchUsers
    intent: Search public Threads accounts
    question: How do I find public Threads accounts by keyword?
  - id: threadsSearchTags
    intent: Suggest Threads topic tags
    question: How do I get suggested topic tags for a search term on Threads?
  phrasing_ops: 8
  slug: scrapeatlas-threads-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public TikTok profiles, videos and photo posts, captions, comments, followers, searches, hashtags, sounds and the trending feed as the JSON records TikTok's own web app receives, without an a
  name: OD. Media & Technology Tik Tok API
  phrasing_intents:
  - id: tiktokProfile
    intent: Get a TikTok profile
    question: How do I read a TikTok user's profile and stats from their handle?
  - id: tiktokProfileVideos
    intent: List a TikTok profile's videos
    question: How do I list a creator's videos sorted by popularity or oldest first?
  - id: tiktokVideo
    intent: Get one TikTok video or photo post
    question: How do I read the full record of a single TikTok video from its permalink?
  - id: tiktokVideoTranscript
    intent: Get a TikTok video's caption transcript
    question: How do I get the automatic captions for a TikTok video in a specific language?
  - id: tiktokVideoComments
    intent: List a TikTok video's comments
    question: How do I read the comments on a TikTok video?
  - id: tiktokCommentReplies
    intent: List replies to a TikTok comment
    question: How do I read the replies to one comment on a TikTok video?
  - id: tiktokUserFollowers
    intent: List a TikTok user's followers
    question: How do I get the accounts that follow a TikTok user?
  - id: tiktokUserFollowing
    intent: List the accounts a TikTok user follows
    question: Which accounts does a TikTok user follow?
  phrasing_ops: 18
  slug: scrapeatlas-tiktok-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public TikTok Shop products, related products and creator videos, store profiles and catalogues, keyword search results and embedded product reviews as structured JSON from the US storefront.
  name: OD. Media & Technology TikTok Shop API
  phrasing_intents:
  - id: tiktokShopProduct
    intent: Get a TikTok Shop product
    question: What are the categories, seller and price of a TikTok Shop product?
  - id: tiktokShopProductRelated
    intent: Get products a product recommends
    question: What does a product page recommend to buyers?
  - id: tiktokShopShopInfo
    intent: Get a TikTok Shop store profile
    question: What is a TikTok Shop store's rating and follower count?
  - id: tiktokShopShopProducts
    intent: List a TikTok Shop store's products
    question: What products does a TikTok Shop store sell?
  - id: tiktokShopShopSearch
    intent: Search TikTok Shop products
    question: Which products match a keyword on TikTok Shop?
  - id: tiktokShopProductReviews
    intent: Get a product's reviews
    question: What do buyers say about a TikTok Shop product?
  phrasing_ops: 6
  slug: scrapeatlas-tiktok-shop-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Tumblr blogs, posts, liked posts, followed blogs, communities, search results, tagged feeds and post interactions.
  name: OD. Media & Technology Tumblr API
  slug: scrapeatlas-tumblr-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve Twitch profiles, live status, individual videos, channel videos and clips, weekly schedules and clip details.
  name: OD. Media & Technology Twitch API
  slug: scrapeatlas-twitch-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Search Vinted listings and discover categories, item attributes, price breakdowns, member profiles, wardrobes, feedback and brands.
  name: OD. Media & Technology Vinted API
  slug: scrapeatlas-vinted-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Read public Whatnot sellers, shows, reviews, listings, search results and categories.
  name: OD. Media & Technology Whatnot API
  slug: scrapeatlas-whatnot-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public X (Twitter) profiles, a user's newest public tweets and highlights, single tweets, and communities and their posts exactly as X's own web client receives them, without an account.
  name: OD. Media & Technology X (Twitter) API
  slug: scrapeatlas-x-twitter-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public YouTube channels, their videos, Shorts, playlists, live streams and posts, video details, transcripts and inferred sponsors, search and suggestions, comments and replies, trending Shor
  name: OD. Media & Technology YouTube API
  slug: scrapeatlas-youtube-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Public LinkedIn profiles, company pages, company posts, posts, articles, video transcripts and keyword post search.
  name: OD. Media & Technology Linked In API
  phrasing_intents:
  - id: linkedinProfile
    intent: Get a public LinkedIn profile
    question: What does a person's public LinkedIn profile say about them?
  - id: linkedinCompany
    intent: Get a public company or school page
    question: What does a company's public LinkedIn page say about it?
  - id: linkedinCompanyPosts
    intent: List a company's public posts
    question: What has a company posted on LinkedIn recently?
  - id: linkedinSearchPosts
    intent: Search public LinkedIn posts
    question: Which public LinkedIn posts mention a keyword?
  - id: linkedinPost
    intent: Get a public post or article
    question: What does a public LinkedIn post say, with its images and comments?
  - id: linkedinPostTranscript
    intent: Get a video post's transcript
    question: Does a public LinkedIn video post have a transcript?
  phrasing_ops: 6
  slug: scrapeatlas-linked-in-api
- baseURL: https://api.scrapeatlas.com
  baseurl_source: declared
  description: Retrieve public Truth Social profiles, paginated user timelines and individual posts as unchanged source records with derived plain text.
  name: OD. Media & Technology Truthsocial API
  phrasing_intents:
  - id: truthsocialProfile
    intent: Get a Truth Social profile
    question: How do I pull the full public profile of a Truth Social account?
  - id: truthsocialPosts
    intent: Get a Truth Social user's posts
    question: How do I fetch the public timeline of a Truth Social account?
  - id: truthsocialPost
    intent: Get a Truth Social post by URL
    question: How do I fetch a single Truth Social post from its URL?
  phrasing_ops: 3
  slug: scrapeatlas-truthsocial-api
artifact_total: 123
common:
- group: other
  href: https://artifacts.apis.io/scrapeatlas/capabilities/scrapeatlas-capability-edges.yml
  title: OD. Media & Technology Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapeatlas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapeatlas/agentic-access/scrapeatlas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapeatlas-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scrapeatlas/rules/scrapeatlas-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapeatlas-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapeatlas/json-ld/scrapeatlas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapeatlas-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapeatlas/vocabulary/scrapeatlas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapeatlas-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapeatlas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapeatlas/data-model/scrapeatlas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapeatlas-data-model.yml
- group: build
  href: https://artifacts.apis.io/scrapeatlas/cli/scrapeatlas-cli.yml
  title: ''
  type: CLI
  url: cli/scrapeatlas-cli.yml
- group: design
  href: https://artifacts.apis.io/scrapeatlas/errors/scrapeatlas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapeatlas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapeatlas/conformance/scrapeatlas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapeatlas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapeatlas/well-known/scrapeatlas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapeatlas-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapeatlas/hosts/scrapeatlas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapeatlas-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapeatlas.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://scrapeatlas.com/signup/
- group: start
  title: ''
  type: Sandbox
  url: https://scrapeatlas.com/playground/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapeatlas.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrapeatlas.com/changelog/
- group: auth
  href: https://artifacts.apis.io/scrapeatlas/authentication/scrapeatlas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapeatlas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scrapeatlas/security/scrapeatlas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapeatlas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapeatlas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scrapeatlas.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://scrapeatlas.com/docs/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://scrapeatlas.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://scrapeatlas.com/contact/
- group: commercial
  href: https://artifacts.apis.io/scrapeatlas/terms/scrapeatlas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrapeatlas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrapeatlas/privacy/scrapeatlas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrapeatlas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scrapeatlas/eligibility/scrapeatlas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scrapeatlas-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scrapeatlas/data-license/scrapeatlas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scrapeatlas-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://scrapeatlas.com/mcp
  - status: 401
    url: https://api.scrapeatlas.com/mcp
  - status: 200
    url: https://scrapeatlas.com/
  reason: partner-login
  state: gated
created: '2026-10-18'
description: OD. Media & Technology provides a comprehensive Social Media Data API platform for developers and AI applications. It aggregates data from major social networks such as Instagram, TikTok, X (Twitter), Facebook, LinkedIn, Threads, Bluesky, Mastodon, Snapchat, Reddit, GitHub, and many others, offering endpoints for profiles, posts, comments, reels, groups, and analytics. The service includes authentication, rate limiting, and a playground for testing. It targets developers building social listening, marketing, analytics, and AI-driven content solutions.
image: https://scrapeatlas.com/social-preview.png
json_schemas:
- name: activityResponseSchema
  property_count: 5
  slug: scrapeatlas-activity-response-schema
- name: amazonBestSellersResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-best-sellers-response-schema
- name: amazonDealsResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-deals-response-schema
- name: amazonProductResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-product-response-schema
- name: amazonProductSearchResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-product-search-response-schema
- name: amazonReviewsResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-reviews-response-schema
- name: amazonShopResponseSchema
  property_count: 0
  slug: scrapeatlas-amazon-shop-response-schema
- name: blueskyPostResponseSchema
  property_count: 0
  slug: scrapeatlas-bluesky-post-response-schema
- name: blueskyPostsBatchResponseSchema
  property_count: 0
  slug: scrapeatlas-bluesky-posts-batch-response-schema
- name: blueskyPostsResponseSchema
  property_count: 0
  slug: scrapeatlas-bluesky-posts-response-schema
- name: blueskyProfileResponseSchema
  property_count: 0
  slug: scrapeatlas-bluesky-profile-response-schema
- name: blueskyProfilesBatchRequestSchema
  property_count: 1
  slug: scrapeatlas-bluesky-profiles-batch-request-schema
- name: blueskyProfilesBatchResponseSchema
  property_count: 0
  slug: scrapeatlas-bluesky-profiles-batch-response-schema
- name: checkoutRequestSchema
  property_count: 3
  slug: scrapeatlas-checkout-request-schema
- name: checkoutResponseSchema
  property_count: 1
  slug: scrapeatlas-checkout-response-schema
- name: cosmosClusterPostsResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-cluster-posts-response-schema
- name: cosmosClusterResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-cluster-response-schema
- name: cosmosPostResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-post-response-schema
- name: cosmosSearchResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-search-response-schema
- name: cosmosUserClustersResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-user-clusters-response-schema
- name: cosmosUserPostsResponseSchema
  property_count: 0
  slug: scrapeatlas-cosmos-user-posts-response-schema
- name: couchsurfingEventResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-event-response-schema
- name: couchsurfingEventsResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-events-response-schema
- name: couchsurfingHostsResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-hosts-response-schema
- name: couchsurfingLocationsResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-locations-response-schema
- name: couchsurfingProfileResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-profile-response-schema
- name: couchsurfingTravelersResponseSchema
  property_count: 0
  slug: scrapeatlas-couchsurfing-travelers-response-schema
- name: depopProductResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-product-response-schema
- name: depopProductSimilarResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-product-similar-response-schema
- name: depopSearchResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-search-response-schema
- name: depopShopProductsResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-shop-products-response-schema
- name: depopShopResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-shop-response-schema
- name: depopShopSoldResponseSchema
  property_count: 0
  slug: scrapeatlas-depop-shop-sold-response-schema
- name: dribbbleCollectionResponseSchema
  property_count: 0
  slug: scrapeatlas-dribbble-collection-response-schema
- name: dribbbleCollectionsResponseSchema
  property_count: 0
  slug: scrapeatlas-dribbble-collections-response-schema
- name: dribbbleProfileResponseSchema
  property_count: 0
  slug: scrapeatlas-dribbble-profile-response-schema
- name: dribbbleShotsResponseSchema
  property_count: 0
  slug: scrapeatlas-dribbble-shots-response-schema
- name: etsyListingResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-listing-response-schema
- name: etsyListingReviewsResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-listing-reviews-response-schema
- name: etsyListingSimilarResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-listing-similar-response-schema
- name: etsySearchResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-search-response-schema
- name: etsyShopListingsResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-shop-listings-response-schema
- name: etsyShopResponseSchema
  property_count: 0
  slug: scrapeatlas-etsy-shop-response-schema
- name: facebookEventsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-events-response-schema
- name: facebookMarketplaceCategoriesResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-marketplace-categories-response-schema
- name: facebookUnifiedEventDetailsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-event-details-response-schema
- name: facebookUnifiedGroupPostsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-group-posts-response-schema
- name: facebookUnifiedGroupResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-group-response-schema
- name: facebookUnifiedMarketplaceItemResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-marketplace-item-response-schema
- name: facebookUnifiedMarketplaceLocationSearchResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-marketplace-location-search-response-schema
- name: facebookUnifiedPostResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-post-response-schema
- name: facebookUnifiedProfileEventsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-profile-events-response-schema
- name: facebookUnifiedProfilePostsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-profile-posts-response-schema
- name: facebookUnifiedProfileReelsResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-profile-reels-response-schema
- name: facebookUnifiedProfileResponseSchema
  property_count: 0
  slug: scrapeatlas-facebook-unified-profile-response-schema
- name: githubUnifiedRepositoryResponseSchema
  property_count: 0
  slug: scrapeatlas-github-unified-repository-response-schema
- name: githubUnifiedUserPullRequestsResponseSchema
  property_count: 0
  slug: scrapeatlas-github-unified-user-pull-requests-response-schema
- name: referralDashboardRequestSchema
  property_count: 1
  slug: scrapeatlas-referral-dashboard-request-schema
- name: referralDashboardResponseSchema
  property_count: 6
  slug: scrapeatlas-referral-dashboard-response-schema
- name: referralSignupRequestSchema
  property_count: 1
  slug: scrapeatlas-referral-signup-request-schema
- name: referralSignupResponseSchema
  property_count: 1
  slug: scrapeatlas-referral-signup-response-schema
- name: skoolPostResponseSchema
  property_count: 0
  slug: scrapeatlas-skool-post-response-schema
- name: substackNoteRepliesResponseSchema
  property_count: 0
  slug: scrapeatlas-substack-note-replies-response-schema
- name: substackNoteResponseSchema
  property_count: 0
  slug: scrapeatlas-substack-note-response-schema
- name: substackProfileFeedResponseSchema
  property_count: 0
  slug: scrapeatlas-substack-profile-feed-response-schema
- name: usageResponseSchema
  property_count: 5
  slug: scrapeatlas-usage-response-schema
jsonld:
- class_count: 120
  name: Scrapeatlas Context
  property_count: 148
  slug: scrapeatlas-context
layout: provider
modified: '2026-10-18'
name: OD. Media & Technology
nav: Providers
network: true
overview: 'OD. Media & Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Account usage API, Amazon API, Bluesky API, and 47 more. Tagged areas include Social Media, Data API, Developer Tools, Artificial Intelligence, and Marketing.


  The OD. Media & Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OD. Media & Technology''s developer surface includes CLI, signup flow, sandbox, changelog, authentication, documentation, API reference, and 21 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: OD. Media & Technology API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 7
  slug: scrapeatlas-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrapeatlas/scrapeatlas-2026-11-03T142836.png
security:
- kind: authentication
  name: OD. Media & Technology Authentication
  slug: scrapeatlas-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OD. Media & Technology Domain Security
  slug: scrapeatlas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: scrapeatlas-bluesky-fetch-profile-and-posts
  slug: scrapeatlas-bluesky-fetch-profile-and-posts
  url: https://artifacts.apis.io/scrapeatlas/skills/scrapeatlas-bluesky-fetch-profile-and-posts.md
- name: scrapeatlas-meta-ads-search-and-detail
  slug: scrapeatlas-meta-ads-search-and-detail
  url: https://artifacts.apis.io/scrapeatlas/skills/scrapeatlas-meta-ads-search-and-detail.md
slug: scrapeatlas
tags:
- Social Media
- Data API
- Developer Tools
- Artificial Intelligence
- Marketing
website: https://scrapeatlas.com/
---
