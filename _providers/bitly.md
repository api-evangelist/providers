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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Bitly Agentic Access
  operation_count: 94
  slug: bitly-agentic-access
  summary_line: 94 operations · 27 acting
api_count: 2
apis:
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: List the branded short domains (BSDs) available to the authenticated account. 1 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com/v4/v4.json.
  name: Bitly BSDs API
  phrasing_intents:
  - id: getBSDs
    intent: List branded short domains
    question: Which branded short domains are available on my Bitly account?
  phrasing_ops: 1
  slug: bitly-bsds-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Create, expand, update, archive and delete Bitlinks, list them by group, and read per-link click, engagement, country, city, device and referrer metrics. 21 operation(s), extracted verbatim from the O
  name: Bitly Bitlinks API
  phrasing_intents:
  - id: createBitlink
    intent: Shorten a long URL
    question: How do I shorten a long URL with Bitly?
  - id: createFullBitlink
    intent: Create a Bitlink with title, tags and options
    question: Can I set a title, tags and an expiration date at the moment I create a short link?
  - id: deleteBitlink
    intent: Delete an unedited Bitlink
    question: Can I delete a short link I created by mistake?
  - id: updateBitlink
    intent: Edit or redirect a Bitlink
    question: How do I change where an existing short link redirects to?
  - id: getBitlink
    intent: Get a Bitlink's details
    question: What title, tags and destination does one of my short links have?
  - id: expandBitlink
    intent: Expand a short link to its long URL
    question: What long URL does a bit.ly short link point to?
  - id: getClicksForBitlink
    intent: Get a Bitlink's clicks over time
    question: How many clicks did my short link get each day this week?
  - id: getClicksSummaryForBitlink
    intent: Get a Bitlink's total clicks
    question: What is the total number of clicks on one of my links?
  phrasing_ops: 21
  slug: bitly-bitlinks-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Manage marketing campaigns and the channels inside them, grouping Bitlinks for attribution. 8 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com/v4/v4.json.
  name: Bitly Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List campaigns
    question: What marketing campaigns have I set up in Bitly?
  - id: createCampaign
    intent: Create a campaign
    question: How do I create a campaign to organize links across channels?
  - id: getCampaign
    intent: Get a campaign's details
    question: Which channels are part of a specific campaign?
  - id: updateCampaign
    intent: Update a campaign
    question: Can I rename an existing campaign?
  - id: getChannels
    intent: List channels
    question: What channels can I assign my links to?
  - id: createChannel
    intent: Create a channel
    question: How do I add a new channel like email or social to group my links?
  - id: getChannel
    intent: Get a channel's details
    question: Which Bitlinks are in a specific channel?
  - id: updateChannel
    intent: Update a channel
    question: Can I rename a channel I already created?
  phrasing_ops: 8
  slug: bitly-campaigns-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Create and update custom back-halves on existing Bitlinks and read clicks by destination for A/B rotations. 5 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com
  name: Bitly Custom Bitlinks API
  phrasing_intents:
  - id: addCustomBitlink
    intent: Add a custom back-half to a Bitlink
    question: How do I give a short link a memorable custom back-half on my branded domain?
  - id: updateCustomBitlink
    intent: Move a custom back-half to a different Bitlink
    question: Can I repoint my custom keyword to a different short link without changing the keyword?
  - id: getCustomBitlink
    intent: Get a custom Bitlink and its history
    question: Where does my custom keyword link currently point, and where did it point before?
  - id: getCustomBitlinkMetricsByDestination
    intent: Get a custom Bitlink's clicks by destination
    question: After I moved my custom keyword, how many clicks went to each past destination?
  - id: getClicksForCustomBitlink
    intent: Get click counts over a custom Bitlink's whole history
    question: How many clicks has my custom keyword link had across its entire history?
  phrasing_ops: 5
  slug: bitly-custom-bitlinks-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Manage groups (workspaces) — preferences, tags, shorten counts, exports, feature usage and historical usage — plus the full group-level click, scan and engagement analytics surface. 28 operation(s), e
  name: Bitly Groups API
  phrasing_intents:
  - id: getGroups
    intent: List groups
    question: What groups do I have access to in Bitly?
  - id: updateGroup
    intent: Rename a group or change its domains
    question: Can I rename one of my groups?
  - id: getGroup
    intent: Get a group's details
    question: Which organization and branded domains does a particular group use?
  - id: getGroupTags
    intent: List tags used in a group
    question: What tags are my team using on links in a group?
  - id: getGroupPreferences
    intent: Get a group's preferences
    question: Which domain does a group shorten links with by default?
  - id: updateGroupPreferences
    intent: Set a group's default domain
    question: How do I make a group shorten links on my branded domain by default?
  - id: getGroupShortenCounts
    intent: Count links shortened in a group over time
    question: How many links has one group shortened per day recently?
  - id: getGroupMetricsByCountries
    intent: Get a group's click traffic by country
    question: Which countries does the click traffic across a whole group come from?
  phrasing_ops: 28
  slug: bitly-groups-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Read organizations, their plan limits, and shorten counts overall and by group. 5 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com/v4/v4.json.
  name: Bitly Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List my organizations
    question: Which Bitly organizations do I belong to?
  - id: getOrganization
    intent: Get an organization's details
    question: How do I look up the details of one organization by its GUID?
  - id: getOrganizationShortenCounts
    intent: Count links shortened by an organization over time
    question: How many links has my whole organization shortened over the last few months?
  - id: getOrganizationShortenCountsByGroup
    intent: Break down an organization's shortens by group this month
    question: Which groups in my organization are shortening the most links this month?
  - id: getPlanLimits
    intent: Check an organization's plan limits
    question: How close is my organization to its plan's link and QR code limits?
  phrasing_ops: 5
  slug: bitly-organizations-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Create dynamic and static QR Codes, customize their render, fetch the image, upgrade a code to a Bitlink, and read scan metrics by browser, city, country and device OS. 16 operation(s), extracted verb
  name: Bitly QR Codes API
  phrasing_intents:
  - id: createQRCodePublic
    intent: Create a saved QR code
    question: How do I create a trackable QR code that points to a URL?
  - id: createStaticQRCodePublic
    intent: Generate a one-off static QR code image
    question: Can I just generate a QR code image for some content without saving it in my account?
  - id: getQRCodeImagePublic
    intent: Download a saved QR code's image
    question: How do I download the image for a QR code I already created?
  - id: updateQRCodePublic
    intent: Edit a QR code's title, design or tags
    question: How do I change the design or title of a single existing QR code?
  - id: getQRCodeByIdPublic
    intent: Get a QR code's details
    question: What destination and settings does one of my QR codes have?
  - id: deleteQRCode
    intent: Delete a QR code
    question: Can I delete a QR code I no longer use?
  - id: listQRMinimal
    intent: List and search a group's QR codes
    question: What QR codes exist in one of my groups?
  - id: updateQRCodesByGroup
    intent: Bulk archive or retag up to 100 QR codes
    question: Can I archive or unarchive many QR codes in one request?
  phrasing_ops: 16
  slug: bitly-qr-codes-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Read and update the authenticated user profile and read the platform limits applied to the account. 3 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com/v4/v4.j
  name: Bitly User API
  phrasing_intents:
  - id: updateUser
    intent: Update the current user's name or default group
    question: Can I change the display name on my own user account?
  - id: getUser
    intent: Get the current user's profile
    question: How do I find out which Bitly user my access token belongs to?
  - id: getPlatformLimits
    intent: Check API platform limits and usage counts
    question: What API rate limits apply to my account and how much have I used?
  phrasing_ops: 3
  slug: bitly-user-api
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: Create, read, update, delete and verify webhook endpoints that receive Bitly engagement events. 6 operation(s), extracted verbatim from the OpenAPI Bitly publishes at https://dev.bitly.com/v4/v4.json.
  name: Bitly Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are set up for my Bitly organization?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified at my own URL when an event happens in Bitly?
  - id: getWebhook
    intent: Get a webhook's configuration
    question: What URL and event is a specific webhook configured with?
  - id: updateWebhook
    intent: Update or pause a webhook
    question: Can I change the destination URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: verifyWebhook
    intent: Send a test ping to a webhook
    question: How can I test that my webhook endpoint is receiving events?
  phrasing_ops: 6
  slug: bitly-webhooks-api
