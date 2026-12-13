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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: AssetFare Agentic Access
  operation_count: 87
  slug: assetfare-agentic-access
  summary_line: 87 operations · 31 acting
api_count: 6
apis:
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  conformant_ops: 0
  description: 'Reads the live v2 capability document: chains, asset endpoints, active and inactive directed routes, fee policy, amount policy and execution availability.'
  name: AssetFare Capabilities API
  phrasing_intents:
  - id: getMultichainCapabilities
    intent: List multichain capabilities and prepare availability
    question: Which multichain routes are implemented and can I prepare assets on them?
  phrasing_ops: 1
  slug: assetfare-capabilities-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  description: Returns a validated, bounded unsigned action bundle for a quote the caller has explicitly approved; the caller signs and submits.
  name: AssetFare Prepare API
  phrasing_intents:
  - id: prepareMultichainAction
    intent: Prepare a multichain action bundle
    question: How do I get a validated unsigned action bundle for a cross-chain transfer?
  phrasing_ops: 1
  slug: assetfare-prepare-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  description: Quotes a live route with expected and minimum receive, total token-path cost, provider fees, ETA and the ordered direct-protocol provider path.
  name: AssetFare Quote API
  phrasing_intents:
  - id: getQuote
    intent: Get a fee-inclusive route quote
    question: How much will it cost to send US dollars from one chain to another?
  - id: quoteMultichainRoute
    intent: Quote a live multichain route
    question: Can I see the expected receive and ETA for a cross-chain transfer?
  phrasing_ops: 2
  slug: assetfare-quote-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  description: 'Quote-bound, idempotent, receipt-driven sessions for multistep routes: create, read, observe source and output receipts, and refresh an expired unsubmitted action.'
  name: AssetFare Session API
  phrasing_intents:
  - id: createSession
    intent: Lock a quote into a session
    question: How do I lock a quote into a session so I can move assets?
  - id: getSession
    intent: Read a session's state
    question: Is my session still running?
  - id: getNextAction
    intent: Read the next unsigned action or blocker
    question: What action do I need to sign next?
  - id: observeCctp
    intent: Read a Circle attestation after a burn
    question: How do I get the forwarded mint after a burn?
  - id: observeDestination
    intent: Verify a destination receipt
    question: Did my destination transaction go through?
  - id: prepareCctpAction
    intent: Prepare the CCTP burn action
    question: How do I prepare the unsigned CCTP burn?
  - id: prepareDestinationAction
    intent: Prepare the destination action
    question: What does the destination action include?
  - id: prepareSourceAction
    intent: Prepare the Solana source action
    question: How do I prepare the unsigned Solana action?
  phrasing_ops: 16
  slug: assetfare-session-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Reads route and provider health without creating a quote.
  name: AssetFare Status API
  phrasing_intents:
  - id: getStatus
    intent: Read public operational status
    question: Is the service up right now?
  - id: getMultichainStatus
    intent: Check route health without quoting
    question: Are the cross-chain routes healthy right now?
  phrasing_ops: 2
  slug: assetfare-status-api
- description: The earlier v1 route API (wallet auth, quote, session and status), still served for compatibility and listed in the provider's API catalog as a legacy anchor beside v2.
  name: AssetFare Legacy v1 Compatibility API
  slug: assetfare-legacy-v1-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  description: The Auth API from AssetFare — 2 operation(s) for auth.
  name: AssetFare Auth API
  phrasing_intents:
  - id: createWalletChallenge
    intent: Get a self-service auth challenge for a wallet
    question: How do I get a message my wallet can sign to log in?
  - id: verifyWalletSignature
    intent: Log in with a signed wallet challenge
    question: How do I exchange a signed challenge for a session token?
  phrasing_ops: 2
  slug: assetfare-auth-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  description: The Route Selection API from AssetFare — 2 operation(s) for route selection.
  name: AssetFare Route Selection API
  phrasing_intents:
  - id: selectRouteCandidates
    intent: Find the best swap routes for an amount
    question: What are the fastest and cheapest routes to swap USDC from one chain to another?
  - id: selectQuotedRouteCandidate
    intent: Use a previously quoted route
    question: Can I reuse a route quote I already fetched instead of re-quoting?
  phrasing_ops: 2
  slug: assetfare-route-selection-api
