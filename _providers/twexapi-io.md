---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: twexapi-io Agentic Access
  operation_count: 141
  slug: twexapi-io-agentic-access
  summary_line: 141 operations · 34 acting
api_count: 2
apis:
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The All Tweets Replies Endpoints API from twexapi-io — 2 operation(s) for all tweets replies endpoints.
  name: twexapi-io All Tweets Replies Endpoints API
  phrasing_intents:
  - id: get_all_tweets_replies_cursor_api_twitter_tweets_replies_page_post
    intent: Get a user's tweets and replies page by page
    question: How do I page through all tweets and replies a user posted?
  - id: get_all_tweets_replies_api_twitter__screen_name__tweets_replies__count__get
    intent: Get a user's tweets and replies
    question: Can I get every tweet and reply a user posted?
  phrasing_ops: 2
  slug: twexapi-io-all-tweets-replies-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Article Endpoints API from twexapi-io — 9 operation(s) for article endpoints.
  name: twexapi-io Article Endpoints API
  phrasing_intents:
  - id: x_article_api_x_article_post
    intent: Fetch full text of X articles
    question: Can I get the full text and media links behind several X posts from my account?
  - id: x_article_markdown_api_x_article__tweet_id__markdown_get
    intent: Get an X article as clean Markdown
    question: Can I get an X long-form article as clean Markdown for my RAG pipeline?
  - id: article_create_draft_x_articles_draft_post
    intent: Create an empty article draft
    question: How do I start writing an X article before I set the title and content?
  - id: article_update_cover_x_articles__article_id__cover_put
    intent: Set the cover image of an article draft
    question: Can I add a cover image to an article draft I'm building?
  - id: article_update_title_x_articles__article_id__title_put
    intent: Set the title of an article draft
    question: How do I give my article draft a title?
  - id: article_update_content_x_articles__article_id__content_put
    intent: Set the content of an article draft
    question: How do I write the body of my article draft in Markdown?
  - id: article_publish_x_articles__article_id__publish_post
    intent: Publish an article draft
    question: How do I publish an article draft I've been building?
  - id: article_publish_all_in_one_x_articles_publish_post
    intent: Publish an article in one step
    question: Can I publish a complete X article in a single call without creating a draft?
  phrasing_ops: 9
  slug: twexapi-io-article-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Balance Endpoints API from twexapi-io — 1 operation(s) for balance endpoints.
  name: twexapi-io Balance Endpoints API
  phrasing_intents:
  - id: get_balance_api_balance_get
    intent: Get my account balance
    question: What is my current account balance?
  phrasing_ops: 1
  slug: twexapi-io-balance-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Communities Endpoints API from twexapi-io — 7 operation(s) for communities endpoints.
  name: twexapi-io Communities Endpoints API
  phrasing_intents:
  - id: get_community_members_page_endpoint_twitter_community_members_page_post
    intent: Get the next page of a community's members
    question: How do I fetch the next page of members for a community after the first page?
  - id: get_community_tweets_page_endpoint_twitter_community_tweets_page_post
    intent: Get the next page of a community's tweets
    question: How do I fetch the next page of tweets for a community?
  - id: search_community_endpoint_twitter_community_search_post
    intent: Search communities
    question: Which communities exist that match a keyword?
  - id: get_community_endpoint_twitter_community__community_id__get
    intent: Get a community
    question: What are the details of a community?
  - id: search_community_tweets_endpoint_twitter_community_search_tweets_post
    intent: Search a community's tweets
    question: Can I search a community's tweets for a keyword?
  - id: get_community_members_endpoint_twitter_community__community_id__members__target_count__get
    intent: Get a number of a community's members
    question: Can I get a specific number of members from a community?
  - id: get_community_tweets_endpoint_twitter_community__community_id__tweets__tweet_type___target_count__get
    intent: Get a Twitter community's tweets
    question: How do I get the latest tweets from a Twitter community?
  phrasing_ops: 7
  slug: twexapi-io-communities-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Cookie Endpoints API from twexapi-io — 2 operation(s) for cookie endpoints.
  name: twexapi-io Cookie Endpoints API
  phrasing_intents:
  - id: get_cookie_by_auth_token_endpoint_twitter__auth_token__cookie_get
    intent: Convert an auth token to a Twitter cookie
    question: How do I turn my auth token into a cookie I can use for Twitter requests?
  - id: get_user_info_by_auth_token_endpoint_twitter__auth_token__user_info_get
    intent: Get Twitter user info from an auth token
    question: How do I fetch the Twitter user profile behind an auth token?
  phrasing_ops: 2
  slug: twexapi-io-cookie-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Delegate Endpoints API from twexapi-io — 2 operation(s) for delegate endpoints.
  name: twexapi-io Delegate Endpoints API
  phrasing_intents:
  - id: delegate_invites
    intent: List pending account delegation invitations
    question: Which accounts have invited me to delegate their X account?
  - id: delegate_accept
    intent: Accept an account delegation invitation
    question: How do I accept an invitation to delegate an X account?
  phrasing_ops: 2
  slug: twexapi-io-delegate-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The DM Endpoints API from twexapi-io — 5 operation(s) for dm endpoints.
  name: twexapi-io DM Endpoints API
  phrasing_intents:
  - id: dm_status_api_v2_v2_dm_status_post
    intent: Check who I can DM
    question: Can I send a direct message to a Twitter user?
  - id: send_dm_api_v3_v3_twitter_send_dm_post
    intent: Send a direct message
    question: How do I send a DM to someone on X?
  - id: dm_history_api_v3_v3_twitter_dm_history_post
    intent: Get a DM conversation
    question: How do I read the history of a direct message conversation?
  - id: dm_media_api_v3_v3_twitter_dm_media_post
    intent: Play a media attachment from a DM
    question: How do I get a playable link for a photo or video sent in a DM?
  - id: conversations_api_v3_v3_twitter_conversations_post
    intent: List DM conversations
    question: What direct message conversations do I have?
  phrasing_ops: 5
  slug: twexapi-io-dm-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Followers & Following Endpoints API from twexapi-io — 13 operation(s) for followers & following endpoints.
  name: twexapi-io Followers & Following Endpoints API
  phrasing_intents:
  - id: get_followers_apiendpoint_twitter_followers__screen_name___count__get
    intent: Get a user's followers in bulk
    question: How do I pull the first 5000 followers of a Twitter user in one call?
  - id: get_followers_task_status_twitter_followers_task__task_id__status_get
    intent: Check a large followers task
    question: Has my bulk followers request finished yet?
  - id: get_followers_task_next_page_twitter_followers_task__task_id__next_get
    intent: Consume the next page of a followers task
    question: How do I fetch the next page of a long followers export?
  - id: get_followers_cursor_apiendpoint_twitter_followers_page_post
    intent: Get a user's Twitter followers
    question: How do I page through a Twitter user's followers?
  - id: get_following_cursor_apiendpoint_twitter_following_page_post
    intent: Get a user's Twitter following
    question: How do I get who a Twitter user follows?
  - id: get_following_apiendpoint_twitter_following__screen_name___count__get
    intent: Get a user's Twitter following
    question: How do I get a Twitter user's following list in one call?
  - id: get_following_task_status_twitter_following_task__task_id__status_get
    intent: Check a large following task
    question: Has my bulk following request finished yet?
  - id: get_following_task_next_page_twitter_following_task__task_id__next_get
    intent: Consume the next page of a large following task
    question: How do I page through a large Twitter following task once it returns a task ID?
  phrasing_ops: 13
  slug: twexapi-io-followers-following-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Grok Endpoints API from twexapi-io — 3 operation(s) for grok endpoints.
  name: twexapi-io Grok Endpoints API
  phrasing_intents:
  - id: grok_ask_api_v3_twitter_grok_ask_post
    intent: Ask Grok a question with a Twitter cookie
    question: How do I ask Grok a question using my own Twitter session cookie?
  - id: grok_history_api_v3_twitter_grok_history_post
    intent: List my Grok chat history
    question: What chat conversations has Grok saved for me?
  - id: grok_conversation_api_v3_twitter_grok_conversation_post
    intent: Get one Grok chat conversation
    question: Can I read the full text of one Grok chat conversation?
  phrasing_ops: 3
  slug: twexapi-io-grok-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Lists Endpoints API from twexapi-io — 7 operation(s) for lists endpoints.
  name: twexapi-io Lists Endpoints API
  phrasing_intents:
  - id: create_list_api_endpoint_twitter_list_create_post
    intent: Create a Twitter list
    question: How do I create a private Twitter list through the API?
  - id: get_list_tweets_page_endpoint_twitter_list_tweets_page_post
    intent: Get the next page of a list's tweets
    question: How do I fetch the next page of tweets from a list after the cursor?
  - id: get_list_subscribers_endpoint_twitter_list__list_id__subscribers__target_count__get
    intent: Get subscribers of a list
    question: Who subscribes to a particular Twitter list?
  - id: get_list_members_page_endpoint_twitter_list_members_page_post
    intent: Get the next page of a list's members
    question: How do I fetch the next page of members on a list?
  - id: search_list_endpoint_twitter_list_search_post
    intent: Search Twitter lists
    question: How do I search Twitter lists by keyword?
  - id: get_list_tweets_endpoint_twitter_list__list_id__tweets__target_count__get
    intent: Get tweets from a list
    question: What tweets are on a particular list?
  - id: get_list_members_endpoint_twitter_list__list_id__members__target_count__get
    intent: Get members of a list
    question: Who are the members of a Twitter list?
  phrasing_ops: 7
  slug: twexapi-io-lists-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Search Endpoints API from twexapi-io — 6 operation(s) for search endpoints.
  name: twexapi-io Search Endpoints API
  phrasing_intents:
  - id: get_data_page_twitter_advanced_search_page_post
    intent: Search Twitter by page with cursor pagination
    question: How do I scrape tweets matching keywords with cursor pagination?
  - id: get_cashtags_twitter_cashtags_post
    intent: Search tweets by cashtag
    question: Can I find tweets mentioning a stock ticker like $AAPL?
  - id: get_hashtags_twitter_hashtags_post
    intent: Search tweets by hashtag
    question: How do I pull tweets containing a particular hashtag?
  - id: search_paid_partnerships
    intent: Find a creator's paid partnership tweets
    question: How do I find a Twitter user's paid partnership posts?
  - id: shadowban_check
    intent: Check a Twitter account for shadowban and reply visibility
    question: Is a Twitter account shadowbanned or replying deboosted?
  - id: get_data_twitter_advanced_search_post
    intent: Search Twitter with multiple terms and filters
    question: How do I run a multi-term Twitter search with filters?
  phrasing_ops: 6
  slug: twexapi-io-search-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Sentiment Analysis Endpoints API from twexapi-io — 1 operation(s) for sentiment analysis endpoints.
  name: twexapi-io Sentiment Analysis Endpoints API
  phrasing_intents:
  - id: sentiment_analysis_endpoint_twitter_tweets_sentiment_post
    intent: Analyze the sentiment of a tweet
    question: How do I get a sentiment score for a piece of X text?
  phrasing_ops: 1
  slug: twexapi-io-sentiment-analysis-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Timeline Endpoints API from twexapi-io — 2 operation(s) for timeline endpoints.
  name: twexapi-io Timeline Endpoints API
  phrasing_intents:
  - id: get_user_timeline_page_api_twitter__screen_name__timeline_page_post
    intent: Get one page of a user's timeline
    question: How do I fetch a single page of a Twitter user's timeline?
  - id: get_user_timeline_fill_api_twitter__screen_name__timeline_post
    intent: Get a user's timeline and fill a count
    question: Can I get a Twitter user's timeline and fill a specific number of tweets?
  phrasing_ops: 2
  slug: twexapi-io-timeline-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Trending Endpoints API from twexapi-io — 5 operation(s) for trending endpoints.
  name: twexapi-io Trending Endpoints API
  phrasing_intents:
  - id: get_global_trending_countries_api_twitter_global_trending_countries_get
    intent: List countries that can be used for trending
    question: Which countries can I filter global Twitter trends by?
  - id: get_global_trending_topics_api_twitter_global_trending_topics_get
    intent: List global topic categories for trending
    question: What topic categories can I use to filter global trending tweets?
  - id: get_global_trending_contents_api_twitter_global_trending_contents_get
    intent: List content tags for a country and topic
    question: What content tags can I use to narrow global trending tweets in a country?
  - id: get_global_trending_tweets_api_twitter_global_trending_tweets_get
    intent: Get trending tweets for a country
    question: What tweets are trending right now in a country?
  - id: get_trending_api_twitter__country__trending_get
    intent: Get trending topics for a country
    question: What topics are trending on X Explore in a country?
  phrasing_ops: 5
  slug: twexapi-io-trending-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Tweet Actions Endpoints API from twexapi-io — 7 operation(s) for tweet actions endpoints.
  name: twexapi-io Tweet Actions Endpoints API
  phrasing_intents:
  - id: like_tweet_endpoint_twitter_tweets__tweet_id__like_post
    intent: Like a tweet
    question: How do I like a specific tweet on behalf of my account?
  - id: unfavorite_tweet_api_endpoint_twitter_tweets__tweet_id__like_delete
    intent: Unlike a tweet
    question: How do I unlike a tweet I liked?
  - id: retweet_tweet_endpoint_twitter_tweets__tweet_id__retweet_post
    intent: Retweet a tweet
    question: How do I retweet a tweet?
  - id: delete_retweet_api_endpoint_twitter_tweets__tweet_id__retweet_delete
    intent: Delete a retweet
    question: How do I delete a retweet I made?
  - id: create_tweet_thread_api_v3_twitter_tweets_create_thread_post
    intent: Create a tweet thread
    question: How do I post a thread of tweets in sequence?
  - id: create_tweet_twitter_tweets_create_post
    intent: Post a tweet or reply
    question: How do I post a new tweet?
  - id: quote_tweets_twitter_tweets_quote_post
    intent: Create a quote tweet
    question: How do I quote an existing tweet in a new post?
  - id: create_bookmark_endpoint_twitter_tweets__tweet_id__bookmark_post
    intent: Bookmark a tweet
    question: How do I save a tweet to my bookmarks?
  phrasing_ops: 10
  slug: twexapi-io-tweet-actions-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Tweet Engagement Endpoints API from twexapi-io — 3 operation(s) for tweet engagement endpoints.
  name: twexapi-io Tweet Engagement Endpoints API
  phrasing_intents:
  - id: get_retweeters_page_endpoint_twitter_tweets_retweeters_page_post
    intent: Get users who retweeted a tweet
    question: Who retweeted a given tweet?
  - id: get_favoriters_api_endpoint_twitter_tweets_favoriters_post
    intent: Get users who favorited a tweet
    question: Who favorited a particular tweet?
  - id: get_quotes_page_endpoint_twitter_tweets_quotes_page_post
    intent: Get quote tweets of a tweet
    question: Which tweets quote a given tweet?
  phrasing_ops: 3
  slug: twexapi-io-tweet-engagement-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Tweet Interaction Endpoints API from twexapi-io — 4 operation(s) for tweet interaction endpoints.
  name: twexapi-io Tweet Interaction Endpoints API
  phrasing_intents:
  - id: get_retweeters_endpoint_twitter_tweets__tweet_id__retweeters__target_count__get
    intent: Get the first N retweeters of a tweet
    question: Who retweeted a given tweet, up to a number I choose?
  - id: get_retweeters_page_endpoint_twitter_tweets_retweeters_page_post
    intent: Get retweeters of a tweet
    question: Who retweeted a given post?
  - id: get_quotes_endpoint_twitter_tweets_quotes_post
    intent: Get the first N quote tweets of a tweet
    question: Which users quoted a given tweet, up to a number I choose?
  - id: get_quotes_page_endpoint_twitter_tweets_quotes_page_post
    intent: Get quote tweets of a post
    question: What retweets quoting a given tweet exist?
  phrasing_ops: 4
  slug: twexapi-io-tweet-interaction-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Tweet Replies Endpoints API from twexapi-io — 2 operation(s) for tweet replies endpoints.
  name: twexapi-io Tweet Replies Endpoints API
  phrasing_intents:
  - id: get_replies_page_apiendpoint_twitter_tweets__tweet_id__replies_page_post
    intent: Get replies to a tweet with cursor pagination
    question: How do I scrape replies to a viral tweet without timing out?
  - id: get_replies_by_id_twitter_tweets__tweet_id__replies__count__get
    intent: Get replies to a tweet (legacy)
    question: Can I still fetch a set number of replies to a tweet with the older endpoint?
  phrasing_ops: 2
  slug: twexapi-io-tweet-replies-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Tweets Endpoints API from twexapi-io — 4 operation(s) for tweets endpoints.
  name: twexapi-io Tweets Endpoints API
  phrasing_intents:
  - id: tweet_detail_v2_api_v2_tweet_detail_post
    intent: Get detailed info for one or more tweets
    question: How do I get the full details of a single tweet by its ID?
  - id: tweet_thread_by_id_twitter_tweets_thread_by_id_post
    intent: Get all tweets in a thread
    question: How do I fetch every tweet in a thread from the root tweet?
  - id: get_tweets_by_ids_twitter_tweets_lookup_post
    intent: Look up several tweets by ID
    question: How do I fetch detailed info for a batch of tweets at once?
  - id: similar_tweets_api_twitter_tweets__tweet_id__similar_get
    intent: Find tweets similar to one
    question: What other tweets are similar to a given tweet?
  phrasing_ops: 4
  slug: twexapi-io-tweets-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Twitter Account Based in Endpoints API from twexapi-io — 1 operation(s) for twitter account based in endpoints.
  name: twexapi-io Twitter Account Based in Endpoints API
  phrasing_intents:
  - id: get_twitter_account_based_api_twitter_account_based_post
    intent: Get where a Twitter account is based
    question: Which country is a Twitter account based in?
  phrasing_ops: 1
  slug: twexapi-io-twitter-account-based-in-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Twitter Profile Actions Endpoints API from twexapi-io — 1 operation(s) for twitter profile actions endpoints.
  name: twexapi-io Twitter Profile Actions Endpoints API
  phrasing_intents:
  - id: modify_profile_bio_endpoint_twitter_profile_post
    intent: Update a Twitter profile bio and image
    question: How do I change my Twitter bio and profile picture?
  phrasing_ops: 1
  slug: twexapi-io-twitter-profile-actions-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Twitter User About Endpoints API from twexapi-io — 1 operation(s) for twitter user about endpoints.
  name: twexapi-io Twitter User About Endpoints API
  phrasing_intents:
  - id: get_twitter_user_about_by_screen_name_api_twitter__screen_name__about_get
    intent: Get a Twitter user's about details
    question: Where does a Twitter user live and work?
  phrasing_ops: 1
  slug: twexapi-io-twitter-user-about-endpoints-api
