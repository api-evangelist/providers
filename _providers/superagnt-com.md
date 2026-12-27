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
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: superagnt-com Agentic Access
  operation_count: 263
  slug: superagnt-com-agentic-access
  summary_line: 263 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Download media (images, videos, audio) from Facebook URLs. Returns file size in MB and media type.
  name: 'superagnt-com Facebook: Facebook Download Media API'
  phrasing_intents:
  - id: Download_Media
    intent: Download media from a Facebook URL
    question: How do I download an image or video posted on Facebook?
  phrasing_ops: 1
  slug: superagnt-com-facebook-facebook-download-media-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Facebook: Facebook Groups Details/Posts API from superagnt-com — 5 operation(s) for facebook: facebook groups details/posts.'
  name: 'superagnt-com Facebook: Facebook Groups Details/Posts API'
  phrasing_intents:
  - id: Get_Group_Videos
    intent: Get a Facebook group's videos
    question: How do I pull the videos from a Facebook group?
  - id: Get_Facebook_Groups_Posts
    intent: Get a Facebook group's posts
    question: How do I pull the latest posts from a Facebook group?
  - id: Get_Facebook_Group_Details
    intent: Get a Facebook group's details
    question: How many members does a Facebook group have?
  - id: Get_Facebook_Group_ID
    intent: Get a Facebook group's ID from its link
    question: How do I get the ID of a Facebook group from its URL?
  - id: Get_Facebook_Group_Metadata_Details
    intent: Get a Facebook group's metadata
    question: What is the name, ID and image of a Facebook group?
  phrasing_ops: 5
  slug: superagnt-com-facebook-facebook-groups-details-posts-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Facebook: Facebook Marketplace Listings API from superagnt-com — 7 operation(s) for facebook: facebook marketplace listings.'
  name: 'superagnt-com Facebook: Facebook Marketplace Listings API'
  phrasing_intents:
  - id: Get_Marketplace_Listing_Item_Details
    intent: Get a Marketplace listing's details
    question: What is the price, location and delivery options of a Marketplace listing?
  - id: Get_Marketplace_Rental_Property_Search_Results
    intent: Search rental property listings
    question: Which rental properties are listed near a location within a price range?
  - id: Get_Marketplace_City_Coordinates
    intent: Get a city's coordinates for location filters
    question: What latitude and longitude should I use for a city when filtering Marketplace listings?
  - id: Get_Marketplace_Vehicles_Search_Results
    intent: Search vehicle listings
    question: What cars are listed for sale on Marketplace near a location?
  - id: Get_Marketplace_Categories
    intent: List Marketplace categories
    question: What categories can I use to filter Marketplace searches?
  - id: Get_Marketplace_Search_Results
    intent: Search Marketplace items
    question: How do I search Marketplace items by keyword and filter by price and location?
  - id: Get_Seller_Details
    intent: Get a Marketplace seller's details
    question: What are the details of a Marketplace seller?
  phrasing_ops: 7
  slug: superagnt-com-facebook-facebook-marketplace-listings-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Facebook: Facebook Pages Details/Posts API from superagnt-com — 5 operation(s) for facebook: facebook pages details/posts.'
  name: 'superagnt-com Facebook: Facebook Pages Details/Posts API'
  phrasing_intents:
  - id: Get_Page_Reels
    intent: Get a Facebook Page's Reels
    question: How do I pull the latest reels from a Facebook Page?
  - id: Get_Page_Videos
    intent: Get up to six videos from a Facebook Page
    question: Can I pull the latest public videos from a Facebook Page?
  - id: Get_Facebook_Pages_Posts
    intent: Get a Facebook Page's posts
    question: What are the latest posts on a Facebook Page?
  - id: Get_Facebook_Page_Details
    intent: Get a Facebook Page's details
    question: What is the address, phone and hours of a Facebook Page?
  - id: Get_Facebook_Page_ID
    intent: Get a Facebook Page's ID
    question: How do I get the unique ID of a Facebook Page from its URL?
  phrasing_ops: 5
  slug: superagnt-com-facebook-facebook-pages-details-posts-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Facebook: Facebook Posts Details API from superagnt-com — 6 operation(s) for facebook: facebook posts details.'
  name: 'superagnt-com Facebook: Facebook Posts Details API'
  phrasing_intents:
  - id: Get_Facebook_Video_Post_Details
    intent: Get details of a Facebook video post
    question: How long is a Facebook video post and how many views has it?
  - id: Get_Facebook_Posts_Comments
    intent: Get comments on a Facebook post
    question: What are the latest comments on a Facebook post?
  - id: Get_Facebook_Post_Details
    intent: Get details of a Facebook post by link
    question: How do I get the details of a Facebook post from its URL?
  - id: Get_Facebook_Post_Attachement_Details
    intent: Get attachments and reactions on a Facebook post
    question: Which images or videos are attached to a Facebook post?
  - id: Get_Facebook_Posts_Comment_Replies
    intent: Get replies to a Facebook comment
    question: How do I read the replies to a comment on a Facebook post?
  - id: Get_Facebook_Post_ID
    intent: Extract a Facebook post ID from a URL
    question: How do I get the post ID from a Facebook link?
  phrasing_ops: 6
  slug: superagnt-com-facebook-facebook-posts-details-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: The Facebook Search API group provides a comprehensive set of endpoints to perform various types of searches across Facebook data, including posts, pages, people, and places. These endpoints enable us
  name: 'superagnt-com Facebook: Facebook Search API'
  phrasing_intents:
  - id: Fetch_Search_Videos
    intent: Search Facebook videos
    question: How do I search Facebook videos by keyword?
  - id: Fetch_Search_Posts
    intent: Search Facebook posts
    question: How do I find Facebook posts about a topic in a given location?
  - id: Fetch_Search_Locations
    intent: Search Facebook locations
    question: How do I find Facebook Places or locations by keyword?
  - id: Fetch_Search_People
    intent: Search Facebook people
    question: How do I find Facebook profiles by name or keyword?
  - id: Fetch_Search_Pages
    intent: Search Facebook pages
    question: How do I find Facebook Pages by keyword?
  phrasing_ops: 5
  slug: superagnt-com-facebook-facebook-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Meta Ads Library Search allows you to search and retrieve detailed information from Meta’s Ad Library, providing insights into active and inactive ad campaigns across Facebook and Instagram. This '
  name: 'superagnt-com Facebook: Meta Ads Library Search API'
  phrasing_intents:
  - id: Fetch_Archive_Ad_Details
    intent: Get details of an archived ad
    question: How do I look up the details of an ad that ran in the Facebook Ad Library?
  - id: Fetch_Page_Ad_Details
    intent: Get details of a Facebook page
    question: What is the name and verification status of a Facebook page?
  - id: Fetch_Search_Ads_Pages__GET
    intent: Search Facebook search ads by keyword
    question: Can I search Facebook search ads by keyword?
  - id: Fetch_Search_Ads_Pages__POST
    intent: Search Facebook ads by keyword (POST)
    question: Can I post a keyword search for Facebook ads and sort the results?
  - id: Get_Supported_Countries
    intent: List countries supported for Facebook ads
    question: Which country codes can I use to filter Facebook ads?
  - id: Fech_Search_Ads_Keywords
    intent: Find ads by keyword with optional country
    question: Which ads are running that match a keyword I care about?
  phrasing_ops: 6
  slug: superagnt-com-facebook-meta-ads-library-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 🔍 Explore Feed API from superagnt-com — 2 operation(s) for instagram: 🔍 explore feed.'
  name: 'superagnt-com Instagram: 🔍 Explore Feed API'
  phrasing_intents:
  - id: Media_by_explore_section_ID
    intent: Get media from an explore section
    question: How do I get the posts from a specific Instagram Explore section?
  - id: Explore_sections_list
    intent: List Instagram Explore sections
    question: What Explore sections does Instagram offer?
  phrasing_ops: 2
  slug: superagnt-com-instagram-explore-feed-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 🔖 Hashtag Lookup API from superagnt-com — 1 operation(s) for instagram: 🔖 hashtag lookup.'
  name: 'superagnt-com Instagram: 🔖 Hashtag Lookup API'
  phrasing_intents:
  - id: Media_by_hashtag
    intent: Get posts tagged with a hashtag
    question: How do I pull Instagram posts that use a particular hashtag?
  phrasing_ops: 1
  slug: superagnt-com-instagram-hashtag-lookup-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 🧩 Identity Utilities API from superagnt-com — 2 operation(s) for instagram: 🧩 identity utilities.'
  name: 'superagnt-com Instagram: 🧩 Identity Utilities API'
  phrasing_intents:
  - id: Media_shortcode_from_media_ID
    intent: Get an Instagram media shortcode from its ID
    question: How do I turn an Instagram media ID into its shortcode?
  - id: Username_from_user_ID
    intent: Get an Instagram username from its ID
    question: How do I find the username behind an Instagram user ID?
  phrasing_ops: 2
  slug: superagnt-com-instagram-identity-utilities-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 🗺️ Location Data API from superagnt-com — 4 operation(s) for instagram: 🗺️ location data.'
  name: 'superagnt-com Instagram: 🗺️ Location Data API'
  phrasing_intents:
  - id: Cities_by_country_code
    intent: List Instagram cities in a country
    question: Which Instagram cities exist in a given country?
  - id: Media_by_location_ID
    intent: Get posts from a location
    question: How do I see posts shared from a specific location?
  - id: Locations_by_city_ID
    intent: List Instagram locations in a city
    question: What Instagram locations are in a particular city?
  - id: Location_info_by_location_ID
    intent: Get information about a location
    question: How do I look up the details of a specific Instagram location?
  phrasing_ops: 4
  slug: superagnt-com-instagram-location-data-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 📸 Media Details API from superagnt-com — 3 operation(s) for instagram: 📸 media details.'
  name: 'superagnt-com Instagram: 📸 Media Details API'
  phrasing_intents:
  - id: Download_link_by_media_ID_or_URL
    intent: Get a direct download link for an Instagram post
    question: How do I download an Instagram image or video from its link?
  - id: Media_info_by_URL
    intent: Get details about an Instagram post from its link
    question: What are the details of an Instagram post when I only have its link?
  - id: Music_info_by_music_ID
    intent: Get details about a music track used in posts
    question: How do I look up the details of a song used in an Instagram post?
  phrasing_ops: 3
  slug: superagnt-com-instagram-media-details-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Instagram: 👤 User Insights API from superagnt-com — 10 operation(s) for instagram: 👤 user insights.'
  name: 'superagnt-com Instagram: 👤 User Insights API'
  phrasing_intents:
  - id: Search_users_by_keyword
    intent: Search Instagram users by keyword
    question: How do I find Instagram accounts with a particular keyword in their bio?
  - id: Related_profiles_by_user_ID
    intent: Suggest similar Instagram profiles
    question: Can I find similar profiles to a given Instagram user?
  - id: Reels_by_user_ID
    intent: Get a user's Instagram reels
    question: How do I fetch the reels a user has posted?
  - id: Media_list__V2__by_user_ID
    intent: Fetch a user's media (V2)
    question: How do I get a user's media posts with the V2 endpoint?
  - id: Media_list_by_user_ID
    intent: Fetch a user's media posts
    question: How do I get the media posts a user has shared?
  - id: User_info__V2__by_username
    intent: Get Instagram user info by username
    question: How do I look up an Instagram profile's info using its username?
  - id: User_info_by_user_ID
    intent: Get Instagram user info by ID
    question: How do I fetch Instagram profile details from a user ID?
  - id: Tagged_media_by_user_ID
    intent: Get media where a user was tagged
    question: How do I find photos and videos where a user was tagged?
  phrasing_ops: 10
  slug: superagnt-com-instagram-user-insights-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Article API API from superagnt-com — 4 operation(s) for linkedin: article api.'
  name: 'superagnt-com LinkedIn: Article API'
  phrasing_intents:
  - id: Get_Article_Comments
    intent: Get comments on a LinkedIn article
    question: How do I read the comments on a LinkedIn article from its URL?
  - id: Get_Article_Reactions
    intent: Get reactions on a LinkedIn article
    question: How do I see how people reacted to a LinkedIn article?
  - id: Get_Article
    intent: Get a LinkedIn article
    question: How do I fetch a LinkedIn article by its URL?
  - id: Get_User_Articles
    intent: Get articles by a LinkedIn user
    question: How do I list the articles a LinkedIn user has posted?
  phrasing_ops: 4
  slug: superagnt-com-linkedin-article-api-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Company API from superagnt-com — 11 operation(s) for linkedin: company.'
  name: 'superagnt-com LinkedIn: Company API'
  phrasing_intents:
  - id: Get_Company_By_Domain
    intent: Enrich a company from its domain
    question: How do I get company data from a website domain?
  - id: Get_Company_Details_by_ID
    intent: Get a company's full profile
    question: How do I fetch a company's full profile by ID?
  - id: Get_Company_Details
    intent: Get a company's profile by LinkedIn username
    question: Can I look up a company's profile using its LinkedIn username?
  - id: Get_Company_s_Post
    intent: Get a company's recent posts
    question: What are the latest posts from a company's page?
  - id: Get_Company_Pages_People_Also_Viewed
    intent: See pages people also viewed
    question: Which company pages do people who viewed this one also view?
  - id: Get_Company_Insights__PREMIUM
    intent: Get company insights and details
    question: Can I get company insight details and the full profile in one call?
  - id: Get_Company_Post_Comments
    intent: Get comments on a company post
    question: How do I read the comments on a company's post?
  - id: Get_Company_Employees_Count
    intent: Get a company's employee count
    question: How many employees does a company have?
  phrasing_ops: 11
  slug: superagnt-com-linkedin-company-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Job APIs API from superagnt-com — 5 operation(s) for linkedin: job apis.'
  name: 'superagnt-com LinkedIn: Job APIs API'
  phrasing_intents:
  - id: Search_Jobs_V2
    intent: Search jobs with the v2 endpoint
    question: How do I find jobs matching a title and salary range with the v2 job search?
  - id: Get_Profile_s_Posted_Jobs
    intent: List jobs a profile posted
    question: Which jobs has a given LinkedIn profile posted?
  - id: Get_Job_Details
    intent: Get full details of a job
    question: What skills and company details are in a job posting?
  - id: Search_Jobs
    intent: Search jobs (legacy endpoint)
    question: How do I search jobs with the older job search endpoint?
  - id: Get_Hiring_Team
    intent: Get the hiring team for a job
    question: Who is the hiring team behind a job posting?
  phrasing_ops: 5
  slug: superagnt-com-linkedin-job-apis-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Location API from superagnt-com — 1 operation(s) for linkedin: location.'
  name: 'superagnt-com LinkedIn: Location API'
  phrasing_intents:
  - id: Search_Locations
    intent: Search LinkedIn locations by keyword
    question: How do I find LinkedIn locations matching a keyword?
  phrasing_ops: 1
  slug: superagnt-com-linkedin-location-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Post API from superagnt-com — 5 operation(s) for linkedin: post.'
  name: 'superagnt-com LinkedIn: Post API'
  phrasing_intents:
  - id: Get_Post_Reactions
    intent: Get profiles that reacted to a post
    question: Who reacted to a LinkedIn post I'm interested in?
  - id: Search_Posts
    intent: Search LinkedIn posts
    question: How do I find LinkedIn posts mentioning a company?
  - id: Get_Post_Reposts
    intent: Get people who reposted a post
    question: Who has reposted a particular LinkedIn post?
  - id: Get_Post
    intent: Get LinkedIn post details
    question: What does a specific LinkedIn post say, and who posted it?
  - id: Search_Post_by_Hashtag
    intent: Search posts by hashtag
    question: How do I find posts with a particular hashtag?
  phrasing_ops: 5
  slug: superagnt-com-linkedin-post-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: Profile APIs API from superagnt-com — 25 operation(s) for linkedin: profile apis.'
  name: 'superagnt-com LinkedIn: Profile APIs API'
  phrasing_intents:
  - id: Get_Profile_School_Interests
    intent: Get a profile's school interests
    question: Which schools does a LinkedIn profile follow?
  - id: Get_Profile_Newsletter_Interests
    intent: Get a profile's newsletter interests
    question: What newsletters does a person follow on LinkedIn?
  - id: Get_Similar_Profiles
    intent: Find profiles similar to one
    question: Which LinkedIn profiles are most similar to a given person?
  - id: Get_Profile_Positions_With_Skills
    intent: Get a profile's positions with skills
    question: Which positions and skills does a LinkedIn profile list?
  - id: Get_Profile_Company_Interest
    intent: Get a profile's company interests
    question: Which companies does a LinkedIn profile follow?
  - id: Profile_Data___Recommendations
    intent: Get a profile's recommendations
    question: Who has recommended a LinkedIn profile, and who has been recommended?
  - id: Get_Given_Recommendations
    intent: Get recommendations a profile gave
    question: Which recommendations has a person written for others?
  - id: Get_Profile_Data__Connection___Follower_Count_and_Posts
    intent: Get a profile's connections, followers and posts
    question: How many connections and followers does a LinkedIn profile have, and what posts have they made?
  phrasing_ops: 25
  slug: superagnt-com-linkedin-profile-apis-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The LinkedIn: System API from superagnt-com — 1 operation(s) for linkedin: system.'
  name: 'superagnt-com LinkedIn: System API'
  phrasing_intents:
  - id: Health_Check
    intent: Check the LinkedIn data service
    question: Is the LinkedIn data service up?
  phrasing_ops: 1
  slug: superagnt-com-linkedin-system-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The Reddit: Default API from superagnt-com — 29 operation(s) for reddit: default.'
  name: 'superagnt-com Reddit: Default API'
  phrasing_intents:
  - id: Similar_Subreddits
    intent: Find subreddits similar to one
    question: What other subreddits are similar to a subreddit I like?
  - id: Post_Duplicates
    intent: Find duplicate posts
    question: Is a post I found already posted elsewhere?
  - id: Subreddit_Moderators
    intent: List a subreddit's moderators
    question: Who are the moderators of a subreddit?
  - id: Subreddit_Rules
    intent: Get a subreddit's rules
    question: What are the rules of a subreddit?
  - id: User_Overview
    intent: Get a user's Reddit activity overview
    question: How active is a Reddit user across all of Reddit?
  - id: Search_Users
    intent: Search Reddit users
    question: Can I find a Reddit user by username?
  - id: Best_Popular_Posts
    intent: List the best popular posts
    question: What are the most popular posts right now?
  - id: Controversial_Posts_By_Subreddit
    intent: List controversial posts in a subreddit
    question: Which posts in a subreddit are most controversial?
  phrasing_ops: 29
  slug: superagnt-com-reddit-default-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: How often LLMs mention a domain in their answers.
  name: 'superagnt-com SEO: AI visibility API'
  phrasing_intents:
  - id: google_ai_mode_search
    intent: Get Google's AI Mode answer to a question
    question: How does Google's AI Mode answer a question and which pages does it cite?
  - id: ai_visibility
    intent: Track how often LLMs mention a domain
    question: How often are large language models mentioning or citing my domain?
  - id: chatgpt_app_answer
    intent: Ask ChatGPT in the app and see its sources
    question: What does the ChatGPT app say about a topic when I ask it in a given country?
  - id: gemini_app_answer
    intent: Ask Gemini a question as a user would
    question: How would a user in the US type a question to Gemini and get its answer?
  - id: chatgpt_api_answer
    intent: Ask an OpenAI model through its API with citations
    question: Can I see an OpenAI model's API answer with its citations?
  - id: claude_api_answer
    intent: Ask a Claude model through its API
    question: How do I get a Claude API answer with citations that Web Search can include?
  - id: gemini_api_answer
    intent: Ask a Gemini model through its API
    question: How do I compare the API answer from Gemini with what the app shows?
  - id: perplexity_api_answer
    intent: Ask a Perplexity model through its API
    question: How do I get a Perplexity API answer with its citations?
  phrasing_ops: 8
  slug: superagnt-com-seo-ai-visibility-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Backlink profiles, referring domains, and link gaps.
  name: 'superagnt-com SEO: Backlinks API'
  phrasing_intents:
  - id: backlinks_summary
    intent: Summarize a site's backlink profile
    question: How many backlinks and referring domains does a site have?
  - id: referring_domains
    intent: List domains linking to a target
    question: Which websites link to my competitor?
  - id: backlink_gap
    intent: Find competitors' backlink sources you lack
    question: Which sites link to my competitors but not to me?
  phrasing_ops: 3
  slug: superagnt-com-seo-backlinks-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: What competitor domains rank for and where you overlap.
  name: 'superagnt-com SEO: Competitors API'
  phrasing_intents:
  - id: ranked_keywords
    intent: List keywords a domain ranks for
    question: Which keywords is a competitor ranking for in Google?
  - id: keyword_gap
    intent: Compare two domains' keyword rankings
    question: Which keywords does a competitor rank for that I don't?
  - id: competitors
    intent: Find a domain's organic competitors
    question: Who are the top organic competitors for a domain?
  - id: domain_overview
    intent: Summarize a domain's organic footprint
    question: How many keywords does a domain rank for and what's its estimated traffic?
  - id: backlink_gap
    intent: Find sites linking to competitors but not you
    question: Which websites link to my competitors but not to me?
  phrasing_ops: 5
  slug: superagnt-com-seo-competitors-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'Keyword research: ideas, volume, difficulty, intent.'
  name: 'superagnt-com SEO: Keywords API'
  phrasing_intents:
  - id: keyword_ideas
    intent: Expand seed keywords into keyword ideas
    question: How do I get keyword ideas from a list of seed keywords?
  - id: keyword_overview
    intent: Get search metrics for exact keywords
    question: What search volume, CPC and competition do specific keywords have?
  - id: search_intent
    intent: Classify keywords by search intent
    question: Is a keyword informational, navigational, commercial or transactional?
  - id: ranked_keywords
    intent: Find keywords a domain ranks for
    question: Which keywords does a domain currently rank for in Google?
  - id: keyword_gap
    intent: Compare organic rankings between two domains
    question: Which keywords does my competitor rank for that I don't?
  phrasing_ops: 5
  slug: superagnt-com-seo-keywords-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Live Google search results.
  name: 'superagnt-com SEO: Search API'
  phrasing_intents:
  - id: google_search
    intent: Get live Google search results for a keyword
    question: Which pages rank for a keyword on Google right now?
  - id: google_ai_mode_search
    intent: Get Google's AI Mode answer with cited sources
    question: How does Google's AI Mode answer a question and which pages does it cite?
  phrasing_ops: 2
  slug: superagnt-com-seo-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Instant single-page on-page audits.
  name: 'superagnt-com SEO: Site audit API'
  phrasing_intents:
  - id: page_audit
    intent: Audit a page's on-page SEO
    question: Is my page missing title and meta tags?
  phrasing_ops: 1
  slug: superagnt-com-seo-site-audit-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: What technologies a website runs, and which sites run a technology.
  name: 'superagnt-com SEO: Technology API'
  phrasing_intents:
  - id: tech_stack
    intent: Detect the technologies a website runs
    question: What CMS, analytics and payment tools does a website use?
  - id: tech_search
    intent: Find websites running certain technologies
    question: Which websites use Shopify and Klaviyo?
  phrasing_ops: 2
  slug: superagnt-com-seo-technology-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Discover companies that match a set of criteria.
  name: 'superagnt-com superagnt Lead APIs: Companies — Discover API'
  phrasing_intents:
  - id: companies_discover
    intent: Find companies matching a query
    question: How do I find companies in a given industry or location?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-companies-discover-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: List the email addresses found for a company domain.
  name: 'superagnt-com superagnt Lead APIs: Companies — Email API'
  phrasing_intents:
  - id: companies_domain_emails
    intent: Find email addresses for a company domain
    question: Can I get personal and generic email addresses for a company's domain?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-companies-email-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Enrich companies with firmographic data.
  name: 'superagnt-com superagnt Lead APIs: Companies — Enrich API'
  phrasing_intents:
  - id: companies_enrich
    intent: Enrich a company with firmographic data
    question: What industry, headcount and funding does a company have?
  - id: companies_bulk_enrich
    intent: Bulk enrich up to 100 companies
    question: Can I enrich a list of company names or domains in one call?
  phrasing_ops: 2
  slug: superagnt-com-superagnt-lead-apis-companies-enrich-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Funding, competitors, and technographics for a company.
  name: 'superagnt-com superagnt Lead APIs: Companies — Intelligence API'
  phrasing_intents:
  - id: companies_intelligence
    intent: Get funding, competitor or tech stack signal for a company
    question: Who are a company's investors and how much funding has it raised?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-companies-intelligence-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Search the company graph by structured filters.
  name: 'superagnt-com superagnt Lead APIs: Companies — Search API'
  phrasing_intents:
  - id: companies_search
    intent: Search companies in the company graph
    question: Which companies use a given technology stack?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-companies-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Find, verify, and enrich professional email addresses.
  name: 'superagnt-com superagnt Lead APIs: People — Email API'
  phrasing_intents:
  - id: people_email_finder
    intent: Find a professional email for a person
    question: Can I get a verified email for a person at a company?
  - id: people_email_verifier
    intent: Verify an email's deliverability and reputation
    question: Is this email address deliverable and reputable?
  phrasing_ops: 2
  slug: superagnt-com-superagnt-lead-apis-people-email-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Enrich people with structured profile data.
  name: 'superagnt-com superagnt Lead APIs: People — Enrich API'
  phrasing_intents:
  - id: people_enrich
    intent: Enrich a person with normalized fields
    question: How do I get a person's job title, company and location from their email or LinkedIn URL?
  - id: people_bulk_enrich
    intent: Bulk enrich people
    question: Can I enrich up to 100 people in one call?
  phrasing_ops: 2
  slug: superagnt-com-superagnt-lead-apis-people-enrich-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Find mobile phone numbers from a profile.
  name: 'superagnt-com superagnt Lead APIs: People — Mobile API'
  phrasing_intents:
  - id: people_find_mobile
    intent: Find a mobile number for a person
    question: Can I find a mobile phone number from just a name and company?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-people-mobile-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Search the people graph by structured filters.
  name: 'superagnt-com superagnt Lead APIs: People — Search API'
  phrasing_intents:
  - id: people_search
    intent: Search people by job title, company or location
    question: Can I find people by job title and company?
  phrasing_ops: 1
  slug: superagnt-com-superagnt-lead-apis-people-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The TikTok: Collections API from superagnt-com — 1 operation(s) for tiktok: collections.'
  name: 'superagnt-com TikTok: Collections API'
  phrasing_intents:
  - id: Collection_Videos_Details
    intent: Get a TikTok collection and its videos
    question: Can I see the videos in a TikTok collection?
  phrasing_ops: 1
  slug: superagnt-com-tiktok-collections-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The TikTok: Search API from superagnt-com — 2 operation(s) for tiktok: search.'
  name: 'superagnt-com TikTok: Search API'
  phrasing_intents:
  - id: Search_Accounts
    intent: Search TikTok accounts (POST)
    question: Can I POST a TikTok account search?
  - id: getV1DataTiktokSearchAccountsQuery
    intent: Search TikTok accounts by keyword
    question: How do I find TikTok accounts matching a keyword?
  - id: Search_Videos
    intent: Search TikTok videos by keyword
    question: How do I find TikTok videos with a keyword?
  - id: postV1DataTiktokSearchGeneralQuery
    intent: Search TikTok videos (POST)
    question: Can I POST a TikTok video search?
  phrasing_ops: 4
  slug: superagnt-com-tiktok-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The TikTok: User API from superagnt-com — 3 operation(s) for tiktok: user.'
  name: 'superagnt-com TikTok: User API'
  phrasing_intents:
  - id: User_s_Videos
    intent: List a TikTok user's videos
    question: How do I get the videos posted by a TikTok creator?
  - id: postV1DataTiktokUserVideos
    intent: List a TikTok user's videos (POST)
    question: Is there a POST form of the TikTok videos list?
  - id: User_s_Videos_Continuation
    intent: Get the next page of a TikTok user's videos
    question: How do I fetch the next batch of a TikTok user's videos?
  - id: User_s_Details
    intent: Get a TikTok user's profile details
    question: What profile details can I get for a TikTok user?
  - id: postV1DataTiktokUserDetails
    intent: Get a TikTok user's profile details (POST)
    question: Is there a POST form of the TikTok user details lookup?
  phrasing_ops: 5
  slug: superagnt-com-tiktok-user-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The TikTok: Video API from superagnt-com — 1 operation(s) for tiktok: video.'
  name: 'superagnt-com TikTok: Video API'
  phrasing_intents:
  - id: Video_Details
    intent: Get TikTok video details
    question: How do I get the details of a TikTok video by its ID?
  - id: postV1DataTiktokVideoDetails
    intent: Get TikTok video details (POST)
    question: Is there a POST form of the TikTok video details call?
  phrasing_ops: 2
  slug: superagnt-com-tiktok-video-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Discover the URLs on a website.
  name: 'superagnt-com Web: Map API'
  phrasing_intents:
  - id: map
    intent: Discover a website's URLs
    question: What links does a website have that I could scrape?
  phrasing_ops: 1
  slug: superagnt-com-web-map-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Extract the content of a single web page.
  name: 'superagnt-com Web: Scrape API'
  phrasing_intents:
  - id: scrape
    intent: Scrape a web page
    question: How do I get the main content of a web page as clean markdown?
  phrasing_ops: 1
  slug: superagnt-com-web-scrape-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Search the web and optionally scrape the results.
  name: 'superagnt-com Web: Search API'
  phrasing_intents:
  - id: search
    intent: Search the web and return snippets
    question: How do I get snippets of web pages that match a search?
  phrasing_ops: 1
  slug: superagnt-com-web-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: A set of AI related services
  name: 'superagnt-com X (Twitter): AI API'
  phrasing_intents:
  - id: Topic_Classification_get__ai_topic_classification
    intent: Classify the topic of a text
    question: What recurring themes can I extract from a piece of text?
  - id: Named_Entity_Recognition_get__ai_named_entity_recognition
    intent: Find people, organizations and locations in text
    question: Which people, organizations or locations are mentioned in a post?
  - id: Sentiment_Analysis_get__ai_sentiment_analysis
    intent: Analyze the sentiment of text
    question: Is this text positive, negative or neutral?
  phrasing_ops: 3
  slug: superagnt-com-x-twitter-ai-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): Hashtag API from superagnt-com — 2 operation(s) for x (twitter): hashtag.'
  name: 'superagnt-com X (Twitter): Hashtag API'
  phrasing_intents:
  - id: Hashtag_get__hashtag_hashtag
    intent: Get X (Twitter) hashtag results
    question: How many X (Twitter) posts use a given hashtag?
  - id: Hashtag_post__hashtag_hashtag
    intent: Search X (Twitter) hashtag results
    question: Can I search X (Twitter) posts by hashtag with a POST body?
  - id: Hashtag_Continuation_get__hashtag_hashtag_continuation
    intent: Get the next X (Twitter) hashtag page
    question: How do I fetch the next page of hashtag results?
  - id: Hashtag_Continuation_post__hashtag_hashtag_continuation
    intent: Continue X (Twitter) hashtag results
    question: Can I continue hashtag results with a POST body?
  phrasing_ops: 4
  slug: superagnt-com-x-twitter-hashtag-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): Lists API from superagnt-com — 3 operation(s) for x (twitter): lists.'
  name: 'superagnt-com X (Twitter): Lists API'
  phrasing_intents:
  - id: Lists_Tweets_Continuation_get__lists_tweets_continuation
    intent: Get the next page of a list's tweets
    question: How do I fetch the next batch of tweets from a Twitter list after a continuation token?
  - id: Lists_Tweets_get__lists_tweets
    intent: List tweets in a Twitter list
    question: What tweets are on a given Twitter list?
  - id: Lists_Details_get__lists_details
    intent: Get a Twitter list's public details
    question: Who owns a public Twitter list and what is its description?
  phrasing_ops: 3
  slug: superagnt-com-x-twitter-lists-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): Search API from superagnt-com — 3 operation(s) for x (twitter): search.'
  name: 'superagnt-com X (Twitter): Search API'
  phrasing_intents:
  - id: Search_Continuation_get__search_search_continuation
    intent: Get the next page of a search continuation
    question: How do I fetch more results after a search continuation token?
  - id: Search_Continuation_post__search_search_continuation
    intent: Continue a search with a POST body
    question: Can I send a search continuation in a POST body instead of a query string?
  - id: Geo_Search___Beta__get__search_geo
    intent: Search X by location
    question: Can I search X for a location near a latitude and longitude?
  - id: Search_get__search_search
    intent: Search X posts
    question: How do I search X for a keyword?
  - id: Search_post__search_search
    intent: Search X posts with a POST body
    question: Can I send a search query in a POST body?
  phrasing_ops: 5
  slug: superagnt-com-x-twitter-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: Translate Service
  name: 'superagnt-com X (Twitter): Translation API'
  phrasing_intents:
  - id: Detect_post__translate_detect
    intent: Detect the language of a text
    question: How do I find out which language a piece of text is in?
  - id: Translate_post__translate
    intent: Translate text into another language
    question: How do I translate a tweet into another language?
  phrasing_ops: 2
  slug: superagnt-com-x-twitter-translation-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): Trends API from superagnt-com — 2 operation(s) for x (twitter): trends.'
  name: 'superagnt-com X (Twitter): Trends API'
  phrasing_intents:
  - id: Available_Locations___Beta__get__trends_available
    intent: List locations where X trends are available
    question: Which locations can I get X trends for?
  - id: Get_trends_near_a_location__Beta__get__trends
    intent: Get trending topics for a location
    question: What topics are trending right now in a city or country?
  phrasing_ops: 2
  slug: superagnt-com-x-twitter-trends-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): Tweet API from superagnt-com — 7 operation(s) for x (twitter): tweet.'
  name: 'superagnt-com X (Twitter): Tweet API'
  phrasing_intents:
  - id: Tweet_Replies_Continuation_get__tweet_replies_continuation
    intent: Get the next replies for a tweet
    question: How do I fetch the next batch of replies to a tweet after the first page?
  - id: Tweet_Replies_Continuation_post__tweet_replies_continuation
    intent: Get the next replies for a tweet (POST)
    question: Is there a POST form of the replies continuation?
  - id: Tweet_User_Favoriters_Continuation_get__tweet_favoriters_continuation
    intent: Get the next favoriters of a tweet
    question: How do I fetch the next page of users who favorited a tweet?
  - id: Tweet_User_Retweets_Continuation_get__tweet_retweets_continuation
    intent: Get the next retweeters of a tweet
    question: How do I fetch the next batch of users who retweeted a tweet?
  - id: Tweet_Details_get__tweet_details
    intent: Get a tweet's details
    question: What are the details of a specific X tweet?
  - id: Tweet_Details_post__tweet_details
    intent: Get a tweet's details (POST)
    question: Is there a POST form of the tweet details lookup?
  - id: Tweet_User_Favoriters_get__tweet_favoriters
    intent: List who favorited a tweet
    question: Which X users favorited a specific tweet?
  - id: Tweet_User_Retweets_get__tweet_retweets
    intent: List users who retweeted a tweet
    question: Who retweeted a given tweet?
  phrasing_ops: 10
  slug: superagnt-com-x-twitter-tweet-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The X (Twitter): User API from superagnt-com — 12 operation(s) for x (twitter): user.'
  name: 'superagnt-com X (Twitter): User API'
  phrasing_intents:
  - id: Continuation_User_s_Media_post__user_medias_continuation
    intent: Continue a user's media list
    question: How do I get more of a user's media after the first batch?
  - id: Continuation_User_s_Media_get__user_medias_continuation
    intent: Get a user's media with a continuation token
    question: How do I fetch the next batch of a user's media after the first page?
  - id: User_s_Media_post__user_medias
    intent: List a user's media via POST
    question: Can I get a user's media with a POST body instead of query parameters?
  - id: User_s_Media_get__user_medias
    intent: List a user's media
    question: What media has a user posted?
  - id: Continuation_User_s_Likes_post__user_likes_continuation
    intent: Continue a user's likes list
    question: How do I load the next page of a user's likes?
  - id: Continuation_User_s_Likes_get__user_likes_continuation
    intent: Get a user's likes with a continuation token
    question: How do I fetch the next page of a user's liked tweets?
  - id: User_s_Likes_get__user_likes
    intent: List a user's liked tweets
    question: Which tweets has a user liked?
  - id: User_s_Likes_post__user_likes
    intent: List a user's liked tweets via POST
    question: Can I get a user's likes with a POST body?
  phrasing_ops: 23
  slug: superagnt-com-x-twitter-user-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Audio API from superagnt-com — 3 operation(s) for youtube: audio.'
  name: 'superagnt-com YouTube: Audio API'
  phrasing_intents:
  - id: Audio_Videos_Continuation
    intent: Get more videos for an audio
    question: Can I fetch the next page of videos published under an audio?
  - id: Audio_Videos
    intent: List the latest videos for an audio
    question: Which videos were published most recently under a given audio?
  - id: Audio_Details
    intent: Get details about an audio
    question: What details are available for a given audio?
  phrasing_ops: 3
  slug: superagnt-com-youtube-audio-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Channel API from superagnt-com — 9 operation(s) for youtube: channel.'
  name: 'superagnt-com YouTube: Channel API'
  phrasing_intents:
  - id: Channel_Search_Continuation
    intent: Get the next page of a channel search
    question: Can I fetch more results for a YouTube channel search using a continuation token?
  - id: Channel_Search
    intent: Search a YouTube channel's content
    question: How do I search a YouTube channel's videos by keyword?
  - id: Channel_Shorts
    intent: Get a channel's latest shorts
    question: What are the most recent shorts from a YouTube channel?
  - id: Channel_Videos_Continuation
    intent: Get the next page of a channel's videos
    question: Can I fetch the next batch of a channel's videos with a continuation token?
  - id: Channel_Details
    intent: Get a YouTube channel's details
    question: What are the full details of a YouTube channel?
  - id: Youtube_Channel_ID
    intent: Find a YouTube channel's ID from its name
    question: How do I get a YouTube channel's ID from its channel name?
  - id: Channel_Videos
    intent: Get a channel's latest videos
    question: What are the newest videos a YouTube channel has published?
  - id: POST_Channel_Videos
    intent: Get a YouTube channel's videos
    question: How do I fetch a YouTube channel's video list?
  phrasing_ops: 10
  slug: superagnt-com-youtube-channel-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Screenshot API from superagnt-com — 1 operation(s) for youtube: screenshot.'
  name: 'superagnt-com YouTube: Screenshot API'
  phrasing_intents:
  - id: Video_Screenshot
    intent: Take a screenshot of a YouTube video at a timestamp
    question: Can I grab a still image of a YouTube video at a specific second?
  phrasing_ops: 1
  slug: superagnt-com-youtube-screenshot-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Search API from superagnt-com — 2 operation(s) for youtube: search.'
  name: 'superagnt-com YouTube: Search API'
  phrasing_intents:
  - id: Youtube_Search_Continuation
    intent: Get the next YouTube search page
    question: How do I fetch the next page of YouTube search results after the first one?
  - id: Youtube_Search
    intent: Search YouTube videos
    question: How do I search YouTube videos for a keyword?
  phrasing_ops: 2
  slug: superagnt-com-youtube-search-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Trending API from superagnt-com — 1 operation(s) for youtube: trending.'
  name: 'superagnt-com YouTube: Trending API'
  phrasing_intents:
  - id: Trending_Videos
    intent: List trending YouTube videos for a country
    question: What videos are trending on YouTube in a given country?
  phrasing_ops: 1
  slug: superagnt-com-youtube-trending-api
