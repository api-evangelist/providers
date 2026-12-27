---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: true
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 97.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 56
  name: Xquik Agentic Access
  operation_count: 127
  slug: xquik-agentic-access
  summary_line: 127 operations · 56 acting · 56 human-in-the-loop
api_count: 2
apis:
- description: Hosted MCP server for the Xquik API with OAuth 2.1 and API-key access.
  name: Xquik API MCP Server
  slug: xquik-api-mcp-server
- description: Read-only hosted MCP server for searching Xquik documentation.
  name: Xquik Docs MCP Server
  slug: xquik-docs-mcp-server
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Account info and settings
  name: Xquik Account API
  phrasing_intents:
  - id: getAccount
    intent: View my account info
    question: Can I pull up my own account info through the API?
  - id: updateAccount
    intent: Change my account locale
    question: Can I change the language locale on my account?
  - id: setXIdentity
    intent: Link an X username to my account
    question: Can I link my X username to my account?
  phrasing_ops: 3
  slug: xquik-api-account-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: API key management (session auth only)
  name: Xquik API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys exist on my account?
  - id: createApiKey
    intent: Create a new API key
    question: How do I generate a new API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: Can I revoke an API key that leaked?
  phrasing_ops: 3
  slug: xquik-api-api-keys-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Long-form X Article extraction
  name: Xquik Articles API
  phrasing_intents:
  - id: getArticle
    intent: Read the full content of an X Article
    question: Can I get the full text of an X Article from its tweet ID?
  phrasing_ops: 1
  slug: xquik-api-articles-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X Community info, members, and tweets
  name: Xquik Communities API
  phrasing_intents:
  - id: getCommunityInfo
    intent: Get an X Community's profile
    question: How many members does an X Community have?
  - id: getCommunityMembers
    intent: List members of an X Community
    question: Who are the members of an X Community?
  - id: getCommunityModerators
    intent: List moderators of an X Community
    question: Who moderates an X Community?
  - id: getCommunityTweets
    intent: Read the tweet feed of an X Community
    question: What has been posted recently in an X Community?
  - id: searchCommunities
    intent: Keyword-search tweets in a community
    question: Can I keyword-search the posts inside one X Community using the community search endpoint?
  - id: getAllCommunityTweets
    intent: Query all community tweets matching a keyword
    question: Can I query every tweet in a community that matches a keyword via the community tweets endpoint?
  phrasing_ops: 6
  slug: xquik-api-communities-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: AI tweet composition, drafts, writing styles, and radar
  name: Xquik Composition API
  phrasing_intents:
  - id: compose
    intent: Build, refine or score a post draft
    question: Can Xquik help me build and refine a tweet draft step by step?
  - id: listDrafts
    intent: List my saved tweet drafts
    question: Where can I see all my saved tweet drafts?
  - id: createDraft
    intent: Save a tweet draft
    question: Can I save a tweet draft to finish later?
  - id: getDraft
    intent: Open a saved draft
    question: Can I open a single saved draft by its ID?
  - id: deleteDraft
    intent: Delete a saved draft
    question: How do I delete a draft I no longer need?
  - id: listStyles
    intent: List my cached style profiles
    question: Which writing style profiles have I already analyzed?
  - id: analyzeStyle
    intent: Analyze an account's writing style
    question: Can I analyze someone's writing style from their recent tweets?
  - id: compareStyles
    intent: Compare two writing style profiles
    question: How does one account's tweeting style differ from another's?
  phrasing_ops: 13
  slug: xquik-api-composition-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Giveaway draws from tweet replies
  name: Xquik Draws API
  phrasing_intents:
  - id: listDraws
    intent: List my giveaway draws
    question: Can I see all the giveaway draws I've run?
  - id: createDraw
    intent: Run a giveaway draw on a tweet
    question: How do I pick random giveaway winners from replies to a tweet?
  - id: getDraw
    intent: Get a giveaway draw's details
    question: Who won a giveaway draw I ran?
  - id: exportDraw
    intent: Export a giveaway draw's data
    question: Can I export a draw's data as a file?
  phrasing_ops: 4
  slug: xquik-api-draws-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Activity events from monitored accounts
  name: Xquik Events API
  phrasing_intents:
  - id: listEvents
    intent: List events captured by my monitors
    question: What events have my monitors picked up lately?
  - id: getEvent
    intent: Get one monitor event
    question: Can I look up one specific monitor event by ID?
  phrasing_ops: 2
  slug: xquik-api-events-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Bulk data extraction (23 tool types)
  name: Xquik Extractions API
  phrasing_intents:
  - id: listExtractions
    intent: List my extraction jobs
    question: Which extraction jobs have I run?
  - id: createExtraction
    intent: Run a bulk data extraction job
    question: Can I run a bulk extraction job on a tweet, user, community or list?
  - id: estimateExtraction
    intent: Estimate an extraction's credit cost
    question: How much will an extraction job cost before I run it?
  - id: getExtraction
    intent: Read an extraction job's results
    question: Can I read the results of a finished extraction?
  - id: exportExtraction
    intent: Export extraction results to a file
    question: Can I export extraction results to a file?
  phrasing_ops: 5
  slug: xquik-api-extractions-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Accountless prepaid access for paid read endpoints
  name: Xquik Guest Wallets API
  phrasing_intents:
  - id: createGuestWallet
    intent: Start a prepaid guest wallet checkout
    question: Can I buy API reads without creating an Xquik account?
  - id: topUpGuestWallet
    intent: Top up an existing guest wallet
    question: How do I add more funds to my existing guest key?
  - id: getGuestWalletStatus
    intent: Check guest wallet payment status
    question: Has my guest wallet payment gone through yet?
  phrasing_ops: 3
  slug: xquik-api-guest-wallets-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X List followers, members, and tweets
  name: Xquik Lists API
  phrasing_intents:
  - id: getListFollowers
    intent: List followers of an X List
    question: Who follows a particular X List?
  - id: getListMembers
    intent: List members of an X List
    question: Which accounts are members of an X List?
  - id: getListTweets
    intent: Read tweets from an X List
    question: What are the latest tweets from accounts on an X List?
  phrasing_ops: 3
  slug: xquik-api-lists-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Media upload and download
  name: Xquik Media API
  phrasing_intents:
  - id: downloadMedia
    intent: Download images and videos from tweets
    question: Can I download the images and videos from a tweet?
  phrasing_ops: 1
  slug: xquik-api-media-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X account monitoring with 1-second checks
  name: Xquik Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List my account monitors
    question: Which X accounts am I currently monitoring?
  - id: createMonitor
    intent: Monitor an X account for activity
    question: How do I get alerted when a specific X account posts?
  - id: listKeywordMonitors
    intent: List my keyword monitors
    question: Which keyword monitors do I have running?
  - id: createKeywordMonitor
    intent: Monitor X for a keyword
    question: Can I get notified whenever a keyword is tweeted?
  - id: getKeywordMonitor
    intent: Get a keyword monitor
    question: Can I look up the settings of one keyword monitor?
  - id: updateKeywordMonitor
    intent: Pause or change a keyword monitor
    question: Can I pause a keyword monitor without deleting it?
  - id: deleteKeywordMonitor
    intent: Delete a keyword monitor
    question: What's the way to delete a keyword monitor I no longer need?
  - id: getMonitor
    intent: Get an account monitor
    question: Can I check the settings of one account monitor?
  phrasing_ops: 10
  slug: xquik-api-monitors-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Subscription, billing, and credits
  name: Xquik Subscribe API
  phrasing_intents:
  - id: subscribe
    intent: Start a subscription checkout
    question: How do I start a paid subscription?
  - id: getCredits
    intent: Check my credit balance
    question: How many credits do I have left?
  - id: topUpCredits
    intent: Buy credits through a hosted checkout
    question: Can I buy more credits through a hosted checkout?
  - id: getCreditTopupStatus
    intent: Check a credit top-up's billing status
    question: Did my credit top-up payment succeed?
  - id: quickTopUpCredits
    intent: Charge my saved card for credits
    question: Can I buy credits instantly with my saved card?
  phrasing_ops: 5
  slug: xquik-api-subscribe-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Support ticket management
  name: Xquik Support API
  phrasing_intents:
  - id: downloadSupportAttachment
    intent: Download a support ticket attachment
    question: Can I download an image or video attached to my support ticket?
  - id: createTicket
    intent: Open a support ticket
    question: How do I contact support about a problem?
  - id: listTickets
    intent: List my support tickets
    question: What support tickets have I opened?
  - id: getTicket
    intent: Read a support ticket and its messages
    question: Can I read the full conversation on a support ticket?
  - id: updateTicketStatus
    intent: Change a support ticket's status
    question: Can I close a support ticket once my issue is fixed?
  - id: addTicketMessage
    intent: Reply to a support ticket
    question: How do I reply to support on an existing ticket?
  phrasing_ops: 6
  slug: xquik-api-support-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Public agent discovery, OAuth sign-in and documentation search. Agents can find Xquik on their own through llms.txt & an agent card.
  name: Xquik Agent Discovery API
  slug: xquik-api-agent-discovery-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Every activity keeps a full record you can fetch & export.
  name: Xquik Activity API
  slug: xquik-api-activity-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Public X job listings, search and details
  name: Xquik Jobs API
  slug: xquik-api-jobs-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X live video details, watch counts, and broadcaster
  name: Xquik Broadcasts API
  slug: xquik-api-broadcasts-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Community Notes contributors, their notes, ratings & deleted notes
  name: Xquik Community Notes API
  slug: xquik-api-community-notes-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X Space details, host, and speakers
  name: Xquik Spaces API
  slug: xquik-api-spaces-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: NFL & college football games, scoreboards, plays & box scores. Football games, plays, box scores, rosters, player props & game posts.
  name: Xquik Sports API
  slug: xquik-api-sports-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: AI analysis of posts, at 2 credits per analyzed post. AI analysis bills only the posts it analyzed. AI answers carry probabilities, confidence & a question version. AI analysis reads each post's image
  name: Xquik Analysis API
  slug: xquik-api-analysis-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Trending topics and hashtags by region
  name: Xquik Trends API
  phrasing_intents:
  - id: getXTrends
    intent: Get trending X topics by region
    question: What is trending on X right now in a given region?
  - id: getTrends
    intent: Get regional trends via the alias endpoint
    question: Is there a shorter alias endpoint for regional trending topics?
  phrasing_ops: 2
  slug: xquik-api-trends-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Look up, search, and analyze individual tweets
  name: Xquik Tweets API
  phrasing_intents:
  - id: getBatchTweets
    intent: Look up several tweets by ID
    question: Can I fetch several tweets at once by their IDs?
  - id: searchTweets
    intent: Search tweets
    question: How do I search tweets for a keyword?
  - id: lookupTweet
    intent: Get a single tweet
    question: Can I get a single tweet's full text, author and metrics?
  - id: getTweetFavoriters
    intent: List users who liked a tweet
    question: Who liked a specific tweet?
  - id: getBookmarks
    intent: Read my bookmarked tweets
    question: Can I read my bookmarked tweets?
  - id: getBookmarkFolders
    intent: List my bookmark folders
    question: What bookmark folders do I have?
  - id: getTimeline
    intent: Read my home timeline
    question: Can I read my home timeline through the API?
  - id: getTweetQuotes
    intent: List quote tweets of a post
    question: Who has quote-tweeted a post?
  phrasing_ops: 11
  slug: xquik-api-tweets-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Look up, search, and explore user profiles and relationships
  name: Xquik Users API
  phrasing_intents:
  - id: getBatchUsers
    intent: Look up several users by ID
    question: Can I look up several X users by ID in one call?
  - id: searchUsers
    intent: Search users by name or handle
    question: Can I find X accounts by name or handle?
  - id: getUser
    intent: Get a user's profile
    question: How many followers does a given X user have?
  - id: checkFollow
    intent: Check whether one user follows another
    question: Does one X account follow another?
  - id: getUserTweets
    intent: List a user's recent tweets
    question: What has an account tweeted recently?
  - id: getUserReplies
    intent: Read a user's With Replies timeline
    question: Can I see a user's With Replies timeline?
  - id: getUserLikes
    intent: List tweets a user liked
    question: Which tweets has a user liked?
  - id: getUserMedia
    intent: List a user's media tweets
    question: Can I list only the photo and video tweets from an account?
  phrasing_ops: 15
  slug: xquik-api-users-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Webhook endpoint management and delivery
  name: Xquik Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhooks
    question: Which webhook endpoints have I registered?
  - id: createWebhook
    intent: Register a webhook for monitor events
    question: How do I receive monitor events at my own URL?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Deactivate a webhook
    question: What's the way to deactivate a webhook?
  - id: listWebhookDeliveries
    intent: List a webhook's deliveries
    question: Did my webhook deliveries succeed?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to my webhook endpoint?
  - id: resumeWebhook
    intent: Test and resume a webhook
    question: Can I test and reactivate a webhook in one step?
  phrasing_ops: 7
  slug: xquik-api-webhooks-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: Connected X account management
  name: Xquik X Accounts API
  phrasing_intents:
  - id: listXAccounts
    intent: List my connected X accounts
    question: Which X accounts have I connected?
  - id: connectXAccount
    intent: Connect an X account
    question: How do I connect my X account so the API can post for me?
  - id: getXAccountConnectionAttempt
    intent: Check an X account connection attempt
    question: Did my X account connection attempt succeed?
  - id: submitXAccountConnectionChallenge
    intent: Submit an X email verification code
    question: X asked for an email verification code while connecting; how do I submit it?
  - id: getXAccount
    intent: Get a connected X account
    question: Can I see the details of one connected X account?
  - id: disconnectXAccount
    intent: Disconnect an X account
    question: What's the way to disconnect an X account?
  - id: reauthXAccount
    intent: Re-authenticate a connected X account
    question: What do I do when a connected X account needs to log in again?
  - id: bulkRetryXAccounts
    intent: Retry all temporarily failed X accounts
    question: Can I retry all X accounts that failed to log in temporarily?
  phrasing_ops: 8
  slug: xquik-api-x-accounts-api