- baseURL: https://api.twexapi.io
  baseurl_source: declared
  description: The Users Endpoints API from twexapi-io — 7 operation(s) for users endpoints.
  name: twexapi-io Users Endpoints API
  phrasing_intents:
  - id: get_users_by_usernames_twitter_users_post
    intent: Look up Twitter users by username
    question: Can I get profile data for several Twitter users at once by their usernames?
  - id: block_user_apiendpoint_twitter_user_block_post
    intent: Block a Twitter user
    question: How do I block someone on Twitter?
  - id: unblock_user_api_endpoint_twitter_user_block_delete
    intent: Unblock a Twitter user
    question: How do I unblock someone I blocked on Twitter?
  - id: users_details_by_id_api_twitter_users_by_ids_post
    intent: Look up Twitter users by ID
    question: How do I get Twitter user profiles from their IDs?
  - id: account_verify_api_x_account_verify_post
    intent: Check a Twitter account's verification status
    question: Is this account blue verified or an official organization affiliate?
  - id: batch_get_user_account_status_endpoint
    intent: Check the account status of several Twitter users
    question: How do I check whether a batch of Twitter accounts are suspended or locked?
  - id: search_user_api_endpoint_twitter_search_user__keyword___target_count__get
    intent: Search Twitter users by keyword
    question: How do I find Twitter users matching a keyword?
  - id: follow_user_api_endpoint_twitter_user_follow_post
    intent: Follow a Twitter user
    question: How do I follow someone on Twitter?
  phrasing_ops: 9
  slug: twexapi-io-users-endpoints-api
