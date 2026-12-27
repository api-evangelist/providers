---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 2
  name: TikTok Marketing API Agentic Access
  operation_count: 202
  slug: tiktok-ads-agentic-access
  summary_line: 202 operations · 100 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Account Management API from TikTok Marketing API — 8 operation(s) for account management.
  name: TikTok Marketing API Account Management API
  phrasing_intents:
  - id: AdvertiserInfo
    intent: Get ad account details
    question: What are the details of my ad account?
  - id: AdvertiserUpdate
    intent: Update an ad account
    question: How do I change the name or contact details of an ad account?
  - id: Pangle_audience_packageGet
    intent: Get Pangle audience packages
    question: Which Pangle audience packages are available to my ad account?
  - id: Pangle_block_listGet
    intent: Get the Pangle block list
    question: What apps are currently on the Pangle block list for my ad account?
  - id: Pangle_block_listUpdate
    intent: Update the Pangle block list
    question: How do I block an app on Pangle for my ad account?
  - id: TermCheck
    intent: Check whether an ad account has accepted terms
    question: Has my ad account accepted the terms of service?
  - id: TermConfirm
    intent: Confirm an ad account has accepted terms
    question: How do I confirm that an ad account has accepted the terms?
  - id: TermGet
    intent: Get the terms of service text
    question: What does the terms of service text say for my ad account?
  phrasing_ops: 8
  slug: tiktok-ads-account-management-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Ad API from TikTok Marketing API — 8 operation(s) for ad.
  name: TikTok Marketing API Ad API
  phrasing_intents:
  - id: Smart_plusAdAppeal
    intent: Appeal a Smart Plus ad
    question: How do I appeal an ad that was rejected by Smart Plus?
  - id: Smart_plusAdCreate
    intent: Create a Smart Plus ad
    question: How do I create a new Smart Plus ad?
  - id: Smart_plusAdGet
    intent: Get a Smart Plus ad
    question: What are the details of one Smart Plus ad?
  - id: Smart_plusAdMaterial_statusUpdate
    intent: Approve or reject a Smart Plus ad's materials
    question: How do I approve the materials of a Smart Plus ad?
  - id: Smart_plusAdReview_info
    intent: Check review status of Smart Plus ads
    question: Has my Smart Plus ad been reviewed yet?
  - id: Smart_plusAdStatusUpdate
    intent: Pause or resume a Smart Plus ad
    question: How do I pause a Smart Plus ad?
  - id: Smart_plusAdUpdate
    intent: Update a Smart Plus ad
    question: How do I change the text of an existing Smart Plus ad?
  - id: Smart_plusMaterialReview_info
    intent: Check review status of Smart Plus materials
    question: Has the creative material of my Smart Plus ad been reviewed?
  phrasing_ops: 8
  slug: tiktok-ads-ad-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Ads Management API from TikTok Marketing API — 1 operation(s) for ads management.
  name: TikTok Marketing API Ads Management API
  phrasing_intents:
  - id: AdgroupQuota
    intent: Check an ad group's dynamic quota
    question: How many ad groups can I create before hitting the dynamic quota?
  phrasing_ops: 1
  slug: tiktok-ads-ads-management-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The APP Management API from TikTok Marketing API — 6 operation(s) for app management.
  name: TikTok Marketing API APP Management API
  phrasing_intents:
  - id: AppCreate
    intent: Register an app for retargeting
    question: How do I register an app so I can retarget people who downloaded my mobile app?
  - id: AppInfo
    intent: Get an app's information
    question: What are the details of a specific app?
  - id: AppList
    intent: List an advertiser's apps
    question: Which apps does an advertiser have?
  - id: AppOptimization_event
    intent: List conversion events for an app
    question: Which conversion events can I optimize an app campaign toward?
  - id: AppOptimization_eventRetargeting
    intent: List retargeting events for an app
    question: What retargeting events are available for an app?
  - id: AppUpdate
    intent: Update an app's download link or tracking URL
    question: Can I point an app's download link to a new URL?
  phrasing_ops: 6
  slug: tiktok-ads-app-management-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Audience API from TikTok Marketing API — 18 operation(s) for audience.
  name: TikTok Marketing API Audience API
  phrasing_intents:
  - id: AudienceInsightOverlap
    intent: Compare audience overlap with a benchmark
    question: How much of my benchmark audience overlaps with a lookalike audience?
  - id: DmpCustom_audienceApply
    intent: Apply or disconnect a custom audience from ad groups
    question: How do I apply a custom audience to my ad groups?
  - id: DmpCustom_audienceApplyLog
    intent: Get the application log for custom audiences
    question: Which ad groups has a custom audience been applied to?
  - id: DmpCustom_audienceCreate
    intent: Create a custom audience from a file
    question: How do I upload a list of emails to create a custom audience?
  - id: DmpCustom_audienceDelete
    intent: Delete custom audiences
    question: How do I delete custom audiences I no longer use?
  - id: DmpCustom_audienceFileUpload
    intent: Upload a data file for a custom audience
    question: How do I upload a CSV of customer emails to build a custom audience?
  - id: DmpCustom_audienceGet
    intent: Get details of custom audiences
    question: What are the details of a custom audience I created?
  - id: DmpCustom_audienceList
    intent: List custom audiences
    question: Which custom audiences exist for my advertiser?
  phrasing_ops: 18
  slug: tiktok-ads-audience-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Automated_Rules API from TikTok Marketing API — 7 operation(s) for automated_rules.
  name: TikTok Marketing API Automated Rules API
  phrasing_intents:
  - id: OptimizerRuleBatch_bind
    intent: Bind objects to automated rules
    question: How do I attach a set of objects to existing automated rules?
  - id: OptimizerRuleCreate
    intent: Create automated rules
    question: How do I create automated rules for my campaigns?
  - id: OptimizerRuleGet
    intent: Get an automated rule
    question: What are the details of one automated rule?
  - id: OptimizerRuleList
    intent: List automated rules
    question: Which automated rules exist for my advertiser?
  - id: OptimizerRuleResultGet
    intent: Get a rule's result details
    question: What happened when an automated rule fired?
  - id: OptimizerRuleResultList
    intent: List automated rule results
    question: What results have my automated rules produced?
  - id: OptimizerRuleUpdate
    intent: Update an automated rule
    question: How do I change an existing automated rule?
  phrasing_ops: 7
  slug: tiktok-ads-automated-rules-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The BC API from TikTok Marketing API — 36 operation(s) for bc.
  name: TikTok Marketing API BC API
  phrasing_intents:
  - id: BcAccountTransactionGet
    intent: Get a Business Center's transaction history
    question: How do I see the transaction history for a Business Center?
  - id: BcAssetAdminDelete
    intent: Delete assets as a Business Center admin
    question: Can a Business Center admin delete assets?
  - id: BcAssetAdminGet
    intent: List assets a Business Center admin can access
    question: Which assets can a Business Center admin see?
  - id: BcAssetAssign
    intent: Assign an asset to a user
    question: How do I give a user access to an asset?
  - id: BcAssetGet
    intent: List ads assets of a Business Center
    question: What account and campaign assets belong to my ad account?
  - id: BcAssetMemberGet
    intent: List members of an asset
    question: Who has access to a given asset?
  - id: BcAssetPartnerGet
    intent: List partners of an asset
    question: Which partners are linked to an asset?
  - id: BcAssetUnassign
    intent: Revoke a user's access to an asset
    question: How do I take away a user's access to an asset?
  phrasing_ops: 36
  slug: tiktok-ads-bc-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Campaign Creation API from TikTok Marketing API — 15 operation(s) for campaign creation.
  name: TikTok Marketing API Campaign Creation API
  phrasing_intents:
  - id: CampaignGmv_maxCreate
    intent: Create a GMV Max Smart Plus campaign
    question: How do I create a GMV Max Smart Plus campaign?
  - id: CampaignGmv_maxInfo
    intent: Get a GMV Max campaign
    question: What are the settings of a GMV Max campaign?
  - id: CampaignGmv_maxSessionCreate
    intent: Create a session for a GMV Max campaign
    question: How do I add a session to a GMV Max campaign?
  - id: CampaignGmv_maxSessionDelete
    intent: Delete a GMV Max Smart Plus session
    question: Can I delete a GMV Max Smart Plus session?
  - id: CampaignGmv_maxSessionGet
    intent: Get GMV Max Smart Plus session details
    question: What are the details of a GMV Max Smart Plus session?
  - id: CampaignGmv_maxSessionList
    intent: List sessions of a GMV Max campaign
    question: Which sessions belong to a GMV Max campaign?
  - id: CampaignGmv_maxSessionUpdate
    intent: Update a GMV Max campaign session
    question: How do I change the session settings of a GMV Max campaign?
  - id: CampaignGmv_maxUpdate
    intent: Update a GMV Max campaign
    question: How do I rename a GMV Max campaign?
  phrasing_ops: 15
  slug: tiktok-ads-campaign-creation-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Catalog API from TikTok Marketing API — 27 operation(s) for catalog.
  name: TikTok Marketing API Catalog API
  phrasing_intents:
  - id: CatalogAvailable_countryGet
    intent: List countries a catalog can advertise to
    question: In which countries can a catalog for a specific business account be targeted?
  - id: CatalogCapitalize
    intent: Migrate a catalog to a Business Center
    question: How do I move a catalog from my ad account into a Business Center?
  - id: CatalogCreate
    intent: Create a catalog for ads
    question: How do I create a product catalog for a TikTok Ads account?
  - id: CatalogDelete
    intent: Delete a catalog
    question: How do I delete a catalog?
  - id: CatalogEventsourceBind
    intent: Bind event sources to a catalog
    question: How do I connect a pixel or app to a catalog?
  - id: CatalogEventsourceUnbind
    intent: Unbind event sources from a catalog
    question: How do I disconnect a pixel from a catalog?
  - id: CatalogEventsource_bindGet
    intent: Get event source binding on a catalog
    question: Which event sources are bound to a catalog?
  - id: CatalogFeedCreate
    intent: Create a catalog feed
    question: How do I create a feed to upload product data?
  phrasing_ops: 27
  slug: tiktok-ads-catalog-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Comments API from TikTok Marketing API — 14 operation(s) for comments.
  name: TikTok Marketing API Comments API
  phrasing_intents:
  - id: BlockedwordCheck
    intent: Check whether words are blocked
    question: Is a word already on my blocked word list?
  - id: BlockedwordCreate
    intent: Add words to the blocked list
    question: How do I block a word from appearing in my ad comments?
  - id: BlockedwordDelete
    intent: Remove words from the blocked list
    question: How do I unblock a word I added by mistake?
  - id: BlockedwordList
    intent: List blocked words
    question: What words are currently blocked on my ad account?
  - id: BlockedwordTaskCheck
    intent: Check a blocked word export task
    question: Has my blocked word export finished?
  - id: BlockedwordTaskCreate
    intent: Export blocked words from an advertiser account
    question: How do I export a list of words blocked from comments on an account?
  - id: BlockedwordUpdate
    intent: Replace a blocked word
    question: How do I swap one blocked word for another?
  - id: CommentDelete
    intent: Delete a comment on an ad
    question: How do I remove a comment from my ad?
  phrasing_ops: 14
  slug: tiktok-ads-comments-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Creative Management API from TikTok Marketing API — 15 operation(s) for creative management.
  name: TikTok Marketing API Creative Management API
  phrasing_intents:
  - id: CreativeAssetDelete
    intent: Delete creative assets
    question: How do I delete images or videos from my ad account's creative library?
  - id: CreativeAssetShare
    intent: Share creative assets with other advertisers
    question: How do I share my creative assets with another ad account?
  - id: CreativeImageEdit
    intent: Edit an image's size or apply creative edits
    question: How do I resize an image to a specific width and height?
  - id: CreativePortfolioCreate
    intent: Create a creative portfolio
    question: How do I create a portfolio to group my creatives?
  - id: CreativePortfolioGet
    intent: Get a creative portfolio
    question: How do I view the contents of one creative portfolio?
  - id: CreativePortfolioList
    intent: List creative portfolios
    question: Which creative portfolios exist in my ad account?
  - id: CreativeShareable_linkCreate
    intent: Create a shareable link to creatives
    question: How do I generate a link to share my creatives with a teammate?
  - id: CreativeSmart_textGenerate
    intent: Generate smart text for creatives
    question: How do I generate smart text for an ad group?
  phrasing_ops: 15
  slug: tiktok-ads-creative-management-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Identity API from TikTok Marketing API — 1 operation(s) for identity.
  name: TikTok Marketing API Identity API
  phrasing_intents:
  - id: Gmv_maxIdentityGet
    intent: Get GMV Max identity info
    question: How do I get the GMV Max identity info for a store?
  phrasing_ops: 1
  slug: tiktok-ads-identity-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Measurement API from TikTok Marketing API — 11 operation(s) for measurement.
  name: TikTok Marketing API Measurement API
  phrasing_intents:
  - id: OfflineCreate
    intent: Create an offline event set
    question: How do I create an offline event set for a store's in-store purchases?
  - id: OfflineDelete
    intent: Delete an offline event set
    question: How do I delete an offline event set I no longer track?
  - id: OfflineGet
    intent: Get offline event sets
    question: Which offline event sets exist for my advertiser?
  - id: OfflineUpdate
    intent: Update an offline event set
    question: How do I rename an offline event set?
  - id: PixelCreate
    intent: Create a pixel
    question: How do I create a pixel to track website events?
  - id: PixelEventCreate
    intent: Add events to a pixel
    question: How do I define which events a pixel should track?
  - id: PixelEventDelete
    intent: Delete a pixel event
    question: How do I remove a single pixel event a tracker sent by mistake?
  - id: PixelEventStats
    intent: View pixel event statistics
    question: How many times has a pixel event fired over a date range?
  phrasing_ops: 11
  slug: tiktok-ads-measurement-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Reporting API from TikTok Marketing API — 7 operation(s) for reporting.
  name: TikTok Marketing API Reporting API
  phrasing_intents:
  - id: Gmv_maxReportGet
    intent: Get GMV Max report data
    question: How do I pull GMV Max data for a store over a date range?
  - id: ReportIntegratedGet
    intent: Run a synchronous report
    question: Can I run a report and get the results back immediately?
  - id: ReportTaskCancel
    intent: Cancel an asynchronous report task
    question: How do I cancel a report that's still running?
  - id: ReportTaskCheck
    intent: Check the status of an async report task
    question: Has my asynchronous report finished processing?
  - id: ReportTaskCreate
    intent: Create an asynchronous report task
    question: How do I request a large report that takes a while to generate?
  - id: Smart_plusMaterial_reportBreakdown
    intent: Break down Smart Plus material performance
    question: How do I see which materials drive the most sales?
  - id: Smart_plusMaterial_reportOverview
    intent: Get an overview of Smart Plus materials
    question: What's the overall performance of my Smart Plus materials?
  phrasing_ops: 7
  slug: tiktok-ads-reporting-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Store API from TikTok Marketing API — 4 operation(s) for store.
  name: TikTok Marketing API Store API
  phrasing_intents:
  - id: Gmv_maxExclusive_authorizationCreate
    intent: Authorize a store for GMV Max exclusive access
    question: How do I whitelist a TikTok Shop for GMV Max exclusive authorization?
  - id: Gmv_maxExclusive_authorizationGet
    intent: Check a store's GMV Max authorization
    question: Is my store already authorized for GMV Max?
  - id: Gmv_maxStoreList
    intent: List GMV Max stores for an advertiser
    question: Which stores are set up for GMV Max?
  - id: Gmv_maxStoreShop_ad_usage_check
    intent: Check GMV Max ad usage on a store
    question: Has a GMV Max ad run on a store yet?
  phrasing_ops: 4
  slug: tiktok-ads-store-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Tool API from TikTok Marketing API — 19 operation(s) for tool.
  name: TikTok Marketing API Tool API
  phrasing_intents:
  - id: SearchRegion
    intent: Find available locations for targeting
    question: Which countries and regions can I target ads at?
  - id: ToolAction_category
    intent: List action categories for ads
    question: What conversion actions can I target in my ads?
  - id: ToolBidRecommend
    intent: Get a suggested bid for a campaign
    question: What bid should I set for a campaign targeting certain locations?
  - id: ToolBrand_safetyPartnerAuthorizeStatus
    intent: Check a brand safety partner's authorization
    question: Is my brand safety partner authorized for this advertiser?
  - id: ToolCarrier
    intent: List carriers available for targeting
    question: Which mobile carriers can I target ads at?
  - id: ToolContextual_tagGet
    intent: List contextual tags for an objective
    question: What contextual tags can I target for a video views campaign?
  - id: ToolContextual_tagInfo
    intent: Get details of contextual tags
    question: What do specific contextual tags mean?
  - id: ToolHashtagGet
    intent: Get hashtags by ID
    question: What hashtags are associated with specific keyword IDs?
  phrasing_ops: 19
  slug: tiktok-ads-tool-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Video API from TikTok Marketing API — 1 operation(s) for video.
  name: TikTok Marketing API Video API
  phrasing_intents:
  - id: Gmv_maxVideoGet
    intent: Get GMV Max video info
    question: Can I pull the GMV Max video info for a store?
  phrasing_ops: 1
  slug: tiktok-ads-video-api