- baseURL: https://xquik.com/api/v1
  baseurl_source: declared
  description: X write actions (tweets, likes, follows, DMs)
  name: Xquik X Write API
  phrasing_intents:
  - id: createTweet
    intent: Post a tweet
    question: How do I post a tweet through the API?
  - id: getWriteActionStatus
    intent: Check a write action's status
    question: Did my queued tweet or like actually go through?
  - id: deleteTweet
    intent: Delete a tweet
    question: Can I delete a tweet I posted?
  - id: likeTweet
    intent: Like a tweet
    question: Can I like a tweet from a connected account?
  - id: unlikeTweet
    intent: Remove a like from a tweet
    question: How do I remove a like from a tweet?
  - id: retweet
    intent: Retweet a post
    question: Can I retweet a post from my connected account?
  - id: unretweet
    intent: Undo a retweet
    question: How do I undo a retweet?
  - id: followUser
    intent: Follow a user
    question: Can I follow an X user from a connected account?
  phrasing_ops: 19
  slug: xquik-api-x-write-api
artifact_total: 143
asyncapis:
- description: ''
  name: Xquik Asyncapi Provenance
  slug: xquik-asyncapi-provenance
- description: Xquik sends signed monitor events to customer-managed HTTPS webhook endpoints. Xquik is not affiliated with or endorsed by X Corp.
  name: Xquik Monitor Webhooks
  slug: xquik-asyncapi