artifact_total: 101
common:
- group: other
  href: https://artifacts.apis.io/twexapi-io/capabilities/twexapi-io-capability-edges.yml
  title: twexapi-io Business Capability Map
  type: CapabilityMap
  url: capabilities/twexapi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twexapi-io/agentic-access/twexapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twexapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/twexapi-io/rate-limits/twexapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twexapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twexapi-io/plans/twexapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twexapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/rules/twexapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/twexapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/json-ld/twexapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twexapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/twexapi-io/vocabulary/twexapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twexapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/twexapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/data-model/twexapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twexapi-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/twexapi-io/cli/twexapi-io-cli.yml
  title: ''
  type: CLI
  url: cli/twexapi-io-cli.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/conventions/twexapi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/twexapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/conventions/twexapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/twexapi-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://twexapi.io/contact
- group: auth
  href: https://artifacts.apis.io/twexapi-io/authentication/twexapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twexapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/errors/twexapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twexapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twexapi-io/conformance/twexapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twexapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/twexapi-io/llms/twexapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twexapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/twexapi-io/mcp/twexapi-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/twexapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/twexapi-io/mcp/twexapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/twexapi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/twexapi-io/well-known/twexapi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/twexapi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/twexapi-io/well-known/twexapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twexapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/twexapi-io/hosts/twexapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twexapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/twexapi-io/vendors/twexapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twexapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/twexapi-io/packages/twexapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/twexapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/twexapi-io/packages/twexapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/twexapi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/twexapi-io/security/twexapi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/twexapi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/twexapi-io/security/twexapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twexapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://twexapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.twexapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.twexapi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://twexapi.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://twexapi.io/get-started
