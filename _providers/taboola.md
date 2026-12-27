---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Taboola Agentic Access
  operation_count: 60
  slug: taboola-agentic-access
  summary_line: 60 operations · 21 acting
api_count: 7
apis:
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Accounts API from Taboola — 3 operation(s) for accounts.
  name: Taboola Accounts API
  phrasing_intents:
  - id: getAllowedAccounts
    intent: List the accounts my credentials can access
    question: Which Taboola accounts can my API credentials act on?
  - id: getAdvertiserAccountsInNetwork
    intent: List advertiser accounts in a network
    question: What advertiser accounts sit under my network account?
  - id: getAccountDetails
    intent: Get details of one account
    question: How do I look up the details of a single account?
  phrasing_ops: 3
  slug: taboola-accounts-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Audience Targeting API from Taboola — 1 operation(s) for audience targeting.
  name: Taboola Audience Targeting API
  phrasing_intents:
  - id: getMyAudienceTargeting
    intent: View a campaign's My Audience targeting
    question: Which of my own audiences is a campaign currently targeting?
  - id: updateMyAudienceTargeting
    intent: Change a campaign's My Audience targeting
    question: How do I point a campaign at one of my own audiences?
  phrasing_ops: 2
  slug: taboola-audience-targeting-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Bulk create, update, and delete items across campaigns.
  name: Taboola Bulk Items API
  phrasing_intents:
  - id: massCreateItems
    intent: Create many items in one campaign at once
    question: How do I add a whole batch of ads to a single campaign in one request?
  - id: bulkCreateItemsAcrossCampaigns
    intent: Create the same items in several campaigns
    question: How do I push the same set of ads into several campaigns at once?
  - id: bulkUpdateItemsAcrossCampaigns
    intent: Update items across several campaigns
    question: Can I edit items that live in different campaigns with one call?
  - id: bulkDeleteItemsAcrossCampaigns
    intent: Delete items across several campaigns
    question: Can I remove ads from many different campaigns in a single call?
  phrasing_ops: 4
  slug: taboola-bulk-items-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Bulk update or create campaigns across accounts on the network.
  name: Taboola Bulk Operations API
  phrasing_intents:
  - id: getAllCampaignsAcrossNetwork
    intent: List campaigns across the whole network
    question: How do I see basic details for every campaign across my network's advertisers?
  - id: bulkUpdateCampaigns
    intent: Update many campaigns in one call
    question: Can I change settings on many campaigns with a single API call?
  phrasing_ops: 2
  slug: taboola-bulk-operations-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Standard ad items (creatives) belonging to a campaign.
  name: Taboola Campaign Items API
  phrasing_intents:
  - id: getAllCampaignItems
    intent: List the items in a campaign
    question: How do I see all the ads running in one campaign?
  - id: createCampaignItem
    intent: Add a new ad item to a campaign
    question: How do I add a new ad with a landing page URL to a campaign?
  - id: getCampaignItem
    intent: Get one item from a campaign
    question: How do I look up a single ad item by its ID?
  - id: updateCampaignItem
    intent: Edit an existing campaign item
    question: How do I change the headline of an ad that's already live?
  - id: deleteCampaignItem
    intent: Delete an item from a campaign
    question: How do I remove one ad from a campaign for good?
  phrasing_ops: 5
  slug: taboola-campaign-items-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Create, retrieve, update, duplicate, and delete advertising campaigns.
  name: Taboola Campaigns API
  phrasing_intents:
  - id: getAllCampaigns
    intent: List all campaigns in an account
    question: How do I see all the campaigns in my advertiser account?
  - id: createCampaign
    intent: Create a new advertising campaign
    question: How do I launch a new campaign with a CPC bid and daily cap?
  - id: getCampaign
    intent: Get one campaign's settings
    question: How do I look up a single campaign by its ID?
  - id: updateCampaign
    intent: Update an existing campaign
    question: How do I change the CPC bid on a campaign that's already running?
  - id: deleteCampaign
    intent: Terminate a campaign
    question: How do I permanently delete a campaign?
  - id: duplicateCampaign
    intent: Duplicate an existing campaign
    question: Can I copy an existing campaign instead of rebuilding it from scratch?
  phrasing_ops: 6
  slug: taboola-campaigns-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Combined Audiences API from Taboola — 2 operation(s) for combined audiences.
  name: Taboola Combined Audiences API
  phrasing_intents:
  - id: getAllCombinedAudiences
    intent: List combined audiences in an account
    question: What combined audiences have I built in my account?
  - id: createCombinedAudience
    intent: Create a combined audience
    question: How do I combine several audience segments into one new audience?
  - id: getCombinedAudience
    intent: Get one combined audience
    question: How do I see which segments make up a particular combined audience?
  - id: updateCombinedAudience
    intent: Update a combined audience
    question: How do I change the segments in a combined audience I already created?
  phrasing_ops: 4
  slug: taboola-combined-audiences-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Conversion Rules API from Taboola — 4 operation(s) for conversion rules.
  name: Taboola Conversion Rules API
  phrasing_intents:
  - id: getAllConversionRules
    intent: List an account's conversion rules
    question: What conversion rules are set up on my account?
  - id: createConversionRule
    intent: Create a conversion rule
    question: How do I start tracking a new conversion event like a purchase?
  - id: getAllConversionRulesPlusData
    intent: List conversion rules with their data
    question: How many conversions has each of my conversion rules recorded?
  - id: getConversionRule
    intent: Get one conversion rule
    question: How do I look up a single conversion rule by its ID?
  - id: updateConversionRule
    intent: Update a conversion rule
    question: How do I rename or change an existing conversion rule?
  - id: archiveConversionRule
    intent: Archive a conversion rule
    question: How do I retire a conversion rule I no longer use?
  phrasing_ops: 6
  slug: taboola-conversion-rules-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Custom Audiences API from Taboola — 1 operation(s) for custom audiences.
  name: Taboola Custom Audiences API
  phrasing_intents:
  - id: getAllCustomAudiences
    intent: List custom audiences for an account
    question: What custom audiences can I target from my account?
  phrasing_ops: 1
  slug: taboola-custom-audiences-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Dictionary API from Taboola — 16 operation(s) for dictionary.
  name: Taboola Dictionary API
  phrasing_intents:
  - id: getListOfCountries
    intent: List countries available for targeting
    question: Which countries can I target with my campaigns?
  - id: getRegionsInCountry
    intent: List regions within a country
    question: What states or regions can I target inside a country?
  - id: getCitiesInCountry
    intent: List cities within a country
    question: Which cities can I target in a given country?
  - id: getPostalCodes
    intent: List postal codes for a country
    question: Can I target ads by zip or postal code?
  - id: getDMAs
    intent: List US DMAs
    question: Which US designated market areas can I target?
  - id: getListOfBrowsers
    intent: List browsers available for targeting
    question: Which web browsers can I include or exclude in targeting?
  - id: getListOfOperatingSystems
    intent: List operating systems for targeting
    question: Which operating systems can I target my ads to?
  - id: getListOfIosVersions
    intent: List iOS versions for targeting
    question: Can I target specific iOS versions?
  phrasing_ops: 16
  slug: taboola-dictionary-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The First Party Audiences API from Taboola — 3 operation(s) for first party audiences.
  name: Taboola First Party Audiences API
  phrasing_intents:
  - id: createFirstPartyAudience
    intent: Create a first-party audience
    question: How do I create an audience from my own customer data?
  - id: addRemoveAudienceUsers
    intent: Add or remove users in a first-party audience
    question: How do I upload hashed emails into one of my audiences?
  - id: getMyAudience
    intent: Get one first-party audience
    question: How do I check the details of a first-party audience I uploaded?
  phrasing_ops: 3
  slug: taboola-first-party-audiences-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Lookalike Audiences API from Taboola — 1 operation(s) for lookalike audiences.
  name: Taboola Lookalike Audiences API
  phrasing_intents:
  - id: getLookalikeAudiences
    intent: List lookalike audiences for an account
    question: Which lookalike audiences are available to my account?
  phrasing_ops: 1
  slug: taboola-lookalike-audiences-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Marketplace Audiences API from Taboola — 1 operation(s) for marketplace audiences.
  name: Taboola Marketplace Audiences API
  phrasing_intents:
  - id: getMarketplaceAudiences
    intent: List marketplace third-party audiences
    question: Which third-party marketplace audiences can I target?
  phrasing_ops: 1
  slug: taboola-marketplace-audiences-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Estimate reach for campaign targeting before launching.
  name: Taboola Reach Estimator API
  phrasing_intents:
  - id: estimateCampaignReach
    intent: Estimate a campaign's reach
    question: How many impressions could my targeting reach?
  phrasing_ops: 1
  slug: taboola-reach-estimator-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: The Reports API from Taboola — 3 operation(s) for reports.
  name: Taboola Reports API
  phrasing_intents:
  - id: getCampaignSummaryReport
    intent: Get campaign performance by dimension
    question: How did my campaigns perform day by day last month?
  - id: getTopCampaignContent
    intent: Get top performing ad items
    question: Which of my ads performed best over a date range?
  - id: getRealTimeAdsReport
    intent: Get a near real-time ads performance snapshot
    question: How are my ads performing right now?
  phrasing_ops: 3
  slug: taboola-reports-api