collections:
- collection_type: open
  name: Xquik API
  slug: open-xquik-rest-api
common:
- group: design
  href: https://artifacts.apis.io/xquik-api/rules/xquik-rules.yml
  title: ''
  type: Spectral
  url: rules/xquik-rules.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/rules/xquik-api-rules.yml
  title: ''
  type: Spectral
  url: rules/xquik-api-rules.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/json-ld/xquik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xquik-context.jsonld
- group: design
  href: https://artifacts.apis.io/xquik-api/json-ld/xquik-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xquik-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/xquik-api/vocabulary/xquik-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xquik-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/data-model/xquik-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xquik-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/conventions/xquik-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xquik-api-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://xquik.com/status.json
- group: design
  href: https://artifacts.apis.io/xquik-api/errors/xquik-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xquik-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/conformance/xquik-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xquik-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xquik-api/llms/xquik-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xquik-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/xquik-api/well-known/xquik-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xquik-api-security.txt
- group: auth
  href: https://artifacts.apis.io/xquik-api/well-known/xquik-api-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xquik-api-dashboard-security.txt
- group: other
  href: https://artifacts.apis.io/xquik-api/hosts/xquik-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xquik-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/xquik-api/integrations/xquik-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/xquik-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xquik-api/vendors/xquik-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xquik-api-vendors.yml