- group: operate
  title: ''
  type: Support
  url: https://twexapi.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://twexapi.io/pricing.md
- group: start
  title: ''
  type: SignUp
  url: https://twexapi.io/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://twexapi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://twexapi.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twexapi-dev
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/twexapi
- group: commercial
  href: https://artifacts.apis.io/twexapi-io/terms/twexapi-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twexapi-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twexapi-io/eligibility/twexapi-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twexapi-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/twexapi-io/data-license/twexapi-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twexapi-io-data-license.yml
- group: other
  href: https://artifacts.apis.io/twexapi-io/privacy/twexapi-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twexapi-io-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/twexapi-dev/x-api-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/twexapi-dev/xapiclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/twexapi-dev/hermes-xapi
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://twexapi.io/openapi.json
  - status: null
    url: https://docs.twexapi.io/openapi.json
  - status: null
    url: https://docs.twexapi.io/mcp
  - status: 401
    url: https://api.twexapi.io/mcp
  - status: 200
    url: https://twexapi.io/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: TwexAPI provides a fast, credit‑based public data API for X (formerly Twitter) and AI agent integrations. Developers can access social data, perform analytics, and publish user‑authorized content using a pay‑as‑you‑go pricing model with a free starter tier of 20,000 credits. The service emphasizes low latency, robust security, and comprehensive documentation for seamless integration into applications and research workflows.
