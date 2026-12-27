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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 6
  name: surfingdog-ai Agentic Access
  operation_count: 177
  slug: surfingdog-ai-agentic-access
  summary_line: 177 operations · 105 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  conformant_ops: 1
  description: 'Once a month, what AI agents can do at the websites checked: counts only, open data under CC BY 4.0 (credit "Surfing Dog census, surfingdog.ai, CC BY 4.0").'
  name: surfingdog-ai Census API
  phrasing_intents:
  - id: listCensusEditions
    intent: List the census editions
    question: What editions of the census have been published?
  - id: getCensusEdition
    intent: Get one census edition
    question: How many websites can an AI agent book, order from or pay on?
  phrasing_ops: 2
  slug: surfingdog-ai-census-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  conformant_ops: 4
  description: Finding businesses.
  name: surfingdog-ai Directory API
  phrasing_intents:
  - id: searchBusinesses
    intent: Search the business directory
    question: How do I find businesses in a town that are open now?
  - id: getBusiness
    intent: Get one business listing
    question: What doors does a business have and how has it been reported?
  - id: listCategories
    intent: List the directory categories
    question: What categories are used for businesses?
  - id: listAttributes
    intent: List the search attributes
    question: What attributes can I filter businesses by?
  - id: getPlaceCategory
    intent: Get one place category
    question: What does a place category's label and parent mean?
  - id: getStats
    intent: Get directory statistics
    question: How many businesses are in the directory?
  - id: getInstanceStatus
    intent: Check a registered inbox's status
    question: Is my inbox registered and verified?
  phrasing_ops: 7
  slug: surfingdog-ai-directory-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The integrations API from surfingdog-ai — 18 operation(s) for integrations.
  name: surfingdog-ai Integrations API
  phrasing_intents:
  - id: getV1OwnerWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints receive my events?
  - id: postV1OwnerWebhooks
    intent: Add a webhook endpoint
    question: How do I send events to my own endpoint instead of the inbox?
  - id: patchV1OwnerWebhooksById
    intent: Change a webhook endpoint
    question: Can I change the URL or events of an existing webhook?
  - id: deleteV1OwnerWebhooksById
    intent: Remove a webhook endpoint
    question: How do I stop events going to an endpoint?
  - id: getV1OwnerFeeds
    intent: List product feeds
    question: Which product feeds does my inbox import?
  - id: postV1OwnerFeeds
    intent: Connect a product feed
    question: How do I import prices from a feed like Google Merchant?
  - id: getV1OwnerFeedsById
    intent: Get one product feed
    question: What URL and currency does a specific feed use?
  - id: deleteV1OwnerFeedsById
    intent: Disconnect a product feed
    question: How do I stop importing a feed without deleting its products?
  phrasing_ops: 25
  slug: surfingdog-ai-integrations-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The keys API from surfingdog-ai — 3 operation(s) for keys.
  name: surfingdog-ai Keys API
  phrasing_intents:
  - id: getV1OwnerApiKeys
    intent: List the owner's API keys
    question: Which API keys does the owner have, and when were they last used?
  - id: postV1OwnerApiKeys
    intent: Create an integration API key
    question: How do I generate a new API key for an integration like Zapier?
  - id: deleteV1OwnerConnectedAppsById
    intent: Disconnect an AI app
    question: How do I disconnect an AI app from the inbox?
  - id: deleteV1OwnerApiKeysById
    intent: Revoke an API key
    question: How do I revoke an integration key immediately?
  phrasing_ops: 4
  slug: surfingdog-ai-keys-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The owner API from surfingdog-ai — 60 operation(s) for owner.
  name: surfingdog-ai Owner API
  phrasing_intents:
  - id: getV1OwnerItems
    intent: List items in the owner inbox
    question: What is in my owner inbox right now?
  - id: getV1OwnerItemsById
    intent: Get one item and its events
    question: Who caused each change to a particular item?
  - id: getV1OwnerSpam
    intent: View the spam filter settings
    question: What filters does the spam filter use?
  - id: putV1OwnerSpamFiltersByFilter
    intent: Turn a spam filter on or off
    question: Can I switch off the spam filter for a particular sender?
  - id: putV1OwnerSpamAi
    intent: Turn the AI spam check on or off
    question: Can I turn the AI spam check on for new senders?
  - id: postV1OwnerSpamFiltersByFilterStart
    intent: End a spam filter's learning week
    question: How do I end the learning week for a spam filter early?
  - id: postV1OwnerSpamListsDomains
    intent: Let everyone at a domain through
    question: Can I let every email from a company's domain go straight through?
  - id: deleteV1OwnerSpamLists
    intent: Remove a domain from a spam list
    question: Can I take a domain off the Let Through list?
  phrasing_ops: 67
  slug: surfingdog-ai-owner-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  description: 'For a business''s owner and its AI: whether agents find its inbox from its domain.'
  name: surfingdog-ai Owners API
  phrasing_intents:
  - id: checkDiscovery
    intent: Check whether an agent can find a business's inbox
    question: Can an agent find my business's inbox from its domain?
  phrasing_ops: 1
  slug: surfingdog-ai-owners-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  description: Finding the products businesses list from their own inboxes, and who offers each barcode.
  name: surfingdog-ai Products API
  phrasing_intents:
  - id: searchProducts
    intent: Search the products directory
    question: Can I search the products directory by keyword or barcode?
  - id: getOffers
    intent: List every business offering one barcode
    question: Which businesses offer a particular barcode at the lowest price?
  phrasing_ops: 2
  slug: surfingdog-ai-products-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The public API from surfingdog-ai — 29 operation(s) for public.
  name: surfingdog-ai Public API
  phrasing_intents:
  - id: getV1Business
    intent: Get the business profile
    question: What is the business profile for this inbox?
  - id: getV1Services
    intent: List services with prices and durations
    question: Which services does the business offer and how long do they take?
  - id: getV1Products
    intent: Search the product catalogue
    question: What products does the business sell?
  - id: getV1CatalogueChanges
    intent: Get signed product catalogue changes
    question: What products changed in the business's catalogue since my last sync?
  - id: getV1CatalogueItems
    intent: Get products for a network feed
    question: What does the network feed show for my products?
  - id: getV1Availability
    intent: Find free slots for a service
    question: When are free slots available for a service?
  - id: postV1Quotes
    intent: Request a quote for a job
    question: How do I ask for a quote on a job?
  - id: postV1Bookings
    intent: Request a site visit booking for a project
    question: Can I submit a site visit request for a job with photos attached?
  phrasing_ops: 29
  slug: surfingdog-ai-public-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  description: 'How a business''s doors went, as agents say: private to the business.'
  name: surfingdog-ai Reports API
  phrasing_intents:
  - id: reportDoors
    intent: Report how a business's door went
    question: How does an agent report whether a business's inbox, MCP or API worked?
  - id: getReporter
    intent: Check my door reporting credit
    question: How many door reporting points have I earned?
  phrasing_ops: 2
  slug: surfingdog-ai-reports-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  conformant_ops: 1
  description: How the directory is ordered.
  name: surfingdog-ai Rules API
  phrasing_intents:
  - id: getRules
    intent: Read the directory ranking rules
    question: What rules decide the order of businesses in the directory?
  phrasing_ops: 1
  slug: surfingdog-ai-rules-api