- baseURL: https://backstage.taboola.com/backstage/api/1.0
  baseurl_source: declared
  description: Performance video items (motion ads).
  name: Taboola Video Items API
  phrasing_intents:
  - id: getAllVideoItems
    intent: List a campaign's performance video items
    question: How do I see the motion ads in a campaign?
  - id: createVideoItem
    intent: Create a performance video item
    question: How do I add a motion ad to a campaign?
  phrasing_ops: 2
  slug: taboola-video-items-api
artifact_total: 96
collections:
- collection_type: postman
  name: Taboola Backstage Accounts API
  slug: postman-taboola-accounts-api
- collection_type: postman
  name: Taboola Backstage Accounts Audience Targeting API
  slug: postman-taboola-audience-targeting-api
- collection_type: postman
  name: Taboola Backstage Accounts Bulk Items API
  slug: postman-taboola-bulk-items-api
- collection_type: postman
  name: Taboola Backstage Accounts Bulk Operations API
  slug: postman-taboola-bulk-operations-api
- collection_type: postman
  name: Taboola Backstage Accounts Campaign Items API
  slug: postman-taboola-campaign-items-api
- collection_type: postman
  name: Taboola Backstage Accounts Campaigns API
  slug: postman-taboola-campaigns-api
- collection_type: postman
  name: Taboola Backstage Accounts Combined Audiences API
  slug: postman-taboola-combined-audiences-api