- baseURL: https://business-api.tiktok.com/open_api
  baseurl_source: declared
  description: The Ad Group API from TikTok Marketing API — 4 operation(s) for ad group.
  name: TikTok Marketing API Ad Group API
  phrasing_intents:
  - id: Smart_plusAdgroupCreate
    intent: Create a Smart Plus ad group
    question: How do I create a new ad group for a campaign?
  - id: Smart_plusAdgroupGet
    intent: Get a Smart Plus ad group
    question: What are the settings of one of my ad groups?
  - id: Smart_plusAdgroupStatusUpdate
    intent: Pause or resume a Smart Plus ad group
    question: How do I pause an ad group?
  - id: Smart_plusAdgroupUpdate
    intent: Update a Smart Plus ad group
    question: How do I raise the bid on a Smart Plus ad group?
  phrasing_ops: 4
  slug: tiktok-ads-ad-group-api
artifact_total: 35
asyncapis:
- description: ''
  name: Tiktok Ads Webhooks
  slug: tiktok-ads-webhooks
collections:
- collection_type: open
  name: TikTok API for Business — Marketing API
  slug: open-tiktok-ads-marketing-api
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/tiktok/tiktok-business-api-sdk/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/tiktok-ads/capabilities/tiktok-ads-capability-edges.yml
  title: TikTok Marketing API Business Capability Map
  type: CapabilityMap
  url: capabilities/tiktok-ads-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/tiktok-ads/openapi/_original/tiktok-ads-marketing-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tiktok-ads-marketing-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/tiktok-ads/overlays/tiktok-ads-marketing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiktok-ads-marketing-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tiktok-ads/mcp/tiktok-ads-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tiktok-ads-mcp.yml