- baseURL: https://network.surfingdog.ai
  baseurl_source: declared
  conformant_ops: 2
  description: 'The agentic score: how far an agent can go with a business, by published rules.'
  name: surfingdog-ai Score API
  phrasing_intents:
  - id: getScoreRules
    intent: Read the agentic score rules
    question: How does an AI agent decide whether it can book, order or sign up at a business?
  - id: getLeaderboard
    intent: Find agent-ready businesses
    question: Which businesses let an AI agent book or order first?
  - id: getCheckResult
    intent: Check a business's agentic score
    question: Can an AI agent book, order or message at a business?
  phrasing_ops: 3
  slug: surfingdog-ai-score-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The setup API from surfingdog-ai — 18 operation(s) for setup.
  name: surfingdog-ai Setup API
  phrasing_intents:
  - id: getV1OwnerProfile
    intent: Get my business profile
    question: What is my business's name, domain and timezone?
  - id: putV1OwnerProfile
    intent: Update my business profile
    question: How do I change my business's timezone or currency?
  - id: getV1OwnerServices
    intent: List my bookable services
    question: Which services can customers book?
  - id: postV1OwnerServices
    intent: Add a bookable service
    question: How do I add a new service customers can book?
  - id: patchV1OwnerServicesById
    intent: Change a service
    question: How do I change the duration or buffer of a service?
  - id: deleteV1OwnerServicesById
    intent: Archive a service
    question: How do I archive a service?
  - id: getV1OwnerProducts
    intent: List my products
    question: What products do I sell?
  - id: postV1OwnerProducts
    intent: Add a product
    question: How do I add a new product for sale?
  phrasing_ops: 27
  slug: surfingdog-ai-setup-api
- baseURL: https://inbox.surfingdog.ai
  baseurl_source: declared
  description: The stays API from surfingdog-ai — 7 operation(s) for stays.
  name: surfingdog-ai Stays API
  phrasing_intents:
  - id: getV1Property
    intent: Get the place to stay
    question: What is the place to stay?
  - id: getV1StaysAvailability
    intent: Check room availability
    question: Is there a room free for my dates?
  - id: postV1StaysQuotes
    intent: Price a stay
    question: How much would a stay cost?
  - id: postV1Stays
    intent: Request a stay
    question: How do I request a stay at a property?
  - id: postV1StaysHolds
    intent: Hold an instant room
    question: Can I hold an instant room before booking?
  - id: postV1StaysBook
    intent: Book a held stay
    question: How do I book a stay I already held?
  - id: postV1StaysByIdChange
    intent: Change a confirmed stay
    question: Can I change the dates of a confirmed stay?
  phrasing_ops: 7
  slug: surfingdog-ai-stays-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/surfingdog-ai/capabilities/surfingdog-ai-capability-edges.yml
  title: surfingdog-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/surfingdog-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/surfingdog-ai/agentic-access/surfingdog-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surfingdog-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/surfingdog-ai/rate-limits/surfingdog-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/surfingdog-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/rules/surfingdog-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/surfingdog-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/json-ld/surfingdog-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/surfingdog-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/vocabulary/surfingdog-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/surfingdog-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/surfingdog-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/data-model/surfingdog-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/surfingdog-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/conventions/surfingdog-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/surfingdog-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/conventions/surfingdog-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/surfingdog-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/security/surfingdog-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/surfingdog-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/authentication/surfingdog-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surfingdog-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/scopes/surfingdog-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/surfingdog-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/errors/surfingdog-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surfingdog-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surfingdog-ai/conformance/surfingdog-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surfingdog-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/surfingdog-ai/llms/surfingdog-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surfingdog-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/surfingdog-ai/a2a/surfingdog-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/surfingdog-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/surfingdog-ai/mcp/surfingdog-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/surfingdog-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/surfingdog-ai/mcp/surfingdog-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surfingdog-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/well-known/surfingdog-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surfingdog-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/well-known/surfingdog-ai-inbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surfingdog-ai-inbox-security.txt