- collection_type: postman
  name: Taboola Backstage Accounts Conversion Rules API
  slug: postman-taboola-conversion-rules-api
- collection_type: postman
  name: Taboola Backstage Accounts Custom Audiences API
  slug: postman-taboola-custom-audiences-api
- collection_type: postman
  name: Taboola Backstage Accounts Dictionary API
  slug: postman-taboola-dictionary-api
- collection_type: postman
  name: Taboola Backstage Accounts First Party Audiences API
  slug: postman-taboola-first-party-audiences-api
- collection_type: postman
  name: Taboola Backstage Accounts Lookalike Audiences API
  slug: postman-taboola-lookalike-audiences-api
- collection_type: postman
  name: Taboola Backstage Accounts Marketplace Audiences API
  slug: postman-taboola-marketplace-audiences-api
- collection_type: postman
  name: Taboola Backstage Accounts Reach Estimator API
  slug: postman-taboola-reach-estimator-api
- collection_type: postman
  name: Taboola Backstage Accounts Reports API
  slug: postman-taboola-reports-api
- collection_type: postman
  name: Taboola Backstage Accounts Video Items API
  slug: postman-taboola-video-items-api
- collection_type: open
  name: Taboola Backstage Accounts API
  slug: open-taboola-accounts-api
- collection_type: open
  name: Taboola Backstage Accounts Audience Targeting API
  slug: open-taboola-audience-targeting-api
- collection_type: open
  name: Taboola Backstage Accounts API
  slug: open-taboola-backstage-accounts-api
- collection_type: open
  name: Taboola Backstage Audiences API
  slug: open-taboola-backstage-audiences-api