- baseURL: https://api.superagnt.com
  baseurl_source: declared
  description: 'The YouTube: Video API from superagnt-com — 7 operation(s) for youtube: video.'
  name: 'superagnt-com YouTube: Video API'
  phrasing_intents:
  - id: Video_Recommendation_Continuation
    intent: Get the next page of video recommendations
    question: How do I load more recommended videos after the first page?
  - id: Video_Recommendation
    intent: Get recommended videos for a video
    question: What videos are recommended after a given video?
  - id: Video_Comments
    intent: Get comments on a video
    question: How do I read the comments under a YouTube video?
  - id: Video_Subtitles
    intent: Get available subtitles for a video
    question: Which subtitles are available for a YouTube video?
  - id: Video_Details
    intent: Get public details of a video
    question: What public details are available for a YouTube video?
  - id: Video_Data
    intent: Get downloadable links for a video
    question: Where do I get the downloadable links for a video?
  - id: Video_Comments_Continuation
    intent: Get the next page of a video's comments
    question: How do I load more comments on a video after the first page?
  phrasing_ops: 7
  slug: superagnt-com-youtube-video-api
artifact_total: 71
common:
- group: other
  href: https://artifacts.apis.io/superagnt-com/capabilities/superagnt-com-capability-edges.yml
  title: superagnt-com Business Capability Map
  type: CapabilityMap
  url: capabilities/superagnt-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/superagnt-com/data-model/superagnt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superagnt-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/superagnt-com/agentic-access/superagnt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superagnt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/superagnt-com/rules/superagnt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/superagnt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/superagnt-com/vocabulary/superagnt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superagnt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/superagnt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/superagnt-com/authentication/superagnt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superagnt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/superagnt-com/errors/superagnt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superagnt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superagnt-com/conformance/superagnt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superagnt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superagnt-com/llms/superagnt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superagnt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/superagnt-com/mcp/superagnt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superagnt-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/superagnt-com/well-known/superagnt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superagnt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/superagnt-com/hosts/superagnt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superagnt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/superagnt-com/vendors/superagnt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superagnt-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/superagnt-com/packages/superagnt-com-packages.yml
  title: ''
  type: SDKs
  url: packages/superagnt-com-packages.yml