- group: agent
  href: https://artifacts.apis.io/surfingdog-ai/well-known/surfingdog-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surfingdog-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/surfingdog-ai/hosts/surfingdog-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surfingdog-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/surfingdog-ai/vendors/surfingdog-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surfingdog-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/surfingdog-ai/packages/surfingdog-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/surfingdog-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/surfingdog-ai/packages/surfingdog-ai-packages.yml
  title: ''
  type: Packages
  url: packages/surfingdog-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://surfingdog.ai/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://surfingdog.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://surfingdog.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://surfingdog.ai/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.surfingdog.ai/signin
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/security/surfingdog-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surfingdog-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surfingdog-ai/security/surfingdog-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surfingdog-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surfingdog.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://surfingdog.ai/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://surfingdog.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://surfingdog.ai/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://surfingdog.ai/docs/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://surfingdog.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/surfingdogai
- group: commercial
  href: https://artifacts.apis.io/surfingdog-ai/terms/surfingdog-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/surfingdog-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/surfingdog-ai/privacy/surfingdog-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/surfingdog-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/surfingdog-ai/ai-preferences/surfingdog-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/surfingdog-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/surfingdog-ai/data-license/surfingdog-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/surfingdog-ai-data-license.yml
created: '2026-10-30'
description: Surfing Dog AI provides an open-source, self‑hostable inbox that enables AI agents to interact with businesses through REST, MCP, and email. It tracks and lists agent‑ready businesses, offering searchable directories, trust networks, and integration capabilities for calendars, payments, and property systems. The platform powers a network where agents can discover, book, and communicate with businesses, while owners can manage items, rules, and AI‑driven workflows. Documentation, API reference, and quick‑start guides are publicly available, and the service runs on Cloudflare Workers and Node, exposing a public OpenAPI spec at https://inbox.surfingdog.ai/openapi.json.
image: https://surfingdog.ai/favicon.svg
json_schemas:
- name: DoorHistory
  property_count: 2
  slug: surfingdog-ai-door-history
- name: Listing
  property_count: 46
  slug: surfingdog-ai-listing
- name: OfferPage
  property_count: 6
  slug: surfingdog-ai-offer-page
- name: PayWith
  property_count: 5
  slug: surfingdog-ai-pay-with
- name: ProductPage
  property_count: 5
  slug: surfingdog-ai-product-page
- name: ReadAllowance
  property_count: 4
  slug: surfingdog-ai-read-allowance
- name: __schema0
  property_count: 0
  slug: surfingdog-ai-schema0
jsonld:
- class_count: 18
  name: Surfingdog Ai Context
  property_count: 118
  slug: surfingdog-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at surfingdog.ai.
  name: surfingdog-ai MCP Server
  slug: surfingdog-ai-mcp-yml
modified: '2026-10-30'
name: surfingdog-ai
nav: Providers
network: true
overview: 'surfingdog-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Census API, Directory API, Integrations API, and 10 more. Tagged areas include Company, Artificial Intelligence, Directory, and Inbox.


  The surfingdog-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  surfingdog-ai''s developer surface includes authentication, support, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: surfingdog-ai Plans Pricing
  plan_count: 0
  slug: surfingdog-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: surfingdog-ai Rate Limits
  slug: surfingdog-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: surfingdog-ai API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 3
  slug: surfingdog-ai-rules
scopes:
- name: surfingdog-ai Scopes
  scope_count: 12
  slug: surfingdog-ai-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 69.1
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 53.8
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/surfingdog-ai/surfingdog-ai-2026-11-03T144111.png
security:
- kind: authentication
  name: surfingdog-ai Authentication
  slug: surfingdog-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: surfingdog-ai Domain Security
  slug: surfingdog-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: surfingdog-ai Vulnerability Disclosure
  slug: surfingdog-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-businesses
  slug: surfingdog-ai-search_businesses
  url: https://artifacts.apis.io/surfingdog-ai/skills/surfingdog-ai-search_businesses.md
slug: surfingdog-ai
tags:
- Company
- Artificial Intelligence
- Directory
- Inbox
website: https://surfingdog.ai/
---