- collection_type: open
  name: Taboola Backstage Campaigns API
  slug: open-taboola-backstage-campaigns-api
- collection_type: open
  name: Taboola Backstage Conversions API
  slug: open-taboola-backstage-conversions-api
- collection_type: open
  name: Taboola Backstage Dictionary API
  slug: open-taboola-backstage-dictionary-api
- collection_type: open
  name: Taboola Backstage Campaign Items API
  slug: open-taboola-backstage-items-api
- collection_type: open
  name: Taboola Backstage Reports API
  slug: open-taboola-backstage-reports-api
- collection_type: open
  name: Taboola Backstage Accounts Bulk Items API
  slug: open-taboola-bulk-items-api
- collection_type: open
  name: Taboola Backstage Accounts Bulk Operations API
  slug: open-taboola-bulk-operations-api
- collection_type: open
  name: Taboola Backstage Accounts Campaign Items API
  slug: open-taboola-campaign-items-api
- collection_type: open
  name: Taboola Backstage Accounts Campaigns API
  slug: open-taboola-campaigns-api
- collection_type: open
  name: Taboola Backstage Accounts Combined Audiences API
  slug: open-taboola-combined-audiences-api
- collection_type: open
  name: Taboola Backstage Accounts Conversion Rules API
  slug: open-taboola-conversion-rules-api
- collection_type: open
  name: Taboola Backstage Accounts Custom Audiences API
  slug: open-taboola-custom-audiences-api
- collection_type: open
  name: Taboola Backstage Accounts Dictionary API
  slug: open-taboola-dictionary-api
- collection_type: open
  name: Taboola Backstage Accounts First Party Audiences API
  slug: open-taboola-first-party-audiences-api
- collection_type: open
  name: Taboola Backstage Accounts Lookalike Audiences API
  slug: open-taboola-lookalike-audiences-api
- collection_type: open
  name: Taboola Backstage Accounts Marketplace Audiences API
  slug: open-taboola-marketplace-audiences-api
- collection_type: open
  name: Taboola Backstage Accounts Reach Estimator API
  slug: open-taboola-reach-estimator-api
- collection_type: open
  name: Taboola Backstage Accounts Reports API
  slug: open-taboola-reports-api
- collection_type: open
  name: Taboola Backstage Accounts Video Items API
  slug: open-taboola-video-items-api
common:
- group: other
  href: https://artifacts.apis.io/taboola/capabilities/taboola-capability-edges.yml
  title: Taboola Business Capability Map
  type: CapabilityMap
  url: capabilities/taboola-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.taboola.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/taboola/overview
- group: agent
  href: https://artifacts.apis.io/taboola/agentic-access/taboola-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taboola-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taboola/security/taboola-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taboola-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taboola/security/taboola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taboola-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taboola/authentication/taboola-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taboola-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.taboola.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.taboola.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.taboola.com/backstage-api/reference
- group: docs
  title: Backstage API llms.txt index
  type: Documentation
  url: https://developers.taboola.com/backstage-api/llms.txt
- group: auth
  title: Authentication Basics
  type: Authentication
  url: https://developers.taboola.com/backstage-api/reference/authentication-basics
- group: auth
  title: OAuth Client Credentials Flow
  type: Authentication
  url: https://developers.taboola.com/backstage-api/reference/client-credentials-flow
- group: auth
  title: Getting An Access Token
  type: Authentication
  url: https://developers.taboola.com/backstage-api/reference/getting-an-access-token
- group: auth
  title: OAuth Token Endpoint
  type: Authentication
  url: https://backstage.taboola.com/backstage/oauth/token
- group: other
  title: Backstage API Base URL
  type: BaseURL
  url: https://backstage.taboola.com/backstage/api/1.0
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taboola
- group: build
  title: Backstage API Java Client
  type: SDKs
  url: https://github.com/taboola/backstage-api-java-client
- group: build
  title: Realize MCP Server
  type: Tools
  url: https://github.com/taboola/realize-mcp
- group: build
  title: Taboola iOS SDK (SwiftPM)
  type: SDKs
  url: https://github.com/taboola/taboola-spm-ios-sdk