- group: build
  href: https://artifacts.apis.io/tiktok-ads/mcp/tiktok-ads-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tiktok-ads-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tiktok-ads/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tiktok-ads/agentic-access/tiktok-ads-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiktok-ads-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/tiktok-ads/llms/tiktok-ads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiktok-ads-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiktok-ads/well-known/tiktok-ads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiktok-ads-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tiktok-ads/authentication/tiktok-ads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiktok-ads-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tiktok-ads/scopes/tiktok-ads-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tiktok-ads-scopes.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/conventions/tiktok-ads-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiktok-ads-conventions.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/errors/tiktok-ads-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiktok-ads-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/data-model/tiktok-ads-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiktok-ads-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tiktok-ads/rate-limits/tiktok-ads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiktok-ads-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiktok-ads/plans/tiktok-ads-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiktok-ads-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/tiktok-ads/sandbox/tiktok-ads-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tiktok-ads-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/asyncapi/tiktok-ads-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tiktok-ads-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/lifecycle/tiktok-ads-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiktok-ads-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://business-api.tiktok.com/portal/api-service-status
- group: operate
  title: ''
  type: Deprecation
  url: https://business-api.tiktok.com/portal/docs?id=1740578661644289
- group: operate
  href: https://artifacts.apis.io/tiktok-ads/changelog/tiktok-ads-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiktok-ads-changelog.yml