- group: other
  href: https://artifacts.apis.io/xquik-api/capabilities/xquik-api-capability-edges.yml
  title: Xquik Business Capability Map
  type: CapabilityMap
  url: capabilities/xquik-api-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/security/xquik-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xquik-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/security/xquik-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xquik-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/authentication/xquik-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xquik-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://xquik.com/en
- group: other
  title: ''
  type: APIsJSON
  url: https://xquik.com/apis.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.xquik.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xquik.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xquik.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xquik.com/x-api-quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.xquik.com/api-reference/authentication
- group: design
  title: ''
  type: Idempotency
  url: https://docs.xquik.com/api-reference/x-write/create-tweet
- group: build
  title: TypeScript SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-typescript
- group: build
  title: Python SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-python
- group: build
  title: Go SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-go
- group: build
  title: Ruby SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-ruby
- group: build
  title: Java SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-java
- group: build
  title: Kotlin SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-kotlin
- group: build
  title: C# SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-csharp
- group: build
  title: PHP SDK
  type: SDK
  url: https://github.com/Xquik-dev/x-twitter-scraper-php
- group: build
  title: ''
  type: CLI
  url: https://github.com/Xquik-dev/x-twitter-scraper-cli
- group: start
  title: ''
  type: Sandbox
  url: https://docs.xquik.com/mcp/tools