- group: build
  title: Taboola Android SDK
  type: SDKs
  url: https://github.com/taboola/taboola-android
- group: build
  title: Taboola Flutter Example
  type: SDKs
  url: https://github.com/taboola/taboola-flutter-example
- group: build
  title: Taboola iOS SDK Examples
  type: CodeExamples
  url: https://github.com/taboola/ios-sdk-examples
- group: build
  title: Taboola Android SDK V4 Examples
  type: CodeExamples
  url: https://github.com/taboola/android-sdk-examples-4x
- group: build
  title: Taboola React Native Examples
  type: CodeExamples
  url: https://github.com/taboola/react-native-examples-3x
- group: build
  title: Taboola iOS AdX Adapter
  type: SDKs
  url: https://github.com/taboola/ios-adx
- group: build
  title: Prebid.js fork
  type: Tools
  url: https://github.com/taboola/Prebid.js
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taboola.com/legal-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taboola.com/policies/privacy-policy
- group: auth
  title: Taboola Trust Center
  type: TrustCenter
  url: https://www.taboola.com/trust-center
- group: operate
  title: Help Center
  type: Support
  url: https://help.taboola.com/
- group: company
  title: ''
  type: Blog
  url: https://www.taboola.com/blog
- group: company
  title: ''
  type: News
  url: https://www.taboola.com/press
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.taboola.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taboola
- group: company
  title: ''
  type: X-Twitter
  url: https://x.com/taboola
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/taboola
- group: start
  title: Realize Platform Login
  type: Login
  url: https://realize.taboola.com/
- group: start
  title: Realize Performance Platform
  type: Portal
  url: https://www.taboola.com/products/realize
- group: start
  title: Abby AI Ad Assistant
  type: Portal
  url: https://www.taboola.com/abby
- group: start
  title: GenAI Ad Maker
  type: Portal
  url: https://www.taboola.com/products/genai-ad-maker
- group: start
  title: DeeperDive
  type: Portal
  url: https://www.taboola.com/products/deeperdive
- group: start
  title: Connexity (commerce media)
  type: Portal
  url: https://www.taboola.com/products/connexity
- group: start
  title: Skimlinks (publisher monetization)
  type: Portal
  url: https://www.taboola.com/products/skimlinks
- group: start
  title: Newsroom
  type: Portal
  url: https://www.taboola.com/products/newsroom
- group: docs
  title: Mobile SDK Overview
  type: Documentation
  url: https://developers.taboola.com/taboolasdk/docs/overview
- group: docs
  title: Dynamic Creative Overview
  type: Documentation
  url: https://developers.taboola.com/dynamic-creative/docs/overview
- group: commercial
  href: https://artifacts.apis.io/taboola/plans/taboola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taboola-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taboola/rate-limits/taboola-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taboola-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taboola/finops/taboola-finops.yml
  title: ''
  type: FinOps
  url: finops/taboola-finops.yml
- group: agent
  href: https://artifacts.apis.io/taboola/llms/taboola-llms.txt
  title: Backstage API llms.txt (saved verbatim)
  type: LLMsTxt
  url: llms/taboola-llms.txt
- group: agent
  href: https://artifacts.apis.io/taboola/well-known/taboola-well-known.yml
  title: Well-known probe (api-catalog hit)
  type: WellKnown
  url: well-known/taboola-well-known.yml
- group: other
  href: https://artifacts.apis.io/taboola/well-known/taboola-api-catalog.json
  title: RFC 9727 API Catalog
  type: APICatalog
  url: well-known/taboola-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/taboola/mcp/taboola-mcp.yml
  title: Realize MCP Server
  type: MCPServer
  url: mcp/taboola-mcp.yml
- group: build
  href: https://artifacts.apis.io/taboola/mcp/taboola-tool-crosswalk.yml
  title: MCP tool to Backstage operation crosswalk
  type: ToolCrosswalk
  url: mcp/taboola-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/taboola/skills/_index.yml
  title: Taboola-published Realize Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/taboola/packages/taboola-packages.yml
  title: First-party client libraries
  type: Packages
  url: packages/taboola-packages.yml
- group: build
  href: https://artifacts.apis.io/taboola/packages/taboola-packages.yml
  title: Official SDKs
  type: SDKs
  url: packages/taboola-packages.yml