finops:
- has_sources: true
  method: derived
  name: twexapi-io Finops
  primary_unit: ''
  service_category: ''
  slug: twexapi-io-finops
  template: true
image: https://twexapi.io/logo.svg
json_schemas:
- name: ArticleCreateDraftBody
  property_count: 1
  slug: twexapi-io-article-create-draft-body
- name: ArticlePublishAllInOneBody
  property_count: 5
  slug: twexapi-io-article-publish-all-in-one-body
- name: ArticlePublishBody
  property_count: 2
  slug: twexapi-io-article-publish-body
- name: ArticleUpdateContentBody
  property_count: 2
  slug: twexapi-io-article-update-content-body
- name: ArticleUpdateCoverBody
  property_count: 2
  slug: twexapi-io-article-update-cover-body
- name: ArticleUpdateTitleBody
  property_count: 2
  slug: twexapi-io-article-update-title-body
- name: CashtagsQuery
  property_count: 15
  slug: twexapi-io-cashtags-query
- name: CommunityTweetsResponse
  property_count: 3
  slug: twexapi-io-community-tweets-response
- name: CreateListQuery
  property_count: 4
  slug: twexapi-io-create-list-query
- name: CreateThreadQuery
  property_count: 3
  slug: twexapi-io-create-thread-query