- group: build
  href: https://artifacts.apis.io/xquik-api/collections/xquik.postman_collection.json
  title: ''
  type: Postman
  url: collections/xquik.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/xquik-api/mcp/xquik-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xquik-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xquik-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@xquik.com
- group: commercial
  href: https://artifacts.apis.io/xquik-api/plans/xquik-plans.yml
  title: ''
  type: Plans
  url: plans/xquik-plans.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://xquik.com/en#pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.xquik.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.xquik.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xquik.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xquik.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/xquik-api/finops/xquik-finops.yml
  title: ''
  type: FinOps
  url: finops/xquik-finops.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/security/xquik-compliance.md
  title: ''
  type: Compliance
  url: security/xquik-compliance.md
- group: auth
  href: https://artifacts.apis.io/xquik-api/security/xquik-trust-center.md
  title: ''
  type: TrustCenter
  url: security/xquik-trust-center.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.xquik.com/changelog
- group: operate
  href: https://artifacts.apis.io/xquik-api/rate-limits/xquik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xquik-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/xquik-api/lifecycle/xquik-deprecation-policy.md
  title: ''
  type: Deprecation
  url: lifecycle/xquik-deprecation-policy.md
- group: auth
  title: ''
  type: Security
  url: https://docs.xquik.com/security
- group: design
  title: ''
  type: Webhooks
  url: https://docs.xquik.com/webhooks/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xquik-dev
- group: build
  title: ''
  type: Examples
  url: https://docs.xquik.com/guides/workflows
- group: other
  title: ''
  type: TerraformProvider
  url: https://github.com/Xquik-dev/terraform-provider-x-twitter-scraper
- group: build
  title: ''
  type: Postman
  url: https://xquik.com/xquik.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://xquik.com/en/privacy#yourRights
- group: operate
  href: https://artifacts.apis.io/xquik-api/roadmap/xquik-roadmap.md
  title: ''
  type: RoadMap
  url: roadmap/xquik-roadmap.md
- group: design
  title: ''
  type: ErrorCatalog
  url: https://docs.xquik.com/guides/error-handling
- group: agent
  href: https://artifacts.apis.io/xquik-api/well-known/xquik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xquik-well-known.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://xquik.com/.well-known/security.txt
- group: other
  title: ''
  type: HTTPMessageSignatures
  url: https://xquik.com/.well-known/http-message-signatures-directory
- group: agent
  href: https://artifacts.apis.io/xquik-api/llms/xquik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xquik-llms.txt
- group: other
  href: https://artifacts.apis.io/xquik-api/a2a/xquik-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xquik-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xquik-api/agentic-access/xquik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xquik-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/rules/xquik-rules.yml
  title: ''
  type: SpectralRules
  url: rules/xquik-rules.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/vocabulary/xquik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xquik-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/xquik-api/overlays/xquik-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xquik-overlay.yaml
- group: design
  href: https://artifacts.apis.io/xquik-api/conformance/xquik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xquik-conformance.yml
- group: docs
  href: https://artifacts.apis.io/xquik-api/asyncapi/xquik-asyncapi.yaml
  title: ''
  type: AsyncAPI
  url: asyncapi/xquik-asyncapi.yaml
- group: design
  href: https://artifacts.apis.io/xquik-api/json-ld/xquik-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/xquik-context.jsonld
- group: docs
  href: https://artifacts.apis.io/xquik-api/json-schema/xquik-webhook-event.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/xquik-webhook-event.schema.json
- group: docs
  href: https://artifacts.apis.io/xquik-api/json-schema/xquik-webhook-endpoint.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/xquik-webhook-endpoint.schema.json
- group: build
  href: https://artifacts.apis.io/xquik-api/packages/xquik-packages.yml
  title: ''
  type: Packages
  url: packages/xquik-packages.yml