- group: design
  href: https://artifacts.apis.io/tiktok-ads/conformance/tiktok-ads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiktok-ads-conformance.yml
- group: build
  href: https://artifacts.apis.io/tiktok-ads/packages/tiktok-ads-packages.yml
  title: ''
  type: Packages
  url: packages/tiktok-ads-packages.yml
- group: build
  href: https://artifacts.apis.io/tiktok-ads/packages/tiktok-ads-packages.yml
  title: ''
  type: SDKs
  url: packages/tiktok-ads-packages.yml
- group: auth
  href: https://artifacts.apis.io/tiktok-ads/security/tiktok-ads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiktok-ads-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tiktok-ads/security/tiktok-ads-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tiktok-ads-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/tiktok
- group: company
  title: ''
  type: Website
  url: https://www.tiktok.com/business/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://business-api.tiktok.com/portal
- group: docs
  title: ''
  type: Documentation
  url: https://business-api.tiktok.com/portal/docs
- group: docs
  title: ''
  type: APIReference
  url: https://business-api.tiktok.com/portal/docs?id=1735713875563521
- group: start
  title: ''
  type: GettingStarted
  url: https://business-api.tiktok.com/portal/docs?id=1735713609895937
- group: build
  title: ''
  type: Postman
  url: https://business-api.tiktok.com/portal/docs?id=1747849403155521