- baseURL: https://api.assetfare.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from AssetFare — 1 operation(s) for .well known.
  name: AssetFare .well Known API
  phrasing_intents:
  - id: getSignedManifest
    intent: Read the AssetFare verification manifest
    question: Where is the AssetFare verification manifest?
  phrasing_ops: 1
  slug: assetfare-well-known-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The App Store API from AssetFare — 16 operation(s) for app store.
  name: AssetFare App Store API
  phrasing_intents:
  - id: get_app_details_ios_apps__id__get
    intent: Get an App Store app listing by ID
    question: How do I pull the full App Store listing for one app by its ID?
  - id: get_app_search_ios_apps_get
    intent: Search App Store apps by keyword
    question: How do I search App Store apps for a keyword like 'photo editor'?
  - id: get_reviews_ios_apps__id__reviews_get
    intent: Get user reviews for an App Store app
    question: How do I read the user reviews for an App Store app?
  - id: get_filter_search_ios_apps_query_post
    intent: Filter and sort App Store apps with structured criteria
    question: How do I find App Store apps that make over a million dollars a month?
  - id: get_similar_ios_apps_similar_post
    intent: Find apps similar to a given app
    question: How do I find apps that App Store lists as similar to a given app?
  - id: get_summary_ios_apps_summary_post
    intent: Summarize App Store apps matching a filter
    question: How do I get total revenue and downloads for all App Store apps matching a filter?
  - id: get_recrawl_ios_apps__id__recrawl_get
    intent: Queue a fresh crawl of an App Store app
    question: How do I force a fresh crawl of an App Store app listing?
  - id: get_apps_estimates_ios_estimates_get
    intent: Get App Store revenue and download estimates
    question: How do I get App Store revenue and download estimates for a list of apps?
  phrasing_ops: 16
  slug: assetfare-app-store-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Events API from AssetFare — 1 operation(s) for events.
  name: AssetFare Events API
  phrasing_intents:
  - id: get_events_play_liveops_get
    intent: Get Google Play LiveOps events for an app
    question: What sales, tournaments and new content does Google Play show for my app in a country?
  phrasing_ops: 1
  slug: assetfare-events-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Google Play API from AssetFare — 19 operation(s) for google play.
  name: AssetFare Google Play API
  phrasing_intents:
  - id: get_app_search_play_apps_get
    intent: Search Google Play apps by keyword
    question: How do I find Google Play apps by name or keyword?
  - id: get_reviews_play_apps__id__reviews_get
    intent: Get user reviews for a Play app
    question: What do users say about a particular Google Play app?
  - id: get_recrawl_play_apps__id__recrawl_get
    intent: Queue a fresh crawl of a Play app
    question: How do I force a fresh crawl of a Google Play app listing?
  - id: get_listing_play_apps__id__listing_get
    intent: Get a Play app's store listing
    question: What does a Google Play app's title, description and screenshots look like?
  - id: get_filter_search_play_apps_query_post
    intent: Filter and sort Google Play apps
    question: How do I find Google Play apps with a revenue or download filter?
  - id: get_similar_play_apps_similar_post
    intent: Find apps Google Play lists as similar
    question: Which apps does Google Play suggest as similar to a given app?
  - id: get_summary_play_apps_summary_post
    intent: Summarize Google Play apps matching a filter
    question: How many Google Play apps match a given filter?
  - id: get_app_details_play_apps__id__get
    intent: Get a Google Play app listing
    question: How do I get the full Google Play listing for an app from its bundle ID?
  phrasing_ops: 19
  slug: assetfare-google-play-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Jobs API from AssetFare — 1 operation(s) for jobs.
  name: AssetFare Jobs API
  phrasing_intents:
  - id: get_search_jobs_search_get
    intent: List keyword crawl jobs
    question: Which keyword crawl jobs have I submitted?
  - id: create_search_jobs_search_post
    intent: Submit a keyword crawl job
    question: How do I crawl the app store for a keyword?
  phrasing_ops: 2
  slug: assetfare-jobs-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Search Filter v.2 API from AssetFare, for search filter v.2.
  name: AssetFare Search Filter v.2 API
  slug: assetfare-search-filter-v-2-api