- group: build
  href: https://artifacts.apis.io/xquik-api/packages/xquik-packages.yml
  title: ''
  type: SDKs
  url: packages/xquik-packages.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/conventions/xquik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xquik-conventions.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/conventions/xquik-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xquik-conventions.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/errors/xquik-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/xquik-error-codes.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/data-model/xquik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xquik-data-model.yml
- group: operate
  href: https://artifacts.apis.io/xquik-api/changelog/xquik-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xquik-changelog.yml
- group: build
  href: https://artifacts.apis.io/xquik-api/cli/xquik-cli.yml
  title: ''
  type: CLI
  url: cli/xquik-cli.yml
- group: start
  href: https://artifacts.apis.io/xquik-api/sandbox/xquik-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xquik-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/scopes/xquik-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xquik-scopes.yml
- group: design
  href: https://artifacts.apis.io/xquik-api/lifecycle/xquik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xquik-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/xquik-api/well-known/xquik-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xquik-security.txt
- group: commercial
  href: https://artifacts.apis.io/xquik-api/terms/xquik-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xquik-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xquik-api/privacy/xquik-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xquik-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xquik-api/eligibility/xquik-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xquik-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xquik-api/ai-preferences/xquik-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xquik-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xquik-api/data-license/xquik-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xquik-api-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xquik-dev/x-twitter-scraper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xquik-dev/tweetclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xquik-dev/hermes-tweet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xquik-dev/x-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xquik-dev/xquik-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://xquik.com/.well-known/agent-skills/index.json
created: '2026-04-14'
description: Xquik is an independent third-party X data and automation platform. It provides public data reads, connected-account write actions, monitoring, signed webhooks, exports, hosted MCP servers, OAuth 2.1, API keys, SDKs in eight languages, a CLI, Agent Skills, and an OpenAPI 3.1 contract. Not affiliated with X Corp.
finops:
- has_sources: true
  method: derived
  name: Xquik Finops
  primary_unit: credits
  service_category: ''
  slug: xquik-finops
  template: false
image: https://xquik.com/logo-square.png
json_schemas:
- name: ActivityLogRow
  property_count: 12
  slug: xquik-api-activity-log-row
- name: ActivityRecord
  property_count: 13
  slug: xquik-api-activity-record
- name: AgentIdentityRegistration
  property_count: 7
  slug: xquik-api-agent-identity-registration
- name: ApiKey
  property_count: 14
  slug: xquik-api-api-key
- name: ArticleAuthor
  property_count: 19
  slug: xquik-api-article-author
- name: BatchUsers
  property_count: 12
  slug: xquik-api-batch-users
- name: Broadcast
  property_count: 25
  slug: xquik-api-broadcast
- name: CommunityAnalytics
  property_count: 3
  slug: xquik-api-community-analytics
- name: CommunityNotesContributor
  property_count: 6
  slug: xquik-api-community-notes-contributor
- name: CommunityPage
  property_count: 4
  slug: xquik-api-community-page
- name: Community
  property_count: 18
  slug: xquik-api-community
- name: CommunityTopic
  property_count: 3
  slug: xquik-api-community-topic
- name: ComposePrepareRequest
  property_count: 4
  slug: xquik-api-compose-prepare-request
- name: ComposePrepareResult
  property_count: 13
  slug: xquik-api-compose-prepare-result
- name: ComposeRefineRequest
  property_count: 7
  slug: xquik-api-compose-refine-request
- name: ComposeScoreResult
  property_count: 7
  slug: xquik-api-compose-score-result
- name: Currency
  property_count: 0
  slug: xquik-api-currency
- name: Delivery
  property_count: 8
  slug: xquik-api-delivery
- name: DrawDetail
  property_count: 14
  slug: xquik-api-draw-detail
- name: DrawListItem
  property_count: 7
  slug: xquik-api-draw-list-item
- name: EventDetail
  property_count: 12
  slug: xquik-api-event-detail
- name: Event
  property_count: 15
  slug: xquik-api-event
- name: EventTypeArray
  property_count: 0
  slug: xquik-api-event-type-array
- name: ExtractionEstimate
  property_count: 6
  slug: xquik-api-extraction-estimate
- name: ExtractionJob
  property_count: 13
  slug: xquik-api-extraction-job
- name: ExtractionRequest
  property_count: 103
  slug: xquik-api-extraction-request
- name: ExtractionResult
  property_count: 27
  slug: xquik-api-extraction-result
- name: ExtractionToolType
  property_count: 0
  slug: xquik-api-extraction-tool-type