- name: DelegateAcceptBody
  property_count: 4
  slug: twexapi-io-delegate-accept-body
- name: DelegateAcceptResponse
  property_count: 3
  slug: twexapi-io-delegate-accept-response
- name: DelegateInvitesBody
  property_count: 4
  slug: twexapi-io-delegate-invites-body
- name: DelegateInvitesResponse
  property_count: 3
  slug: twexapi-io-delegate-invites-response
- name: DeleteTweetQuery
  property_count: 3
  slug: twexapi-io-delete-tweet-query
- name: FollowUserQuery
  property_count: 2
  slug: twexapi-io-follow-user-query
- name: FollowersFollowingV3Query
  property_count: 3
  slug: twexapi-io-followers-following-v3-query
- name: GetAllTweetsRepliesCursorQuery
  property_count: 2
  slug: twexapi-io-get-all-tweets-replies-cursor-query
- name: GetAllTweetsRepliesCursorResponse
  property_count: 5
  slug: twexapi-io-get-all-tweets-replies-cursor-response
- name: GetCommunityMembersCursorResponse
  property_count: 5
  slug: twexapi-io-get-community-members-cursor-response
- name: GetCommunityTweetsCursorQuery
  property_count: 3
  slug: twexapi-io-get-community-tweets-cursor-query