- group: build
  href: https://artifacts.apis.io/superagnt-com/packages/superagnt-com-packages.yml
  title: ''
  type: Packages
  url: packages/superagnt-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.superagnt.com/tools/webhooks
- group: auth
  title: ''
  type: Security
  url: https://www.superagnt.com/security
- group: auth
  href: https://artifacts.apis.io/superagnt-com/security/superagnt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superagnt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superagnt-com/security/superagnt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superagnt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superagnt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.superagnt.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.superagnt.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.superagnt.com/docs/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.superagnt.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.superagnt.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superagnt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superagnt.com/pricing
- group: start
  href: https://app.superagnt.com/signup
  title: ''
  type: SignUp
  url: https://app.superagnt.com/signup?utm_source=nav-toolkit-cta
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superagnt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superagnt.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/superagnt/workspace
- group: commercial
  href: https://artifacts.apis.io/superagnt-com/terms/superagnt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superagnt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superagnt-com/privacy/superagnt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superagnt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superagnt-com/eligibility/superagnt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superagnt-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superagnt-com/ai-preferences/superagnt-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superagnt-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superagnt-com/data-license/superagnt-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superagnt-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/leverage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/supereo-audit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/claude-marketing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/claude-seo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/x-twitter-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/reddit-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superagnt/meta-ads-library-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://superagnt.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://superagnt.com/openapi.json
  - status: 401
    url: https://api.superagnt.com/mcp
  - status: 200
    url: https://superagnt.com/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Superagnt provides a unified MCP server that delivers social data enrichment, web scraping, a PostgreSQL database, memory, file storage, queues, webhooks, and scheduling capabilities through a single API key. Agents can access LinkedIn, Instagram, TikTok, X (Twitter), YouTube, Reddit, Facebook, and web content, with usage metered per call. The platform offers SDKs, tools, and a developer portal for easy integration, plus tiered pricing and a no‑card trial.