- name: FootballBoxScore
  property_count: 6
  slug: xquik-api-football-box-score
- name: FootballPlays
  property_count: 7
  slug: xquik-api-football-plays
- name: FootballRoster
  property_count: 5
  slug: xquik-api-football-roster
- name: FootballScoreboard
  property_count: 17
  slug: xquik-api-football-scoreboard
- name: GuestWalletCreateResponse
  property_count: 15
  slug: xquik-api-guest-wallet-create-response
- name: GuestWalletPurchaseRequest
  property_count: 2
  slug: xquik-api-guest-wallet-purchase-request
- name: GuestWalletStatusResponse
  property_count: 8
  slug: xquik-api-guest-wallet-status-response
- name: GuestWalletTopupResponse
  property_count: 15
  slug: xquik-api-guest-wallet-topup-response
- name: Hashflag
  property_count: 6
  slug: xquik-api-hashflag
- name: IgnoredFieldsNotice
  property_count: 1
  slug: xquik-api-ignored-fields-notice
- name: ImageFilterSummary
  property_count: 6
  slug: xquik-api-image-filter-summary
- name: JobLocations
  property_count: 2
  slug: xquik-api-job-locations
- name: Job
  property_count: 22
  slug: xquik-api-job
- name: KeywordMonitor
  property_count: 9
  slug: xquik-api-keyword-monitor
- name: Monitor
  property_count: 10
  slug: xquik-api-monitor
- name: NewsVersion
  property_count: 4
  slug: xquik-api-news-version
- name: NextCursor
  property_count: 0
  slug: xquik-api-next-cursor
- name: NlwebAnswer
  property_count: 6
  slug: xquik-api-nlweb-answer
- name: NlwebAskRequest
  property_count: 8
  slug: xquik-api-nlweb-ask-request
- name: OAuthClientRegistrationRequest
  property_count: 5
  slug: xquik-api-oauth-client-registration-request
- name: OAuthClientRegistration
  property_count: 9
  slug: xquik-api-oauth-client-registration
- name: OAuthToken
  property_count: 7
  slug: xquik-api-oauth-token
- name: PageNextStep
  property_count: 0
  slug: xquik-api-page-next-step
- name: PaginatedJobs
  property_count: 4
  slug: xquik-api-paginated-jobs
- name: PaginatedLists
  property_count: 4
  slug: xquik-api-paginated-lists
- name: PaginatedTweets
  property_count: 11
  slug: xquik-api-paginated-tweets
- name: PaginatedUsers
  property_count: 6
  slug: xquik-api-paginated-users
- name: PostEventTypeArray
  property_count: 0
  slug: xquik-api-post-event-type-array
- name: PostMonitorMetrics
  property_count: 2
  slug: xquik-api-post-monitor-metrics
- name: PostMonitor
  property_count: 21
  slug: xquik-api-post-monitor
- name: PublicMetadata
  property_count: 0
  slug: xquik-api-public-metadata
- name: RadarItem
  property_count: 14
  slug: xquik-api-radar-item
- name: SanitizedXAccount
  property_count: 6
  slug: xquik-api-sanitized-xaccount
- name: ShadowbanReport
  property_count: 6
  slug: xquik-api-shadowban-report
- name: Space
  property_count: 29
  slug: xquik-api-space
- name: SportsGameAudience
  property_count: 6
  slug: xquik-api-sports-game-audience
- name: SportsGamePosts
  property_count: 12
  slug: xquik-api-sports-game-posts
- name: StyleProfile
  property_count: 5
  slug: xquik-api-style-profile
- name: SupportAttachment
  property_count: 7
  slug: xquik-api-support-attachment
- name: SupportMessageSubmission
  property_count: 1
  slug: xquik-api-support-message-submission
- name: SupportMultipartSubmission
  property_count: 0
  slug: xquik-api-support-multipart-submission
- name: SupportReceipt
  property_count: 2
  slug: xquik-api-support-receipt
- name: SupportTicketSubjectSubmission
  property_count: 1
  slug: xquik-api-support-ticket-subject-submission
- name: TrendLocation
  property_count: 8
  slug: xquik-api-trend-location
- name: TweetAnalysisRequest
  property_count: 23
  slug: xquik-api-tweet-analysis-request
- name: TweetAuthor
  property_count: 78
  slug: xquik-api-tweet-author
- name: TweetDetail
  property_count: 73
  slug: xquik-api-tweet-detail
- name: TweetInsights
  property_count: 12
  slug: xquik-api-tweet-insights