- baseURL: https://api.appstorespy.com/v1
  baseurl_source: declared
  description: The Suggestions API from AssetFare, for suggestions.
  name: AssetFare Suggestions API
  slug: assetfare-suggestions-api
arazzos:
- description: Verify AssetFare and obtain a fresh Solana SOL to Base or Arbitrum ETH quote.
  name: AssetFare read-only route evaluation
  slug: assetfare-route-evaluation-arazzo
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/assetfare/capabilities/assetfare-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/assetfare-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/assetfare/plans/assetfare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assetfare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/assetfare/rate-limits/assetfare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assetfare-rate-limits.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.assetfare.dev/mcp
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/assetfare/assetfare-mcp/blob/main/skills/assetfare-route/SKILL.md
- group: other
  href: https://artifacts.apis.io/assetfare/overlays/assetfare-agent-native-route-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/assetfare-agent-native-route-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/assetfare/security/assetfare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assetfare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assetfare/security/assetfare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/assetfare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/assetfare/authentication/assetfare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assetfare-authentication.yml
- group: agent
  href: https://artifacts.apis.io/assetfare/well-known/assetfare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assetfare-well-known.yml
- group: auth
  href: https://artifacts.apis.io/assetfare/well-known/assetfare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/assetfare-security.txt
- group: auth
  href: https://artifacts.apis.io/assetfare/well-known/assetfare-security.txt
  title: ''
  type: Security
  url: well-known/assetfare-security.txt
- group: agent
  href: https://artifacts.apis.io/assetfare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/assetfare/mcp/assetfare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/assetfare-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://assetfare.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://assetfare.dev/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assetfare.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assetfare.dev/privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/assetfare/assetfare-mcp
- group: company
  title: ''
  type: Website
  url: https://assetfare.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://assetfare.dev/pilot/
- group: docs
  title: ''
  type: Documentation
  url: https://assetfare.dev/llms-full.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://assetfare.dev/llms.txt
- group: agent
  title: ''
  type: LLMsFullTxt
  url: https://assetfare.dev/llms-full.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://assetfare.dev/pricing.json
- group: other
  title: ''
  type: APICatalog
  url: https://api.assetfare.dev/.well-known/api-catalog
- group: other
  title: ''
  type: APICatalog
  url: https://assetfare.dev/.well-known/api-catalog
- group: other
  title: ''
  type: APIsJSON
  url: https://assetfare.dev/apis.json
- group: other
  title: ''
  type: AgentCard
  url: https://api.assetfare.dev/.well-known/agent-card.json
- group: other
  title: ''
  type: ARD
  url: https://assetfare.dev/.well-known/ard.json
- group: build
  title: ''
  type: PluginManifest
  url: https://assetfare.dev/.well-known/ai-plugin.json
- group: other
  title: ''
  type: X-ProviderManifest
  url: https://api.assetfare.dev/.well-known/assetfare-manifest.json
- group: operate
  title: ''
  type: StatusPage
  url: https://api.assetfare.dev/v2/status
- group: design
  title: ''
  type: Arazzo
  url: https://assetfare.dev/arazzo.yaml
- group: build
  title: ''
  type: Package
  url: https://www.npmjs.com/package/assetfare-mcp
- group: commercial
  href: https://artifacts.apis.io/assetfare/terms/assetfare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assetfare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assetfare/privacy/assetfare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assetfare-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/assetfare/ai-preferences/assetfare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assetfare-ai-preferences.yml