- group: design
  href: https://artifacts.apis.io/taboola/conformance/taboola-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taboola-conformance.yml
- group: auth
  href: https://artifacts.apis.io/taboola/security/taboola-trust-center.yml
  title: ISO/IEC 27001:2022 + ISO/IEC 27701:2019
  type: Compliance
  url: security/taboola-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taboola/security/taboola-vulnerability-disclosure.yml
  title: Vulnerability Disclosure Policy
  type: Security
  url: security/taboola-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/taboola/errors/taboola-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taboola-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taboola/lifecycle/taboola-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taboola-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/taboola/lifecycle/taboola-lifecycle.yml
  title: Deprecated endpoints and deprecated OAuth grant
  type: Deprecation
  url: lifecycle/taboola-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taboola/conventions/taboola-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taboola-conventions.yml
- group: operate
  href: https://artifacts.apis.io/taboola/changelog/taboola-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taboola-changelog.yml
- group: auth
  href: https://artifacts.apis.io/taboola/scopes/taboola-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taboola-scopes.yml
- group: design
  href: https://artifacts.apis.io/taboola/data-model/taboola-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taboola-data-model.yml
- group: design
  href: https://artifacts.apis.io/taboola/components/taboola-components.yml
  title: ''
  type: Components
  url: components/taboola-components.yml
- group: operate
  title: Backstage API Changelog
  type: ChangeLog
  url: https://developers.taboola.com/backstage-api/changelog
- group: operate
  title: Deprecated Endpoints
  type: Deprecation
  url: https://developers.taboola.com/backstage-api/reference/deprecated-endpoints
- group: docs
  title: Backstage API Reference
  type: APIReference
  url: https://developers.taboola.com/backstage-api/reference
- group: start
  title: Taboola Developer Portal
  type: DeveloperPortal
  url: https://developers.taboola.com/
- group: start
  title: Your Account ID
  type: GettingStarted
  url: https://developers.taboola.com/backstage-api/docs/getting-account-details
- group: auth
  title: Vulnerability Disclosure Policy
  type: Security
  url: https://policies.taboola.com/vulnerability-disclosure-policy/
- group: agent
  title: Realize Claude/Codex plugin (Agent Skills)
  type: AgentSkill
  url: https://github.com/taboola/realize-claude-plugin
- group: agent
  title: Realize MCP endpoint
  type: MCPServer
  url: https://mcp.realize.com/mcp
- group: start
  title: Realize advertiser sign-up
  type: SignUp
  url: https://ads.realizeperformance.com/signup
- group: commercial
  title: Advertise with Taboola (commercial terms are contact-driven)
  type: Pricing
  url: https://www.taboola.com/advertise/
- group: other
  href: https://artifacts.apis.io/taboola/privacy/taboola-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taboola-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taboola/compliance/taboola-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taboola-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taboola/realize-plugin
created: '2026-05-25T00:00:00.000Z'
description: 'Taboola (NASDAQ: TBLA) is a New-York-headquartered native and discovery advertising company founded in 2007 by Adam Singolda. Its Realize performance marketing platform serves recommendation widgets across major publishers (a 30-year exclusive partnership with Yahoo since 2022) and offers advertisers programmatic access via the Backstage API for campaign management, audience targeting, conversion tracking, and reporting. The company also operates Connexity (commerce media), Skimlinks (publisher monetization), and DeeperDive (content discovery), and recently shipped Abby (AI ad assistant), the GenAI Ad Maker, and an official Realize MCP server for AI-driven campaign management.'
features:
- Realize performance advertising platform with native, display, carousel, video, and app-promotion formats
- Backstage API — OAuth 2.0 client credentials, base URL https://backstage.taboola.com/backstage/api/1.0
- Campaign CRUD plus duplicate, bulk update, and network-wide campaign list endpoints
- Campaign reach estimator for impression forecasting before launch
- Campaign item (creative) and performance video item (motion ad) management
- First-party, lookalike, marketplace, custom, combined, and contextual audience targeting
- Country, region, city, postal-code, US DMA, platform, OS, browser, language, and publisher targeting
- Conversion rules (event-based and URL-based) with click-through and view-through look-back windows
- Reports API with day/week/month and campaign/site/country/platform/ad breakdowns plus top-content and real-time
- Dictionary endpoints for reference data needed by campaign targeting
- Network-account model for agencies/DSPs managing many advertisers
- Bid strategies including Fixed CPC, SmartBid (Enhanced CPC), Maximize Conversions, and Target CPA
- Mobile SDKs for iOS, Android, Flutter, React Native
- Java client SDK (backstage-api-java-client)
- Official MCP server (realize-mcp) wrapping the Backstage/Realize API with OAuth 2.1 SSO support
- Conversion tracking via Taboola pixel or server-to-server integration
- Dynamic Creative for personalized ads (GTM, JS API, S2S flows)
- Abby AI ad assistant and GenAI Ad Maker for creative automation
- DeeperDive content discovery, Newsroom analytics, Connexity commerce media, and Skimlinks affiliate monetization
- Yahoo native exclusive integration (30-year agreement signed 2022)
- Prebid.js header-bidding integration
finops:
- has_sources: true
  method: derived
  name: Taboola Finops
  primary_unit: ''
  service_category: ''
  slug: taboola-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taboola.png