- name: TweetReplies
  property_count: 19
  slug: xquik-api-tweet-replies
- name: UserInsights
  property_count: 14
  slug: xquik-api-user-insights
- name: UserListResult
  property_count: 0
  slug: xquik-api-user-list-result
- name: UserProfile
  property_count: 78
  slug: xquik-api-user-profile
- name: WebhookEventTypeArray
  property_count: 0
  slug: xquik-api-webhook-event-type-array
- name: Webhook
  property_count: 8
  slug: xquik-api-webhook
- name: WholeNumber
  property_count: 0
  slug: xquik-api-whole-number
- name: Winner
  property_count: 4
  slug: xquik-api-winner
- name: XAccountBody
  property_count: 1
  slug: xquik-api-xaccount-body
- name: XAccountConnectionAttemptFailed
  property_count: 6
  slug: xquik-api-xaccount-connection-attempt-failed
- name: XAccountConnectionChallenge
  property_count: 6
  slug: xquik-api-xaccount-connection-challenge
- name: XAccountConnectionLink
  property_count: 16
  slug: xquik-api-xaccount-connection-link
- name: XAccountDetail
  property_count: 8
  slug: xquik-api-xaccount-detail
- name: XAccount
  property_count: 8
  slug: xquik-api-xaccount
- name: XList
  property_count: 13
  slug: xquik-api-xlist
- name: Xquik Webhook Endpoint
  property_count: 8
  slug: xquik-webhook-endpoint.schema
- name: Xquik Webhook Event
  property_count: 8
  slug: xquik-webhook-event.schema
jsonld:
- class_count: 120
  name: Xquik Api Context
  property_count: 606
  slug: xquik-api-context
- class_count: 18
  name: Xquik Context
  property_count: 4
  slug: xquik-context
layout: provider
mcp_servers:
- description: Xquik operates an official remote MCP server for its REST API. The manifest, the OAuth protected-resource metadata and the endpoint itself were all probed live on 2026-08-13. The endpoint answers, and
  name: Xquik MCP Server
  slug: com-xquik-mcp
- description: ''
  name: Xquik MCP Server
  slug: mcp
modified: '2026-12-03'
name: Xquik
nav: Providers
network: true
overview: 'Xquik publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Account API, API Keys API, Articles API, and 27 more. Tagged areas include Social Media Data, X / Twitter, Social Listening, Data Extraction, and Automation.


  The Xquik catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Xquik''s developer surface includes authentication, documentation, API reference, getting-started guide, SDKs, CLI, sandbox, and 93 more developer resources.'
plans:
- name: Xquik Price Estimates
  plan_count: 0
  slug: xquik-api-price-estimates
- name: Xquik Plans
  plan_count: 7
  slug: xquik-plans
random_paper: 1
rate_limits:
- limit_count: 6
  name: Xquik Rate Limits
  slug: xquik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Xquik API Rules
  rule_count: 78
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 16
  slug: xquik-api-rules
- authorship: unmarked
  effective_rule_count: 20
  extends: []
  name: Xquik — xquik rules
  rule_count: 20
  severity_counts:
    error: 15
    hint: 0
    info: 2
    warn: 3
  slug: xquik-rules
scopes:
- name: Xquik Scopes
  scope_count: 1
  slug: xquik-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 94.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.52
      facet: regulatory
      mean: 15.1
      score: 51.9
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 82.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 94.33
  coverage:
    artifact_dirs: 50
    catalog_earned: 88.6
    catalog_earned_first_party: 12.0
    catalog_gap: 26.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.2
    contract_governance: 22.0
    contract_quality: 88.6
    developer_ergonomics: 97.7
    discoverability: 85.0
    operational_transparency: 83.3
  previous_composite: 94.3
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/xquik-api/xquik-api-2026-08-17T075407.png
security:
- kind: authentication
  name: Xquik Authentication
  slug: xquik-api-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Xquik Domain Security
  slug: xquik-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Xquik Vulnerability Disclosure
  slug: xquik-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Use Xquik
  slug: xquik-api
  url: https://artifacts.apis.io/xquik-api/skills/xquik-api.md
- name: xquik
  slug: xquik-skill
  url: https://artifacts.apis.io/xquik-api/skills/xquik-skill.md
slug: xquik-api
tags:
- Social Media Data
- X / Twitter
- Social Listening
- Data Extraction
- Automation
- Webhook
- MCP
- Developer API
- A2A
website: https://xquik.com/en
---