created: '2026-09-14'
description: A non-custodial routing API for AI agents that returns fee-inclusive cross-chain and same-chain quotes and bounded unsigned actions; the caller's own wallet verifies, signs and submits every transaction, and AssetFare never holds keys, signs or submits. Its live v2 capabilities document (checked 2026-11-09) lists 18 chains, 23 asset endpoints and 65 directed routes, all 65 execution-ready and 65 prepare-ready, with 0 temporarily unavailable, with a USD 1 minimum, no business maximum and an exact 1 bp service fee on top of provider and network fees. The v2 REST contract covers capabilities, quote, prepare, a receipt-driven session lifecycle and status; the same surface is offered over MCP and A2A, and a legacy v1 compatibility API remains live.
finops:
- has_sources: true
  method: derived
  name: AssetFare Finops
  primary_unit: eligible successful atomic action, on fee basis
  service_category: ''
  slug: assetfare-finops
  template: false
json_schemas:
- name: Event
  property_count: 13
  slug: assetfare-event
- name: IosApp
  property_count: 50
  slug: assetfare-ios-app
- name: IosAppSearchBody
  property_count: 7
  slug: assetfare-ios-app-search-body
- name: IosDev
  property_count: 18
  slug: assetfare-ios-dev
- name: IosDevSearchBody
  property_count: 5
  slug: assetfare-ios-dev-search-body
- name: IosReview
  property_count: 8
  slug: assetfare-ios-review
- name: IosSimilarSearchBody
  property_count: 9
  slug: assetfare-ios-similar-search-body
- name: PlayApp
  property_count: 57
  slug: assetfare-play-app
- name: PlayAppSearchBody
  property_count: 7
  slug: assetfare-play-app-search-body
- name: PlayDev
  property_count: 24
  slug: assetfare-play-dev
- name: PlayListing
  property_count: 15
  slug: assetfare-play-listing
- name: PlayReview
  property_count: 12
  slug: assetfare-play-review
- name: SearchCreate
  property_count: 8
  slug: assetfare-search-create
- name: SearchResult
  property_count: 11
  slug: assetfare-search-result
- name: SessionResponse
  property_count: 9
  slug: assetfare-session-response
- name: SimilarSearchBody
  property_count: 9
  slug: assetfare-similar-search-body
- name: UnsignedActionBundle
  property_count: 10
  slug: assetfare-unsigned-action-bundle
jsonld:
- class_count: 7
  name: Assetfare Context
  property_count: 74
  slug: assetfare-context
layout: provider
mcp_servers:
- description: ''
  name: AssetFare MCP Server
  slug: mcp
modified: '2026-10-03'
name: AssetFare
nav: Providers
network: true
overview: 'AssetFare publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Capabilities API, Prepare API, Quote API, and 12 more. Tagged areas include AI Agents, Asset Transfer, Bridge, Cross-Chain, and Non-custodial.


  The AssetFare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AssetFare''s developer surface includes authentication, pricing, getting-started guide, documentation, and 34 more developer resources.'
plans:
- name: AssetFare Plans Pricing
  plan_count: 2
  slug: assetfare-plans-pricing
- name: AssetFare Price Estimates
  plan_count: 0
  slug: assetfare-price-estimates
random_paper: 6
rate_limits:
- limit_count: 6
  name: AssetFare Rate Limits
  slug: assetfare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AssetFare API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 8
  slug: assetfare-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.54
  coverage:
    artifact_dirs: 43
    catalog_earned: 85.5
    catalog_earned_first_party: 20.0
    catalog_gap: 29.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 70.8
    developer_ergonomics: 48.8
    discoverability: 93.3
    operational_transparency: 57.1
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 28.6
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assetfare/assetfare-2026-10-11T100552.png
security:
- kind: authentication
  name: AssetFare Authentication
  slug: assetfare-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AssetFare Domain Security
  slug: assetfare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AssetFare Vulnerability Disclosure
  slug: assetfare-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: assetfare-route
  slug: assetfare-route
- name: quote-cross-chain-route
  slug: quote-cross-chain-route
slug: assetfare
tags:
- AI Agents
- Asset Transfer
- Bridge
- Cross-Chain
- Non-custodial
- Cryptocurrency
- Solana
- Base
- Arbitrum
- Robinhood Chain
- Optimism
- Ethereum
- OpenAPI
- MCP
- Agent Skills
website: https://assetfare.dev/
---