- description: Bitly's official remote Model Context Protocol server, exposing 25 tools for link creation, QR Codes, analytics, groups, custom domains and bulk upload. Hosted by Bitly at https://api-ssl.bitly.com/v4
  name: Bitly MCP Server
  slug: bitly-mcp-server
- baseURL: https://api-ssl.bitly.com/v4
  baseurl_source: declared
  description: The Apps API from Bitly — 1 operation(s) for apps.
  name: Bitly Apps API
  phrasing_intents:
  - id: getOAuthApp
    intent: Look up an OAuth app by client ID
    question: How do I see the details of a Bitly OAuth app from its client ID?
  phrasing_ops: 1
  slug: bitly-apps-api
artifact_total: 39
asyncapis:
- description: ''
  name: Bitly Engagement Webhooks
  slug: bitly-engagement-webhooks
collections:
- collection_type: open
  name: Bitly Bitlinks API
  slug: open-bitly-bitlinks-api
- collection_type: open
  name: Bitly BSDs API
  slug: open-bitly-bsds-api
- collection_type: open
  name: Bitly Campaigns API
  slug: open-bitly-campaigns-api
- collection_type: open
  name: Bitly Custom Bitlinks API
  slug: open-bitly-custom-bitlinks-api
- collection_type: open
  name: Bitly Groups API
  slug: open-bitly-groups-api