json_schemas:
- name: Taboola Campaign
  property_count: 26
  slug: taboola-campaign
- name: Taboola Conversion Rule
  property_count: 14
  slug: taboola-conversion-rule
- name: Taboola Campaign Item
  property_count: 12
  slug: taboola-item
jsonld:
- class_count: 33
  name: Taboola Context
  property_count: 4
  slug: taboola-context
layout: provider
mcp_servers:
- description: 'Taboola ships a first-party, hosted Model Context Protocol server for the Realize

    advertising platform (the product surface the Backstage API also serves). It is a

    multi-user, stateless Streamable HTT'
  name: Realize MCP Server
  slug: realize-mcp-server
modified: '2026-08-13'
name: Taboola
nav: Providers
network: true
overview: 'Taboola publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Audience Targeting API, Bulk Items API, and 13 more. Tagged areas include Advertising, Native Advertising, Discovery, Performance Marketing, and AdTech.


  The Taboola catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taboola''s developer surface includes authentication, developer portal, documentation, tooling, code examples, support, engineering blog, and 75 more developer resources.'
plans:
- name: Taboola Plans Pricing
  plan_count: 2
  slug: taboola-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Taboola Rate Limits
  slug: taboola-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Taboola — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: taboola-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.49
  coverage:
    artifact_dirs: 39
    catalog_earned: 76.3
    catalog_earned_first_party: 16.0
    catalog_gap: 38.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 28.0
    contract_quality: 70.6
    developer_ergonomics: 80.2
    discoverability: 81.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 71.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taboola/taboola-2026-06-20T194849.png
security:
- kind: authentication
  name: Taboola Authentication
  slug: taboola-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Taboola Domain Security
  slug: taboola-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Taboola Vulnerability Disclosure
  slug: taboola-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Taboola Trust Center
  slug: taboola-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27701:2019
skill_count: 6
skills:
- name: accounts
  slug: taboola-accounts
  url: https://artifacts.apis.io/taboola/skills/taboola-accounts.md
- name: campaigns
  slug: taboola-campaigns
  url: https://artifacts.apis.io/taboola/skills/taboola-campaigns.md
- name: discovery
  slug: taboola-discovery
  url: https://artifacts.apis.io/taboola/skills/taboola-discovery.md
- name: manage-campaigns
  slug: taboola-manage-campaigns
  url: https://artifacts.apis.io/taboola/skills/taboola-manage-campaigns.md
- name: optimize-campaign
  slug: taboola-optimize-campaign
  url: https://artifacts.apis.io/taboola/skills/taboola-optimize-campaign.md
- name: reports
  slug: taboola-reports
  url: https://artifacts.apis.io/taboola/skills/taboola-reports.md
slug: taboola
tags:
- Advertising
- Native Advertising
- Discovery
- Performance Marketing
- AdTech
- Realize
- Backstage
- Recommendations
- Publishers
- Programmatic
website: https://www.taboola.com/
---