- name: GetCommunityTweetsCursorResponse
  property_count: 5
  slug: twexapi-io-get-community-tweets-cursor-response
- name: GetConversationsV3Query
  property_count: 4
  slug: twexapi-io-get-conversations-v3-query
- name: GetConversationsV3Response
  property_count: 3
  slug: twexapi-io-get-conversations-v3-response
- name: GetDmHistoryV3Query
  property_count: 7
  slug: twexapi-io-get-dm-history-v3-query
- name: GetDmMediaV3Query
  property_count: 8
  slug: twexapi-io-get-dm-media-v3-query
- name: GetFollowersCursorResponse
  property_count: 5
  slug: twexapi-io-get-followers-cursor-response
- name: GetFollowersResponse
  property_count: 3
  slug: twexapi-io-get-followers-response
- name: GetFollowingCursorResponse
  property_count: 5
  slug: twexapi-io-get-following-cursor-response
- name: GetFollowingResponse
  property_count: 3
  slug: twexapi-io-get-following-response
- name: GetListMembersCursorResponse
  property_count: 5
  slug: twexapi-io-get-list-members-cursor-response
- name: GetListTweetsCursorResponse
  property_count: 5
  slug: twexapi-io-get-list-tweets-cursor-response
- name: GetQuotesCursorResponse
  property_count: 5
  slug: twexapi-io-get-quotes-cursor-response
- name: GetRepliesPageResponse
  property_count: 6
  slug: twexapi-io-get-replies-page-response
- name: GetRetweetersCursorResponse
  property_count: 5
  slug: twexapi-io-get-retweeters-cursor-response
- name: GetTweetsByIdResponse
  property_count: 3
  slug: twexapi-io-get-tweets-by-id-response
- name: GrokAskQuery
  property_count: 5
  slug: twexapi-io-grok-ask-query
- name: GrokAskResponse
  property_count: 3
  slug: twexapi-io-grok-ask-response
- name: GrokConversationQuery
  property_count: 3
  slug: twexapi-io-grok-conversation-query
- name: GrokConversationResponse
  property_count: 3
  slug: twexapi-io-grok-conversation-response
- name: GrokHistoryQuery
  property_count: 3
  slug: twexapi-io-grok-history-query
- name: GrokHistoryResponse
  property_count: 3
  slug: twexapi-io-grok-history-response
