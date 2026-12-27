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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: First-party remote Model Context Protocol server enumerating 126 tools in its published tool table across six surfaces (Locations, Listings, Reviews, Rankings, Posts & Social, Account & Insights). Ten
  name: Synup MCP Server
  slug: synup-mcp
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Automations API from Synup — 1 operation(s) for automations.
  name: Synup Automations API
  phrasing_intents:
  - id: postApiV4AutomationsTemporaryCloseLocationWithReopeningDate
    intent: Temporarily close a location with a reopening date
    question: Can I close a location temporarily and set a reopening date through the API?
  phrasing_ops: 1
  slug: synup-automations-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Connected Accounts API from Synup — 20 operation(s) for connected accounts.
  name: Synup Connected Accounts API
  phrasing_intents:
  - id: appleConfirmedMatches
    intent: List Apple Business listing matches
    question: Which of my locations have been matched with Apple Business listings?
  - id: bulkConnectLinkForApple
    intent: Generate an Apple bulk connect link
    question: How do I connect many of my locations to Apple Business Connect in one flow?
  - id: postConnectedAccountsConfirmMatches
    intent: Confirm suggested matches
    question: How do I accept the suggested matches between my locations and Google or Facebook listings?
  - id: postConnectedAccountsConnectListing
    intent: Connect a location to a listing
    question: How do I link one of my locations to a Google or Facebook listing?
  - id: connectFacebookAccount
    intent: Start connecting a Facebook Page
    question: How do I connect a new Facebook Page to my account?
  - id: connectGoogleAccount
    intent: Start connecting a Google My Business account
    question: How do I connect a new Google My Business account?
  - id: connectLinkForApple
    intent: Generate an Apple connect link for one location
    question: How do I connect a single location to Apple Business Connect?
  - id: postLocationsCreateGmbListing
    intent: Create a Google listing for a location
    question: How do I create a Google My Business listing for a location?
  phrasing_ops: 20
  slug: synup-connected-accounts-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Grid Rank API from Synup — 3 operation(s) for grid rank.
  name: Synup Grid Rank API
  phrasing_intents:
  - id: createGridReport
    intent: Generate a rank grid report for keywords
    question: How do I see how my business ranks in a grid of locations for specific keywords?
  - id: getAllGridReports
    intent: List a location's rank grid reports
    question: Which rank grid reports have been run for a location?
  - id: getGridReport
    intent: Get one rank grid report
    question: What did a specific rank grid report find?
  phrasing_ops: 3
  slug: synup-grid-rank-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Listings API from Synup — 7 operation(s) for listings.
  name: Synup Listings API
  phrasing_intents:
  - id: getLocationsByLocationIdAiListings
    intent: Get a location's AI listings
    question: What premium listings does Synup have for a location?
  - id: getAccountDuplicateListings
    intent: List duplicate listings across the account
    question: Which duplicate listings has Synup found across my whole account?
  - id: getDuplicateListings
    intent: List duplicate listings for one location
    question: Which listings are duplicates for a single location?
  - id: getPremiumListings
    intent: Get a location's premium listings
    question: What premium listings are synced for a location?
  - id: getVoiceListings
    intent: Get a location's voice assistant listings
    question: Which voice assistants carry a location's listing?
  - id: markAsDuplicate
    intent: Mark listings as duplicates
    question: How do I flag several listings as duplicates?
  - id: markAsNotDuplicate
    intent: Remove the duplicate flag from listings
    question: How do I correct listings that were flagged as duplicates by mistake?
  phrasing_ops: 7
  slug: synup-listings-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  conformant_ops: 10
  description: The Local Post Ideas API from Synup — 41 operation(s) for local post ideas.
  name: Synup Local Post Ideas API
  phrasing_intents:
  - id: analyzeReferenceImage
    intent: Describe a reference image for post ideas
    question: How can I get a textual description of a photo to ground local post ideas?
  - id: archiveLocalIdea
    intent: Archive a post idea
    question: How do I remove a post idea from my active idea list?
  - id: archiveLocalSeries
    intent: Archive a content series
    question: How do I archive a content series so it stops showing in active series?
  - id: branchLocalChatSession
    intent: Start a chat session branched from another
    question: How do I explore a different direction in a local post chat without losing the original?
  - id: closeLocalChatSession
    intent: Close an active local post chat session
    question: How do I close a local post chat session so it stops being the active one?
  - id: generateAllLocalSeriesPosts
    intent: Generate all remaining posts for a series
    question: How do I generate every post left in a content series in one call?
  - id: generateLocalHolidayIdeaVariant
    intent: Generate a post idea for a holiday
    question: How do I generate a post idea for a holiday at my location?
  - id: generateLocalSeriesPost
    intent: Generate one post for a series slot
    question: How do I generate just the next post for a content series?
  phrasing_ops: 41
  slug: synup-local-post-ideas-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Locations API from Synup — 25 operation(s) for locations.
  name: Synup Locations API
  phrasing_intents:
  - id: activateLocations
    intent: Reactivate archived locations
    question: How do I bring back locations I archived so I can edit them again?
  - id: archiveLocations
    intent: Archive locations
    question: How do I archive locations so they stop being updated?
  - id: advancedSearchFilters
    intent: List advanced location filter values
    question: Which countries, states and cities have locations in my account?
  - id: searchFilters
    intent: List standard location filter values
    question: Which tags, folders and categories can I filter locations by?
  - id: cancelLocationsArchive
    intent: Cancel scheduled location archival
    question: How do I stop a location from being archived next billing cycle?
  - id: checkBulkPhotoUploadStatus
    intent: Check a bulk photo upload request
    question: Has my bulk upload of photos to a location finished?
  - id: createLocation
    intent: Create a new business location
    question: How do I add a new store location to my account?
  - id: listLocations
    intent: List all locations
    question: What locations are in my account?
  phrasing_ops: 26
  slug: synup-locations-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Menus API from Synup — 5 operation(s) for menus.
  name: Synup Menus API
  phrasing_intents:
  - id: postMenusByMenuIdItems
    intent: Add an item to a menu section
    question: How do I add a new item to an existing section of a menu?
  - id: postMenusByMenuIdAssignLocation
    intent: Assign a menu to a location
    question: How do I attach a menu to a specific location?
  - id: postMenus
    intent: Create a menu
    question: How do I create a new menu for a location?
  - id: getLocationsByLocationIdMenus
    intent: Get the menus for a location
    question: What menu items does a location have?
  - id: putMenusByMenuIdCurrency
    intent: Change a menu's currency
    question: How do I change the currency a menu is displayed in?
  phrasing_ops: 5
  slug: synup-menus-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Organizing locations API from Synup — 14 operation(s) for organizing locations.
  name: Synup Organizing locations API
  phrasing_intents:
  - id: addLocationToTag
    intent: Add a location to a tag
    question: How do I tag a location so I can group it with others in a custom label?
  - id: postLocationsFolders
    intent: Create a folder and add locations to it
    question: How do I create a folder and put locations into it in one step?
  - id: createFolder
    intent: Create a folder for organizing locations
    question: Can I create a folder to group several locations together?
  - id: defaultFolder
    intent: Get a user's default folder
    question: Which folder is set as the default for a user?
  - id: deleteFolder
    intent: Delete a folder
    question: Can a deleted folder be restored?
  - id: getFolderDetails
    intent: Get a folder's details
    question: What is the parent folder and creation date of a folder?
  - id: listFolders
    intent: List all folders
    question: What folders exist in my account and how many locations are in each?
  - id: getFoldersTree
    intent: Get the folder hierarchy
    question: How are my folders nested under each other?
  phrasing_ops: 14
  slug: synup-organizing-locations-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Posts API from Synup — 6 operation(s) for posts.
  name: Synup Posts API
  phrasing_intents:
  - id: postBulkPosts
    intent: Create a bulk post
    question: How do I post many announcements to a location's social feed at once?
  - id: postPosts
    intent: Create an announcement post
    question: How do I post a single announcement to a location's social feed?
  - id: deletePostsByPostId
    intent: Delete a post
    question: How do I delete a post from a location's social feed?
  - id: getPostsByPostId
    intent: Get a single post
    question: How do I view one post by its ID?
  - id: getBulkPostsByBulkPostId
    intent: Get a bulk post
    question: How do I fetch a bulk post by its ID?
  - id: getLocationsByLocationIdBulkPosts
    intent: List bulk posts for a location
    question: Which bulk posts have been sent to a location?
  - id: getLocationsByLocationIdPosts
    intent: List a location's social posts
    question: What posts has a location published to its social feed?
  phrasing_ops: 7
  slug: synup-posts-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Profile Analytics API from Synup — 3 operation(s) for profile analytics.
  name: Synup Profile Analytics API
  phrasing_intents:
  - id: getLocationsByLocationIdBingAnalytics
    intent: Get Bing profile analytics for a location
    question: How has my business's Bing profile performed over a date range?
  - id: getLocationsByLocationIdFacebookAnalytics
    intent: Get Facebook Page analytics for a location
    question: What are the insights for my Facebook Page for a location?
  - id: getLocationsByLocationIdGoogleAnalytics
    intent: Get Google My Business analytics for a location
    question: How is my Google Business Profile performing?
  phrasing_ops: 3
  slug: synup-profile-analytics-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Rankings API from Synup — 6 operation(s) for rankings.
  name: Synup Rankings API
  phrasing_intents:
  - id: postLocationsKeywords
    intent: Add keywords to track for a location
    question: How do I start tracking new keywords for a location?
  - id: postLocationsKeywordsArchive
    intent: Archive a tracked keyword
    question: How do I stop tracking a keyword for a location?
  - id: getLocationsByLocationIdKeywordsPerformance
    intent: Get a location's keyword ranking performance
    question: How are my tracked keywords ranking for a location?
  - id: postLocationsRankingSitewiseHistogram
    intent: Get weekly keyword ranking distribution
    question: How are my keywords distributed across rank buckets over time?
  - id: postLocationsRankingAnalyticsTimeline
    intent: Get rollup keyword performance for multiple locations
    question: Can I get keyword ranking analytics for several locations in one call?
  - id: listKeywords
    intent: List keywords tracked for a location
    question: Which keywords are currently being tracked for a location?
  phrasing_ops: 6
  slug: synup-rankings-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Review Campaigns API from Synup — 4 operation(s) for review campaigns.
  name: Synup Review Campaigns API
  phrasing_intents:
  - id: addCustomersToReviewCampaign
    intent: Add customers to a review campaign
    question: How do I add new customers to an existing review campaign?
  - id: createReviewCampaign
    intent: Create a review campaign
    question: How do I start a review campaign to ask customers for reviews?
  - id: listReviewCampaignCustomers
    intent: List customers in a review campaign
    question: Which customers have been sent review requests in a campaign?
  - id: listReviewCampaigns
    intent: List review campaigns for a location
    question: What review campaigns exist for a location?
  phrasing_ops: 4
  slug: synup-review-campaigns-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Reviews API from Synup — 9 operation(s) for reviews.
  name: Synup Reviews API
  phrasing_intents:
  - id: postReviewWidgetAdd
    intent: Add a review widget to a location
    question: How do I put a customer review widget on my location's website?
  - id: respondToInteraction
    intent: Archive a review response
    question: Can I delete a review response I already posted?
  - id: postLocationsReviewsRespondEdit
    intent: Edit a review response
    question: Can I change a review response I already posted?
  - id: postReviewWidgetEdit
    intent: Edit a review widget
    question: How do I change the minimum rating a customer must give before their review shows on the widget?
  - id: getLocationsByLocationIdReviews
    intent: List a location's reviews and interactions
    question: What reviews and social interactions has my location received?
  - id: getAnalytics
    intent: Get review analytics for a location
    question: What are my overall review statistics and response rate?
  - id: listInteractionsByIds
    intent: Fetch several interactions by ID
    question: Can I fetch multiple interactions by their IDs in one request?
  - id: postLocationsReviewsRespond
    intent: Respond to a review
    question: How do I reply to a customer review on Google or Facebook?
  phrasing_ops: 9
  slug: synup-reviews-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Reviews/Review Sources API from Synup — 3 operation(s) for reviews/review sources.
  name: Synup Reviews/Review Sources API
  phrasing_intents:
  - id: getLocationsReviewsSettingsEdit
    intent: Add or edit a review interaction source
    question: How do I add a new review site URL for a location?
  - id: getReviewsSiteConfig
    intent: List interaction sources for the account
    question: Which review sites can my account pull reviews from?
  - id: getLocationsByLocationIdReviewsSettings
    intent: List a location's review interaction sources
    question: Which review sites are connected to a location?
  phrasing_ops: 3
  slug: synup-reviews-review-sources-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Social API from Synup — 3 operation(s) for social.
  name: Synup Social API
  phrasing_intents:
  - id: putSocialBrandsByBrandId
    intent: Assign a user to one brand
    question: How do I assign a user to a single brand?
  - id: putApiV4SocialBrandsByBrandId1},{brandId2},{brandId3
    intent: Assign a user to up to three brands
    question: Can I assign a user to three brands at once?
  - id: postSocialBrands
    intent: Create a brand
    question: How do I create a new brand?
  phrasing_ops: 3
  slug: synup-social-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Social Post Ideas API from Synup — 47 operation(s) for social post ideas.
  name: Synup Social Post Ideas API
  phrasing_intents:
  - id: activeChatSession
    intent: Check the active AI post-idea chat session
    question: Is there an active AI chat session for my social profile right now?
  - id: analyzeReferenceImage
    intent: Describe a reference image for post ideas
    question: Can I get a textual description of a photo to use as a post-idea prompt?
  - id: archiveIdea
    intent: Archive a social post idea
    question: How do I remove a social post idea from the active list?
  - id: archiveSeries
    intent: Archive a content series
    question: How do I archive a whole content series so it stops showing?
  - id: branchChatSession
    intent: Branch an existing post-idea chat
    question: Can I explore a new direction from an existing post-idea chat without losing the original?
  - id: brandInfo
    intent: Get a brand's profile for post ideas
    question: What is my brand's name, website and categories for social post ideas?
  - id: calendar
    intent: View the social content calendar
    question: What post ideas are scheduled or suggested for each day?
  - id: chatHistory
    intent: Read the messages of a post-idea chat
    question: What did the AI say in a post-idea chat session?
  phrasing_ops: 47
  slug: synup-social-post-ideas-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The User Management API from Synup — 11 operation(s) for user management.
  name: Synup User Management API
  phrasing_intents:
  - id: postUsersFoldersAdd
    intent: Add folders to a user
    question: How do I give a user access to specific folders?
  - id: addLocationsToUser
    intent: Add locations to a user
    question: How do I give a user access to specific locations?
  - id: postUsersAddUserAndFolder
    intent: Create a user and assign a folder
    question: Can I create a new user and give them a folder in one call?
  - id: createUser
    intent: Create a user with a role
    question: How do I create a new user with a specific role?
  - id: getApiV4UsersByUserIdResources
    intent: List a user's folders and locations
    question: Which folders and locations does a user have access to?
  - id: listUserRoles
    intent: List user roles
    question: What roles and permissions are available?
  - id: listUsers
    intent: List users
    question: Who are all the users in the system?
  - id: listUsersByIds
    intent: Get users by ID
    question: Can I fetch several users by their IDs in one request?
  phrasing_ops: 11
  slug: synup-user-management-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Webhooks API from Synup — 0 operation(s) for webhooks.
  name: Synup Webhooks API
  slug: synup-webhooks-api
- baseURL: https://api.synup.com/api/v4
  baseurl_source: declared
  description: The Webhooks/Webhooks API from Synup — 0 operation(s) for webhooks/webhooks.
  name: Synup Webhooks/Webhooks API
  slug: synup-webhooks-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Synup Webhooks
  slug: synup-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://synup.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://synup.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/synup/capabilities/synup-capability-edges.yml
  title: Synup Business Capability Map
  type: CapabilityMap
  url: capabilities/synup-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.synup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.synup.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.synup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.synup.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.synup.com/synup-local-seo-api-getting-started-doc-824500
- group: docs
  href: https://artifacts.apis.io/synup/openapi/_original/synup-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/synup-api-openapi.yml
- group: design
  href: https://artifacts.apis.io/synup/openapi/_original/synup-webhooks-openapi.yml
  title: ''
  type: Webhooks
  url: openapi/_original/synup-webhooks-openapi.yml
- group: agent
  href: https://artifacts.apis.io/synup/mcp/synup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synup-mcp.yml
- group: build
  href: https://artifacts.apis.io/synup/mcp/synup-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/synup-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/synup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/synup/llms/synup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synup-llms.txt
- group: agent
  href: https://artifacts.apis.io/synup/well-known/synup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synup-well-known.yml
- group: auth
  href: https://artifacts.apis.io/synup/authentication/synup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synup/scopes/synup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/synup-scopes.yml
- group: design
  href: https://artifacts.apis.io/synup/errors/synup-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/synup-error-codes.yml
- group: design
  href: https://artifacts.apis.io/synup/conventions/synup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synup-conventions.yml
- group: design
  href: https://artifacts.apis.io/synup/data-model/synup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synup-data-model.yml
- group: design
  href: https://artifacts.apis.io/synup/conformance/synup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synup-conformance.yml
- group: design
  href: https://artifacts.apis.io/synup/lifecycle/synup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synup-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.synup.com/en/changelog
- group: operate
  href: https://artifacts.apis.io/synup/changelog/synup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/synup-changelog.yml
- group: build
  href: https://artifacts.apis.io/synup/packages/synup-packages.yml
  title: ''
  type: Packages
  url: packages/synup-packages.yml
- group: build
  href: https://artifacts.apis.io/synup/packages/synup-packages.yml
  title: ''
  type: SDKs
  url: packages/synup-packages.yml
- group: design
  href: https://artifacts.apis.io/synup/components/synup-components.yml
  title: ''
  type: Components
  url: components/synup-components.yml
- group: other
  href: https://artifacts.apis.io/synup/overlays/synup-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/synup-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/synup/examples/synup-examples.yml
  title: ''
  type: Examples
  url: examples/synup-examples.yml
- group: docs
  href: https://artifacts.apis.io/synup/json-schema/synup-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/synup-schemas.json
- group: design
  href: https://artifacts.apis.io/synup/vocabulary/synup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synup-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/synup/json-ld/synup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synup-context.jsonld
- group: auth
  href: https://artifacts.apis.io/synup/security/synup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/synup/plans/synup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synup/rate-limits/synup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synup/finops/synup-finops.yml
  title: ''
  type: FinOps
  url: finops/synup-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synup
- group: other
  title: ''
  type: X
  url: https://x.com/synupinc
- group: company
  title: ''
  type: Blog
  url: https://www.synup.com/en/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://www.synup.com/en/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.synup.com/
- group: start
  title: ''
  type: Login
  url: https://local.synup.com/users/find_workspace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synup.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synup.com/en/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.synup.com/en/integrations
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.synup.com/
- group: commercial
  href: https://artifacts.apis.io/synup/terms/synup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synup/privacy/synup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synup-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/synup/data-license/synup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synup-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synup/synup-agent-plugins
created: '2026-06-13'
description: Synup is a local marketing platform for agencies and multi-location brands, providing a REST API (v4) for managing business locations, syndicating listing data to 80+ directories including Google, Apple, Bing and Facebook, aggregating and responding to reviews across every connected platform, running SMS and email review campaigns, tracking local search rankings with grid-rank heatmaps, publishing local and social posts, and pulling unified profile analytics. The platform serves marketing agencies with white-label tooling covering listings sync, reputation management, social media, local SEO and reporting, and ships a first-party remote MCP server so AI agents can drive the same surface as the dashboard.
finops:
- has_sources: true
  method: derived
  name: Synup Finops
  primary_unit: 1 location
  service_category: ''
  slug: synup-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synup.png
json_schemas:
- name: Synup API v4 component schemas
  property_count: 0
  slug: synup-schemas
jsonld:
- class_count: 33
  name: Synup Context
  property_count: 2
  slug: synup-context
layout: provider
mcp_servers:
- description: 'Synup ships a first-party remote MCP server that exposes the same surface area as the Synup dashboard as agent tools: locations, listings, reviews, rankings, local and social posts, flows, account and'
  name: Synup MCP Server
  slug: synup-mcp-server
modified: '2026-10-06'
name: Synup
nav: Providers
network: true
overview: 'Synup publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Automations API, Connected Accounts API, Grid Rank API, and 17 more. Tagged areas include Local Marketing, Listings Management, Reputation Management, Local SEO, and Reviews.


  The Synup catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Synup''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, code examples, and 44 more developer resources.'
plans:
- name: Synup Plans Pricing
  plan_count: 5
  slug: synup-plans-pricing
- name: Synup Price Estimates
  plan_count: 0
  slug: synup-price-estimates
random_paper: 15
rate_limits:
- limit_count: 0
  name: Synup Rate Limits
  slug: synup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Synup API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: synup-rules
scopes:
- name: Synup Scopes
  scope_count: 2
  slug: synup-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.48
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.4
    catalog_earned_first_party: 12.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 70.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 64.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/synup/synup-2026-06-20T194835.png
security:
- kind: authentication
  name: Synup Authentication
  slug: synup-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Synup Domain Security
  slug: synup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: synup-grid-rank-report
  slug: synup-grid-rank-report
  url: https://artifacts.apis.io/synup/skills/synup-grid-rank-report.md
- name: synup-listings-health-audit
  slug: synup-listings-health-audit
  url: https://artifacts.apis.io/synup/skills/synup-listings-health-audit.md
- name: synup-onboard-a-location
  slug: synup-onboard-a-location
  url: https://artifacts.apis.io/synup/skills/synup-onboard-a-location.md
- name: synup-review-campaign
  slug: synup-review-campaign
  url: https://artifacts.apis.io/synup/skills/synup-review-campaign.md
- name: synup-review-response-desk
  slug: synup-review-response-desk
  url: https://artifacts.apis.io/synup/skills/synup-review-response-desk.md
slug: synup
tags:
- Local Marketing
- Listings Management
- Reputation Management
- Local SEO
- Reviews
- Social Media
- Analytics
- Business Listings
- Review Management
- Agency Software
website: https://www.synup.com/
---