- collection_type: open
  name: Bitly OAuth Apps API
  slug: open-bitly-oauth-apps-api
- collection_type: open
  name: Bitly Organizations API
  slug: open-bitly-organizations-api
- collection_type: open
  name: Bitly QR Codes API
  slug: open-bitly-qr-codes-api
- collection_type: open
  name: Bitly User API
  slug: open-bitly-user-api
- collection_type: open
  name: Bitly Webhooks API
  slug: open-bitly-webhooks-api
- collection_type: open
  name: Bitly API v4
  slug: open-bitly
common:
- group: other
  href: https://artifacts.apis.io/bitly/capabilities/bitly-capability-edges.yml
  title: Bitly Business Capability Map
  type: CapabilityMap
  url: capabilities/bitly-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bitly/overlays/bitly-oauth-apps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitly-oauth-apps-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bitly/agentic-access/bitly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitly/security/bitly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bitly/security/bitly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitly/security/bitly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitly/authentication/bitly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitly-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitly
- group: company
  title: ''
  type: Website
  url: https://bitly.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.bitly.com
- group: docs
  title: ''
  type: APIReference
  url: https://dev.bitly.com/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://bitly.com/pages/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.bitly.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.bitly.com/sign_in
- group: auth
  title: ''
  type: Authentication
  url: https://dev.bitly.com/docs/getting-started/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://dev.bitly.com/docs/getting-started/rate-limits
- group: operate
  title: ''
  type: Support
  url: https://support.bitly.com
- group: operate
  title: ''
  type: StatusPage
  url: https://bitly.statuspage.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitly
- group: company
  title: ''
  type: Blog
  url: https://bitly.com/blog/
- group: build
  href: https://artifacts.apis.io/bitly/packages/bitly-packages.yml
  title: ''
  type: Packages
  url: packages/bitly-packages.yml
- group: build
  href: https://artifacts.apis.io/bitly/packages/bitly-packages.yml
  title: ''
  type: SDKs
  url: packages/bitly-packages.yml
- group: agent
  href: https://artifacts.apis.io/bitly/well-known/bitly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bitly/well-known/bitly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitly-security.txt
- group: agent
  href: https://artifacts.apis.io/bitly/llms/bitly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitly-llms.txt
- group: design
  href: https://artifacts.apis.io/bitly/conformance/bitly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitly-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bitly/security/bitly-trust-center.yml
  title: ''
  type: Compliance
  url: security/bitly-trust-center.yml
- group: design
  href: https://artifacts.apis.io/bitly/errors/bitly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitly/lifecycle/bitly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitly-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitly/conventions/bitly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitly-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bitly/changelog/bitly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitly-changelog.yml
- group: design
  href: https://artifacts.apis.io/bitly/data-model/bitly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitly-data-model.yml
- group: start
  href: https://artifacts.apis.io/bitly/sandbox/bitly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitly-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/bitly/plans/bitly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitly/rate-limits/bitly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitly-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bitly/asyncapi/bitly-engagement-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitly-engagement-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bitly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/bitly/security/bitly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bitly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitly/scopes/bitly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitly-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.bitly.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.bitly.com
- group: operate
  title: ''
  type: Changelog
  url: https://dev.bitly.com/bitly-mcp/overview/mcp-changelog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitly.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitly.com/pages/privacy
- group: agent
  title: ''
  type: MCPServer
  url: https://dev.bitly.com/bitly-mcp/