image: https://www.superagnt.com/og/home.png
json_schemas:
- name: AgntMeta
  property_count: 0
  slug: superagnt-com-agnt-meta
- name: CompaniesBulkEnrichRequest
  property_count: 0
  slug: superagnt-com-companies-bulk-enrich-request
- name: CompaniesBulkEnrichResponse
  property_count: 0
  slug: superagnt-com-companies-bulk-enrich-response
- name: CompaniesDiscoverRequest
  property_count: 0
  slug: superagnt-com-companies-discover-request
- name: CompaniesDiscoverResponse
  property_count: 0
  slug: superagnt-com-companies-discover-response
- name: CompaniesDomainEmailsRequest
  property_count: 0
  slug: superagnt-com-companies-domain-emails-request
layout: provider
mcp_servers:
- description: Remote MCP server at api.superagnt.com.
  name: superagnt-com MCP Server
  slug: superagnt-com-mcp-yml
modified: '2026-10-29'
name: superagnt-com
nav: Providers
network: true
overview: 'superagnt-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Facebook: Facebook Download Media API, Facebook: Facebook Groups Details/Posts API, Facebook: Facebook Marketplace Listings API, and 55 more. Tagged areas include MCP, Data Enrichment, Agent Toolkit, API Platform, and Social Data.


  The superagnt-com catalog on APIs.io includes 1 Spectral governance ruleset.


  superagnt-com''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 39 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: superagnt-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: superagnt-com-rules
score:
  band: strong
  composite: 54.8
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
    base: 53.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 56.8
    developer_ergonomics: 66.7
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/superagnt-com/superagnt-com-2026-11-03T144032.png
security:
- kind: authentication
  name: superagnt-com Authentication
  slug: superagnt-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: superagnt-com Domain Security
  slug: superagnt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: superagnt-com Vulnerability Disclosure
  slug: superagnt-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: get-company-by-domain
  slug: superagnt-com-get-company-by-domain
  url: https://artifacts.apis.io/superagnt-com/skills/superagnt-com-get-company-by-domain.md
slug: superagnt-com
tags:
- MCP
- Data Enrichment
- Agent Toolkit
- API Platform
- Social Data
website: https://superagnt.com/
---