- name: HashtagsQuery
  property_count: 15
  slug: twexapi-io-hashtags-query
- name: LatestFollowingsResponse
  property_count: 3
  slug: twexapi-io-latest-followings-response
- name: LikeActionBody
  property_count: 2
  slug: twexapi-io-like-action-body
- name: ListMembersResponse
  property_count: 3
  slug: twexapi-io-list-members-response
- name: ListSubscribersResponse
  property_count: 3
  slug: twexapi-io-list-subscribers-response
- name: ListTweetsResponse
  property_count: 3
  slug: twexapi-io-list-tweets-response
- name: ModifyProfileBioRequest
  property_count: 8
  slug: twexapi-io-modify-profile-bio-request
- name: ModifyProfileBioResponse
  property_count: 3
  slug: twexapi-io-modify-profile-bio-response
- name: PostTweetQuery
  property_count: 9
  slug: twexapi-io-post-tweet-query
- name: QuoteTweetQuery
  property_count: 8
  slug: twexapi-io-quote-tweet-query
- name: RetweetActionBody
  property_count: 2
  slug: twexapi-io-retweet-action-body
- name: SearchCommunityResponse
  property_count: 3
  slug: twexapi-io-search-community-response
- name: SearchCommunityTweetsQuery
  property_count: 3
  slug: twexapi-io-search-community-tweets-query
- name: SearchResponse
  property_count: 3
  slug: twexapi-io-search-response
- name: SendDmResponse
  property_count: 3
  slug: twexapi-io-send-dm-response
- name: SendDmV3Query
  property_count: 7
  slug: twexapi-io-send-dm-v3-query
- name: SentimentAnalysisQuery
  property_count: 1
  slug: twexapi-io-sentiment-analysis-query
- name: SentimentAnalysisResponse
  property_count: 3
  slug: twexapi-io-sentiment-analysis-response
- name: StandardResponse
  property_count: 3
  slug: twexapi-io-standard-response
- name: TweetThreadByIdBody
  property_count: 3
  slug: twexapi-io-tweet-thread-by-id-body
- name: TwitterAccountBasedStandardResponse
  property_count: 3
  slug: twexapi-io-twitter-account-based-standard-response
- name: TwitterUserAboutStandardResponse
  property_count: 3
  slug: twexapi-io-twitter-user-about-standard-response
- name: UserInfoResponse
  property_count: 3
  slug: twexapi-io-user-info-response
- name: UserTimelinePageResponse
  property_count: 8
  slug: twexapi-io-user-timeline-page-response
jsonld:
- class_count: 120
  name: Twexapi Io Context
  property_count: 206
  slug: twexapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.twexapi.io.
  name: twexapi-io MCP Server
  slug: twexapi-io-mcp-yml
modified: '2026-10-31'
name: twexapi-io
nav: Providers
network: true
overview: 'twexapi-io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including All Tweets Replies Endpoints API, Article Endpoints API, Balance Endpoints API, and 20 more. Tagged areas include Social, Data, X, Credit, and Artificial Intelligence.


  The twexapi-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  twexapi-io''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 39 more developer resources.'
plans:
- name: twexapi-io Plans Pricing
  plan_count: 4
  slug: twexapi-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: twexapi-io Rate Limits
  slug: twexapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: twexapi-io API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: twexapi-io-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.15
  coverage:
    artifact_dirs: 44
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 78.4
    discoverability: 85.0
    operational_transparency: 33.3
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twexapi-io/twexapi-io-2026-11-03T145310.png
security:
- kind: authentication
  name: twexapi-io Authentication
  slug: twexapi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: twexapi-io Domain Security
  slug: twexapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: twexapi-io Vulnerability Disclosure
  slug: twexapi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-data
  slug: twexapi-io-get-data
  url: https://artifacts.apis.io/twexapi-io/skills/twexapi-io-get-data.md
- name: get-user-info
  slug: twexapi-io-get-user-info
  url: https://artifacts.apis.io/twexapi-io/skills/twexapi-io-get-user-info.md
slug: twexapi-io
tags:
- Social
- Data
- X
- Credit
- Artificial Intelligence
website: https://twexapi.io/
---
