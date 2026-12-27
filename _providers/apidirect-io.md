---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: apidirect-io Agentic Access
  operation_count: 146
  slug: apidirect-io-agentic-access
  summary_line: 146 operations · 2 acting
api_count: 2
apis:
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Check that an API key works.
  name: apidirect-io Account API
  phrasing_intents:
  - id: getTime
    intent: Check that my API key works
    question: How do I test that my API key is accepted?
  phrasing_ops: 1
  slug: apidirect-io-account-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Amazon products, get full product details by ASIN, look up seller profiles, reviews and catalogs, and pull Best Sellers rankings — across all 24 Amazon marketplaces.
  name: apidirect-io Amazon API
  phrasing_intents:
  - id: searchAmazonProducts
    intent: Search Amazon products by keyword or ASIN
    question: How do I find a product on Amazon by its ASIN?
  - id: amazonProductDetails
    intent: Get full details for an Amazon product
    question: How do I see the price, rating and buy box for a product by its ASIN?
  - id: amazonSellerProfile
    intent: Get an Amazon seller's profile
    question: What is the average rating and feedback percentage of an Amazon seller?
  - id: amazonSellerReviews
    intent: Get customer reviews for an Amazon seller
    question: What do customers say about a particular Amazon seller?
  - id: amazonSellerProducts
    intent: List products sold by an Amazon seller
    question: Which products does a specific Amazon seller offer?
  - id: amazonBestSellers
    intent: Get Amazon best-seller rankings for a category
    question: What are the top-selling products in a category right now?
  phrasing_ops: 6
  slug: apidirect-io-amazon-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Run up to 100 calls to any endpoints in one request.
  name: apidirect-io Batch API
  phrasing_intents:
  - id: batchRequests
    intent: Run up to 100 API calls in one request
    question: How do I send up to 100 different API calls in a single request?
  phrasing_ops: 1
  slug: apidirect-io-batch-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Bluesky posts and users, get user profiles with feeds, followers, following and likes, and get post details with comments, likes, quotes and reposts.
  name: apidirect-io Bluesky API
  phrasing_intents:
  - id: searchBluesky
    intent: Search Bluesky posts by keyword
    question: How do I find Bluesky posts about a given keyword?
  - id: searchBlueskyUsers
    intent: Search Bluesky users by keyword
    question: How do I find Bluesky accounts by handle or bio?
  - id: blueskyUserProfile
    intent: Get a Bluesky user's profile
    question: What are the follower and following counts for a Bluesky user?
  - id: blueskyUserPosts
    intent: Get a Bluesky user's feed
    question: How do I see a Bluesky user's posts, replies and reposts in feed order?
  - id: blueskyUserFollowers
    intent: List a Bluesky user's followers
    question: Who follows a particular Bluesky account?
  - id: blueskyUserFollowing
    intent: List accounts a Bluesky user follows
    question: Which accounts does a Bluesky user follow?
  - id: blueskyUserLikes
    intent: List posts a Bluesky user has liked
    question: What has a Bluesky user liked?
  - id: blueskyPostDetails
    intent: Get a single Bluesky post
    question: How do I read the text, author and engagement of one Bluesky post?
  phrasing_ops: 12
  slug: apidirect-io-bluesky-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Facebook posts, pages, videos, and events. Get full page details, posts, photos, videos, reels, and reviews. Get group details and group posts, and search posts within a group (that endpoint is
  name: apidirect-io Facebook API
  phrasing_intents:
  - id: searchFacebookPosts
    intent: Search Facebook posts globally by keyword
    question: How do I find Facebook posts about a keyword across the whole platform?
  - id: searchFacebookLocations
    intent: Resolve a place name to Facebook location IDs
    question: How do I turn a city name into a Facebook location ID for filtering posts?
  - id: searchFacebookPages
    intent: Search Facebook pages by keyword
    question: How do I find Facebook pages about a keyword?
  - id: searchFacebookVideos
    intent: Search Facebook videos by keyword
    question: How do I find videos on Facebook about a keyword?
  - id: searchFacebookEvents
    intent: Search Facebook events by keyword
    question: How do I find events on Facebook about a keyword?
  - id: facebookPageDetails
    intent: Get detailed information about a Facebook page
    question: How do I get a Facebook page's follower count and category?
  - id: facebookPagePosts
    intent: Get posts from a Facebook page
    question: How do I pull the latest posts from a Facebook page?
  - id: facebookPagePhotos
    intent: Get photos from a Facebook page
    question: How do I fetch the photos a Facebook page has posted?
  phrasing_ops: 15
  slug: apidirect-io-facebook-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search forum posts across the web with time and country filters.
  name: apidirect-io Forums API
  phrasing_intents:
  - id: searchForums
    intent: Search forum posts across the web
    question: How do I find discussion board posts about a topic across the web?
  phrasing_ops: 1
  slug: apidirect-io-forums-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Google Maps places, get place details with website contact scraping, photos, and reviews with sort and language controls.
  name: apidirect-io Google Places API
  phrasing_intents:
  - id: searchPlaces
    intent: Search local places by keyword
    question: How do I find coffee shops in a city by name?
  - id: placeDetails
    intent: Get full details for one place
    question: How do I get the full details of a single place by its place ID?
  - id: placeReviews
    intent: Get user reviews for a place
    question: How do I read the reviews left by users for a place?
  - id: placePhotos
    intent: Get photos and videos for a place
    question: Can I pull the image gallery for a Google Maps place?
  phrasing_ops: 4
  slug: apidirect-io-google-places-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Google web results in real time and prompt Google AI Mode for conversational answers with citations.
  name: apidirect-io Google Search API
  phrasing_intents:
  - id: searchWeb
    intent: Search the web via Google and return page results
    question: How do I search the web through Google with Apidirect and get the results back?
  - id: googleAiMode
    intent: Ask Google AI Mode a question and get a cited reply
    question: Can I ask Google AI Mode a follow-up question in a session?
  - id: googleAiModePost
    intent: Ask a long prompt to Google's AI Mode
    question: How do I send a long prompt to Google's AI Mode when it won't fit in a URL?
  phrasing_ops: 3
  slug: apidirect-io-google-search-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Instagram posts, users and hashtags, get full profile details with follower counts and bio links, list a profile's followers and following, fetch its posts, stories and story highlights, and pu
  name: apidirect-io Instagram API
  phrasing_intents:
  - id: searchInstagram
    intent: Search Instagram posts by keyword
    question: How do I find Instagram posts about a given keyword?
  - id: searchInstagramUsers
    intent: Search Instagram users by keyword
    question: How do I find Instagram accounts by a keyword?
  - id: instagramUserProfile
    intent: Look up an Instagram user's profile
    question: How do I get the biography and follower count of an Instagram account?
  - id: instagramUserPosts
    intent: Get a user's recent Instagram posts and reels
    question: How do I pull the latest feed of a celebrity Instagram account?
  - id: instagramPostDetails
    intent: Look up a single Instagram post
    question: How do I get the caption, likes and media of one Instagram post?
  - id: instagramUserFollowers
    intent: Get the followers of an Instagram account
    question: Who follows a given Instagram account?
  - id: instagramUserFollowing
    intent: Get the accounts an Instagram user follows
    question: Which accounts does a particular Instagram user follow?
  - id: instagramUserStories
    intent: Get the active stories of an Instagram account
    question: How do I see the currently active stories of an Instagram account?
  phrasing_ops: 14
  slug: apidirect-io-instagram-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search news articles from worldwide sources with time, source, country, and language filters.
  name: apidirect-io News API
  phrasing_intents:
  - id: searchNews
    intent: Search news articles by keyword
    question: How do I find news articles about a topic from around the world?
  phrasing_ops: 1
  slug: apidirect-io-news-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Reddit posts, comments, users and subreddits, and get posts with their comment threads, user profiles and history, subreddit details, posts and rules, and trending posts.
  name: apidirect-io Reddit API
  phrasing_intents:
  - id: searchReddit
    intent: Search Reddit posts by keyword
    question: How do I find Reddit posts about a given keyword across all subreddits?
  - id: searchRedditComments
    intent: Search Reddit comments by keyword
    question: Can I search Reddit comments across all subreddits for a keyword?
  - id: searchRedditUsers
    intent: Search Reddit users by keyword
    question: How do I find Reddit users by username or bio keyword?
  - id: searchRedditSubreddits
    intent: Search Reddit subreddits by keyword
    question: Can I search subreddits by keyword and get their member count and language?
  - id: redditPostDetails
    intent: Get a Reddit post's details
    question: How do I get the full details of one Reddit post by its URL?
  - id: redditPostComments
    intent: Get the comments on a Reddit post
    question: How do I read the comments on a Reddit post, replies included?
  - id: redditPostCrossposts
    intent: Find crossposts of a Reddit post
    question: Which other Reddit posts are crossposts of a given submission?
  - id: redditUserProfile
    intent: Get a Reddit user's profile
    question: How do I get a Reddit user's karma, bio and verified status?
  phrasing_ops: 14
  slug: apidirect-io-reddit-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: 'Real-time Substack data: post and author search, profiles, author posts and Notes, publications with subscriber badges and prices, archives, recommendations, full post content, comment threads, likes,'
  name: apidirect-io Substack API
  phrasing_intents:
  - id: searchSubstack
    intent: Search Substack posts by keyword
    question: How do I find Substack posts about a given keyword?
  - id: searchSubstackUsers
    intent: Search Substack authors and publications
    question: How do I find a Substack author by name?
  - id: searchSubstackPublications
    intent: Search Substack publications
    question: How do I find Substack newsletters by name?
  - id: searchSubstackNotes
    intent: Search Substack Notes
    question: How do I search Substack Notes by keyword?
  - id: substackUserProfile
    intent: Get a Substack author's profile
    question: How do I get a Substack author's full profile by handle?
  - id: substackUserPosts
    intent: Get an author's posts across all publications
    question: How do I see every post an author has published?
  - id: substackUserActivity
    intent: Get an author's public activity feed
    question: How do I see what an author has published, restacked or replied to?
  - id: substackPublicationDetails
    intent: Get a Substack publication's details
    question: How do I get a newsletter's name, tagline and subscription prices?
  phrasing_ops: 17
  slug: apidirect-io-substack-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Threads posts and users, get full profile details with follower counts and bio links, and fetch any user's recent posts.
  name: apidirect-io Threads API
  phrasing_intents:
  - id: searchThreads
    intent: Search Threads posts by keyword
    question: How do I find Threads posts about a given keyword?
  - id: searchThreadsUsers
    intent: Search Threads users by keyword
    question: How do I find a Threads user by name?
  - id: threadsUserProfile
    intent: Get a Threads user's profile
    question: How do I see a Threads user's bio and follower count?
  - id: threadsUserPosts
    intent: Get a Threads user's recent posts
    question: How do I read a Threads user's feed?
  phrasing_ops: 4
  slug: apidirect-io-threads-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search TikTok videos, users and hashtags, pull full creator profiles, a user's videos, likes, stories, followers and following, video comments and reply threads, hashtag, sound and playlist details wi
  name: apidirect-io Tik Tok API
  phrasing_intents:
  - id: searchTiktok
    intent: Search TikTok videos by keyword
    question: How do I find TikTok videos about a given keyword?
  - id: searchTiktokUsers
    intent: Search TikTok users by keyword
    question: How do I find TikTok accounts with a given name?
  - id: tiktokUserProfile
    intent: Look up a TikTok user profile
    question: How do I get a TikTok user's bio, follower count and verification status?
  - id: tiktokVideoDetails
    intent: Get details of one TikTok video
    question: How do I get the caption, likes and playback URL of a single TikTok video?
  - id: tiktokUserVideos
    intent: Get a TikTok user's videos
    question: How do I get all the videos a TikTok user has posted?
  - id: tiktokUserLikes
    intent: List videos a user has liked
    question: What has a TikTok user liked on their account?
  - id: tiktokUserStories
    intent: Get a TikTok user's live stories
    question: How do I see the 24-hour stories a TikTok user has posted?
  - id: tiktokUserFollowers
    intent: Get a TikTok user's followers
    question: How do I get the followers of a TikTok account?
  phrasing_ops: 18
  slug: apidirect-io-tiktok-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Get Trustpilot reviews and company profiles by domain, search companies by name, browse categories and their companies, and look up reviewers — TrustScore, star ratings, per-star breakdowns, reply beh
  name: apidirect-io Trustpilot API
  phrasing_intents:
  - id: trustpilotCompanyReviews
    intent: Get a company's Trustpilot reviews
    question: Can I pull a company's Trustpilot reviews by its website domain?
  - id: searchTrustpilotCompanies
    intent: Search companies on Trustpilot
    question: How do I find a company on Trustpilot by name?
  - id: trustpilotCategoryCompanies
    intent: List companies in a Trustpilot category
    question: Which companies are in a given Trustpilot category?
  - id: trustpilotCategoryNewest
    intent: Get the newest companies in a category
    question: What's the short list of newest companies added to a Trustpilot category?
  - id: trustpilotCategoryDetails
    intent: Get a Trustpilot category's details
    question: What is the full name and parent of a Trustpilot category?
  - id: searchTrustpilotCategories
    intent: Search Trustpilot categories by keyword
    question: How do I find a Trustpilot category ID by keyword?
  - id: trustpilotUserProfile
    intent: Get a reviewer's Trustpilot profile and reviews
    question: Can I see all the reviews a Trustpilot reviewer has written?
  phrasing_ops: 7
  slug: apidirect-io-trustpilot-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search Twitter/X posts and users, get user profiles with timelines, followers, following, and replies, get tweet details with retweets, quotes, comments, plus trends by location.
  name: apidirect-io Twitter API
  phrasing_intents:
  - id: searchTwitter
    intent: Search tweets by keyword
    question: How do I find tweets about a given topic?
  - id: searchTwitterUsers
    intent: Search Twitter users
    question: How do I find a person's Twitter profile by keyword?
  - id: twitterUserProfile
    intent: Get a Twitter user's profile
    question: What are the follower count and bio of a Twitter user?
  - id: twitterUserTweets
    intent: Get a Twitter user's tweets
    question: How do I pull all the tweets a person has posted?
  - id: twitterUserFollowers
    intent: Get a Twitter user's followers
    question: Who is following a particular Twitter account?
  - id: twitterUserFollowing
    intent: Get a Twitter user's following
    question: Which accounts does a Twitter user follow?
  - id: twitterVerifiedFollowers
    intent: Get a Twitter user's verified followers
    question: Who among a user's followers has a blue checkmark?
  - id: twitterUserReplies
    intent: Get a Twitter user's replies
    question: How do I see the replies a person has posted?
  phrasing_ops: 13
  slug: apidirect-io-twitter-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search YouTube videos and channels, look up channel and video details, and fetch video comments, with full metadata, view counts, and engagement data.
  name: apidirect-io YouTube API
  phrasing_intents:
  - id: searchYoutube
    intent: Search YouTube videos by keyword
    question: How do I find trending YouTube videos about a given keyword?
  - id: searchYoutubeChannels
    intent: Search YouTube channels by keyword
    question: Which YouTube channels match a particular keyword?
  - id: youtubeChannelDetails
    intent: Get detailed information about a YouTube channel
    question: How do I get a channel's subscriber count and country?
  - id: youtubeVideoDetails
    intent: Get detailed information about a YouTube video
    question: How do I get a video's duration, view count and keywords?
  - id: getYoutubeComments
    intent: Get comments from a YouTube video
    question: How do I read the comments on a YouTube video?
  phrasing_ops: 5
  slug: apidirect-io-youtube-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Search LinkedIn posts, companies, and jobs. Get post details, person profiles, person posts, company profiles, company posts, and job details.
  name: apidirect-io Linked In API
  phrasing_intents:
  - id: searchLinkedin
    intent: Search LinkedIn posts by keyword
    question: How do I find posts on LinkedIn about a given keyword?
  - id: linkedinPersonDetails
    intent: Get a person's LinkedIn profile
    question: How do I pull a person's full LinkedIn profile by their URL?
  - id: linkedinPersonPosts
    intent: Get the posts a person has authored
    question: How do I see everything a person has posted on LinkedIn?
  - id: linkedinPostDetails
    intent: Get details of a single LinkedIn post
    question: How do I get the full content and reactions of one LinkedIn post?
  - id: searchLinkedinCompanies
    intent: Search LinkedIn company pages
    question: How do I find company pages on LinkedIn by keyword?
  - id: linkedinCompanyDetails
    intent: Get a company's LinkedIn page details
    question: How do I get the full details of a company's LinkedIn page?
  - id: linkedinCompanyPosts
    intent: Read recent posts from a company page
    question: How do I pull recent posts published by a company's LinkedIn page?
  - id: searchLinkedinJobs
    intent: Search LinkedIn job listings
    question: How do I find job listings on LinkedIn by keyword?
  phrasing_ops: 9
  slug: apidirect-io-linked-in-api
- baseURL: https://apidirect.io
  baseurl_source: declared
  description: Fetch any public Truth Social user's recent posts by username. Post text, engagement metrics, media attachments and hashtags.
  name: apidirect-io Truthsocial API
  phrasing_intents:
  - id: truthsocialUserPosts
    intent: Get a Truth Social user's feed
    question: How do I pull the recent posts from a Truth Social user's feed?
  phrasing_ops: 1
  slug: apidirect-io-truthsocial-api
artifact_total: 89
common:
- group: commercial
  href: https://artifacts.apis.io/apidirect-io/finops/apidirect-io-finops.yml
  title: ''
  type: FinOps
  url: finops/apidirect-io-finops.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/overlays/apidirect-io-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apidirect-io-account-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/apidirect-io/integrations/apidirect-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apidirect-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/capabilities/apidirect-io-capability-edges.yml
  title: apidirect-io Business Capability Map
  type: CapabilityMap
  url: capabilities/apidirect-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apidirect-io/agentic-access/apidirect-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apidirect-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apidirect-io/rate-limits/apidirect-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apidirect-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/rules/apidirect-io-rules.yml
  title: ''
  type: Spectral
  url: rules/apidirect-io-rules.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/json-ld/apidirect-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apidirect-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/apidirect-io/vocabulary/apidirect-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apidirect-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apidirect-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/data-model/apidirect-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apidirect-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apidirect-io/changelog/apidirect-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apidirect-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/conventions/apidirect-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apidirect-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/apidirect-io/authentication/apidirect-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apidirect-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/errors/apidirect-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apidirect-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apidirect-io/conformance/apidirect-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apidirect-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apidirect-io/llms/apidirect-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apidirect-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/apidirect-io/mcp/apidirect-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apidirect-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/hosts/apidirect-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apidirect-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/vendors/apidirect-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apidirect-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/apidirect-io/packages/apidirect-io-packages.yml
  title: ''
  type: SDKs
  url: packages/apidirect-io-packages.yml
- group: build
  href: https://artifacts.apis.io/apidirect-io/packages/apidirect-io-packages.yml
  title: ''
  type: Packages
  url: packages/apidirect-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://apidirect.io/status
- group: company
  title: ''
  type: Newsroom
  url: https://apidirect.io/endpoints/news
- group: start
  title: ''
  type: Login
  url: https://apidirect.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidirect.io/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://apidirect.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apidirect
- group: auth
  href: https://artifacts.apis.io/apidirect-io/security/apidirect-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apidirect-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apidirect.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apidirect.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://apidirect.io/docs/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://apidirect.io/signup
- group: operate
  title: ''
  type: Support
  url: mailto:support@apidirect.io
- group: company
  title: ''
  type: Blog
  url: https://apidirect.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apidirect.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apidirect.io/privacy
- group: commercial
  href: https://artifacts.apis.io/apidirect-io/terms/apidirect-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apidirect-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/privacy/apidirect-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apidirect-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apidirect-io/eligibility/apidirect-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apidirect-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apidirect-io/ai-preferences/apidirect-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apidirect-io-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apidirect/agent-kit
created: '2026-10-30'
description: API Direct provides a real‑time social listening API that aggregates data from major social media platforms into a single, standardized interface. Developers can query posts, comments, videos, and user profiles across platforms such as Twitter, Instagram, YouTube, and TikTok, receiving structured JSON without handling individual platform APIs. The service offers pay‑as‑you‑go pricing, no monthly fees, and includes usage analytics, rate‑limit controls, and support via email. It targets AI agents, analytics tools, and applications needing up‑to‑date social media insights.
finops:
- has_sources: true
  method: derived
  name: apidirect-io Finops
  primary_unit: ''
  service_category: ''
  slug: apidirect-io-finops
  template: true
image: https://apidirect.io/static/A.png
json_schemas:
- name: AmazonProductDetailsResponse
  property_count: 1
  slug: apidirect-io-amazon-product-details-response
- name: BatchRequest
  property_count: 1
  slug: apidirect-io-batch-request
- name: BatchResponse
  property_count: 2
  slug: apidirect-io-batch-response
- name: BlueskyPostCommentsResponse
  property_count: 4
  slug: apidirect-io-bluesky-post-comments-response
- name: BlueskyPostDetailsResponse
  property_count: 1
  slug: apidirect-io-bluesky-post-details-response
- name: BlueskyPostQuotesResponse
  property_count: 5
  slug: apidirect-io-bluesky-post-quotes-response
- name: BlueskyUserLikesResponse
  property_count: 4
  slug: apidirect-io-bluesky-user-likes-response
- name: BlueskyUserPostsResponse
  property_count: 4
  slug: apidirect-io-bluesky-user-posts-response
- name: FacebookGroupPostsResponse
  property_count: 3
  slug: apidirect-io-facebook-group-posts-response
- name: FacebookGroupSearchResponse
  property_count: 3
  slug: apidirect-io-facebook-group-search-response
- name: FacebookPagePostsResponse
  property_count: 3
  slug: apidirect-io-facebook-page-posts-response
- name: FacebookPageReelsResponse
  property_count: 3
  slug: apidirect-io-facebook-page-reels-response
- name: FacebookPostCommentsResponse
  property_count: 3
  slug: apidirect-io-facebook-post-comments-response
- name: GetYoutubeCommentsResponse
  property_count: 3
  slug: apidirect-io-get-youtube-comments-response
- name: GoogleAiModePostResponse
  property_count: 3
  slug: apidirect-io-google-ai-mode-post-response
- name: GoogleAiModeResponse
  property_count: 3
  slug: apidirect-io-google-ai-mode-response
- name: InstagramHashtagPostsResponse
  property_count: 5
  slug: apidirect-io-instagram-hashtag-posts-response
- name: InstagramHighlightStoriesResponse
  property_count: 3
  slug: apidirect-io-instagram-highlight-stories-response
- name: InstagramPostDetailsResponse
  property_count: 1
  slug: apidirect-io-instagram-post-details-response
- name: InstagramUserPostsResponse
  property_count: 3
  slug: apidirect-io-instagram-user-posts-response
- name: InstagramUserStoriesResponse
  property_count: 3
  slug: apidirect-io-instagram-user-stories-response
- name: LinkedinPersonDetailsResponse
  property_count: 28
  slug: apidirect-io-linkedin-person-details-response
- name: PlaceDetailsResponse
  property_count: 1
  slug: apidirect-io-place-details-response
- name: RedditPostCrosspostsResponse
  property_count: 3
  slug: apidirect-io-reddit-post-crossposts-response
- name: RedditPostDetailsResponse
  property_count: 1
  slug: apidirect-io-reddit-post-details-response
- name: RedditSubredditPostsResponse
  property_count: 5
  slug: apidirect-io-reddit-subreddit-posts-response
- name: RedditTrendingResponse
  property_count: 4
  slug: apidirect-io-reddit-trending-response
- name: RedditUserPostsResponse
  property_count: 5
  slug: apidirect-io-reddit-user-posts-response
- name: SearchBlueskyResponse
  property_count: 3
  slug: apidirect-io-search-bluesky-response
- name: SearchFacebookPostsResponse
  property_count: 3
  slug: apidirect-io-search-facebook-posts-response
- name: SearchForumsResponse
  property_count: 3
  slug: apidirect-io-search-forums-response
- name: SearchInstagramResponse
  property_count: 3
  slug: apidirect-io-search-instagram-response
- name: SearchNewsResponse
  property_count: 3
  slug: apidirect-io-search-news-response
- name: SearchPlacesResponse
  property_count: 4
  slug: apidirect-io-search-places-response
- name: SearchRedditResponse
  property_count: 3
  slug: apidirect-io-search-reddit-response
- name: SearchSubstackResponse
  property_count: 6
  slug: apidirect-io-search-substack-response
- name: SearchThreadsResponse
  property_count: 3
  slug: apidirect-io-search-threads-response
- name: SearchThreadsUsersResponse
  property_count: 2
  slug: apidirect-io-search-threads-users-response
- name: SearchTwitterResponse
  property_count: 3
  slug: apidirect-io-search-twitter-response
- name: SearchWebResponse
  property_count: 4
  slug: apidirect-io-search-web-response
- name: SearchYoutubeChannelsResponse
  property_count: 3
  slug: apidirect-io-search-youtube-channels-response
- name: SearchYoutubeResponse
  property_count: 3
  slug: apidirect-io-search-youtube-response
- name: ThreadsUserPostsResponse
  property_count: 3
  slug: apidirect-io-threads-user-posts-response
- name: ThreadsUserProfileResponse
  property_count: 1
  slug: apidirect-io-threads-user-profile-response
- name: TiktokHashtagVideosResponse
  property_count: 5
  slug: apidirect-io-tiktok-hashtag-videos-response
- name: TiktokMusicVideosResponse
  property_count: 4
  slug: apidirect-io-tiktok-music-videos-response
- name: TiktokUserLikesResponse
  property_count: 4
  slug: apidirect-io-tiktok-user-likes-response
- name: TiktokUserStoriesResponse
  property_count: 4
  slug: apidirect-io-tiktok-user-stories-response
- name: TiktokUserVideosResponse
  property_count: 4
  slug: apidirect-io-tiktok-user-videos-response
- name: TiktokVideoDetailsResponse
  property_count: 1
  slug: apidirect-io-tiktok-video-details-response
- name: TimeResponse
  property_count: 3
  slug: apidirect-io-time-response
- name: TrustpilotCompanyReviewsResponse
  property_count: 5
  slug: apidirect-io-trustpilot-company-reviews-response
- name: TruthsocialUserPostsResponse
  property_count: 4
  slug: apidirect-io-truthsocial-user-posts-response
- name: TwitterTweetCommentsResponse
  property_count: 4
  slug: apidirect-io-twitter-tweet-comments-response
- name: TwitterTweetDetailsResponse
  property_count: 1
  slug: apidirect-io-twitter-tweet-details-response
- name: TwitterUserProfileResponse
  property_count: 1
  slug: apidirect-io-twitter-user-profile-response
- name: TwitterUserRepliesResponse
  property_count: 4
  slug: apidirect-io-twitter-user-replies-response
- name: TwitterUserTweetsResponse
  property_count: 4
  slug: apidirect-io-twitter-user-tweets-response
- name: YoutubeChannelDetailsResponse
  property_count: 1
  slug: apidirect-io-youtube-channel-details-response
- name: YoutubeVideoDetailsResponse
  property_count: 1
  slug: apidirect-io-youtube-video-details-response
jsonld:
- class_count: 120
  name: Apidirect Io Context
  property_count: 154
  slug: apidirect-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at apidirect.io.
  name: apidirect-io MCP Server
  slug: apidirect-io-mcp-yml
modified: '2026-10-30'
name: apidirect-io
nav: Providers
network: true
overview: 'apidirect-io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Amazon API, Batch API, and 16 more. Tagged areas include Company, Social, Social Listening, Real-Time, and Media.


  The apidirect-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  apidirect-io''s developer surface includes changelog, authentication, API reference, documentation, pricing, getting-started guide, support, and 35 more developer resources.'
plans:
- name: apidirect-io Plans Pricing
  plan_count: 0
  slug: apidirect-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: apidirect-io Rate Limits
  slug: apidirect-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: apidirect-io API Rules
  rule_count: 76
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 9
  slug: apidirect-io-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.35
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 59.8
    discoverability: 76.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apidirect-io/apidirect-io-2026-11-03T120941.png
security:
- kind: authentication
  name: apidirect-io Authentication
  slug: apidirect-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: apidirect-io Domain Security
  slug: apidirect-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: apidirect-io-search
  slug: apidirect-io-search
  url: https://artifacts.apis.io/apidirect-io/skills/apidirect-io-search.md
slug: apidirect-io
tags:
- Company
- Social
- Social Listening
- Real-Time
- Media
website: https://apidirect.io/
---