- group: build
  href: https://artifacts.apis.io/bitly/collections/bitly.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/bitly.postman_collection.json
- group: build
  href: https://artifacts.apis.io/bitly/collections/bitly.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/bitly.opencollection.json
- group: agent
  href: https://artifacts.apis.io/bitly/skills/bitly-shorten-and-brand-a-link.md
  title: ''
  type: AgentSkill
  url: skills/bitly-shorten-and-brand-a-link.md
- group: agent
  href: https://artifacts.apis.io/bitly/skills/bitly-report-link-performance.md
  title: ''
  type: AgentSkill
  url: skills/bitly-report-link-performance.md
- group: agent
  href: https://artifacts.apis.io/bitly/skills/bitly-create-and-measure-a-qr-code.md
  title: ''
  type: AgentSkill
  url: skills/bitly-create-and-measure-a-qr-code.md
- group: agent
  href: https://artifacts.apis.io/bitly/skills/bitly-subscribe-to-engagement-events.md
  title: ''
  type: AgentSkill
  url: skills/bitly-subscribe-to-engagement-events.md
- group: commercial
  href: https://artifacts.apis.io/bitly/terms/bitly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitly/privacy/bitly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitly/eligibility/bitly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitly/ai-preferences/bitly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitly-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitly/mcp-server-guide
created: '2026-05-11'
description: Bitly is a link management platform for creating, branding, routing and measuring short links, QR Codes and link-in-bio pages at scale. The Bitly v4 REST API is a 94-operation, bearer-authenticated JSON API at https://api-ssl.bitly.com/v4 covering Bitlink creation and expansion, custom back-halves, branded short domains, groups (workspaces) and organizations, campaigns and channels, dynamic and static QR Codes, bulk shortening, engagement webhooks, and a deep click/scan analytics surface sliced by country, city, device, OS, browser and referrer. Bitly publishes its own OpenAPI 3.0 definition and operates an official remote Model Context Protocol server, making it directly callable by AI agents.
finops:
- has_sources: true
  method: derived
  name: Bitly Finops
  primary_unit: account
  service_category: ''
  slug: bitly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitly.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-ssl.bitly.com requiring OAuth; 25 tools listed.
  name: Bitly MCP Server
  slug: bitly-mcp-server
- description: ''
  name: Bitly MCP Server
  slug: https-dev-bitly-com-bitly-mcp
modified: '2026-08-13'
name: Bitly
nav: Providers
network: true
overview: 'Bitly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including BSDs API, Bitlinks API, Campaigns API, and 8 more. Tagged areas include Links, URL Shorteners, QR Codes, Analytics, and Marketing.


  The Bitly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bitly''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 49 more developer resources.'
plans:
- name: Bitly Plans Pricing
  plan_count: 5
  slug: bitly-plans-pricing
- name: Bitly Price Estimates
  plan_count: 0
  slug: bitly-price-estimates
random_paper: 28
rate_limits:
- limit_count: 8
  name: Bitly Rate Limits
  slug: bitly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bitly API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 12
  slug: bitly-rules
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 64.6
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitly/bitly-2026-06-20T173312.png
security:
- kind: authentication
  name: Bitly Authentication
  slug: bitly-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Bitly Domain Security
  slug: bitly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bitly Vulnerability Disclosure
  slug: bitly-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bitly Trust Center
  slug: bitly-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
skill_count: 4
skills:
- name: bitly-create-and-measure-a-qr-code
  slug: bitly-create-and-measure-a-qr-code
  url: https://artifacts.apis.io/bitly/skills/bitly-create-and-measure-a-qr-code.md
- name: bitly-report-link-performance
  slug: bitly-report-link-performance
  url: https://artifacts.apis.io/bitly/skills/bitly-report-link-performance.md
- name: bitly-shorten-and-brand-a-link
  slug: bitly-shorten-and-brand-a-link
  url: https://artifacts.apis.io/bitly/skills/bitly-shorten-and-brand-a-link.md
- name: bitly-subscribe-to-engagement-events
  slug: bitly-subscribe-to-engagement-events
  url: https://artifacts.apis.io/bitly/skills/bitly-subscribe-to-engagement-events.md
slug: bitly
tags:
- Links
- URL Shorteners
- QR Codes
- Analytics
- Marketing
- Link Management
- Webhook
- Attribution
- Agents
- MCP
website: https://bitly.com
---