- group: operate
  title: ''
  type: Support
  url: https://ads.tiktok.com/help/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiktok
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/tiktok/tiktok-business-api-sdk
- group: company
  title: ''
  type: Blog
  url: https://ads.tiktok.com/business/en/blog
- group: company
  title: ''
  type: DeveloperBlog
  url: https://business-api.tiktok.com/portal/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tiktok.com/business/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ads.tiktok.com/i18n/signup
- group: start
  title: ''
  type: Login
  url: https://ads.tiktok.com/i18n/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiktok.com/legal/page/global/terms-of-service/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiktok.com/legal/page/global/privacy-policy/en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/tiktokforbusiness/
- group: commercial
  href: https://artifacts.apis.io/tiktok-ads/terms/tiktok-ads-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiktok-ads-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiktok-ads/privacy/tiktok-ads-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiktok-ads-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiktok-ads/eligibility/tiktok-ads-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiktok-ads-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiktok-ads/ai-preferences/tiktok-ads-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiktok-ads-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiktok-ads/data-license/tiktok-ads-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiktok-ads-data-license.yml
created: '2026-05-11'
description: TikTok for Business is TikTok's advertising platform, where brands, agencies and advertisers create, manage and optimize ad campaigns across TikTok and its family of apps. The TikTok API for Business — the Marketing API at business-api.tiktok.com/open_api/v1.3 — is the REST interface behind it, covering advertiser accounts, campaigns, ad groups, ads, Upgraded Smart+ and GMV Max automation, creatives and files, product catalogs, custom and lookalike audiences, Business Center asset and member administration, conversion measurement through the Events API, and synchronous plus asynchronous reporting. Access is granted by a three-legged advertiser authorization that issues a long-lived token presented in an Access-Token header, with permissions expressed as a three-level hierarchy of numeric scope IDs. TikTok also operates a hosted Model Context Protocol server that packages roughly 400 of these endpoints as OAuth-protected MCP tools for AI agents.
finops:
- has_sources: true
  method: derived
  name: TikTok Marketing API Finops
  primary_unit: ''
  service_category: ''
  slug: tiktok-ads-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiktok-ads.png
layout: provider
mcp_servers:
- description: Remote MCP server at business-api.tiktok.com over HTTP requiring OAuth.
  name: TikTok for Business MCP Server
  slug: tiktok-for-business-mcp-server
modified: '2026-09-16'
name: TikTok Marketing API
nav: Providers
network: true
overview: 'TikTok Marketing API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account Management API, Ad API, Ads Management API, and 15 more. Tagged areas include Advertising, Marketing, Social Media, Ad Campaigns, and Performance Marketing.


  The TikTok Marketing API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TikTok Marketing API''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: TikTok Marketing API Plans Pricing
  plan_count: 0
  slug: tiktok-ads-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: TikTok Marketing API Rate Limits
  slug: tiktok-ads-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: TikTok Marketing API API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: tiktok-ads-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.9
  coverage:
    artifact_dirs: 43
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 49.1
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tiktok-ads/tiktok-ads-2026-06-20T195404.png
security:
- kind: authentication
  name: TikTok Marketing API Authentication
  slug: tiktok-ads-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: TikTok Marketing API Domain Security
  slug: tiktok-ads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TikTok Marketing API Vulnerability Disclosure
  slug: tiktok-ads-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 6
skills:
- name: Build and share a TikTok custom audience
  slug: tiktok-ads-build-custom-audience
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-build-custom-audience.md
- name: Launch a TikTok GMV Max shop campaign
  slug: tiktok-ads-launch-gmv-max-campaign
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-launch-gmv-max-campaign.md
- name: Launch an Upgraded Smart+ campaign on TikTok
  slug: tiktok-ads-launch-smart-plus-campaign
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-launch-smart-plus-campaign.md
- name: Manage TikTok Business Center assets and members
  slug: tiktok-ads-manage-business-center-assets
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-manage-business-center-assets.md
- name: Onboard a product catalog to TikTok
  slug: tiktok-ads-onboard-product-catalog
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-onboard-product-catalog.md
- name: Pull a TikTok Ads performance report
  slug: tiktok-ads-pull-performance-report
  url: https://artifacts.apis.io/tiktok-ads/skills/tiktok-ads-pull-performance-report.md
slug: tiktok-ads
tags:
- Advertising
- Marketing
- Social Media
- Ad Campaigns
- Performance Marketing
- Conversion Tracking
- Audience Management
- Reporting
- Product Catalog
website: https://www.tiktok.com/business/
---
