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
    markdown_negotiation: true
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
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Litescrape Agentic Access
  operation_count: 23
  slug: litescrape-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP, protocol 2025-06-18) exposing ten search, maps, reviews and web-fetch tools backed by the Litescrape API; google_search, bing_search, duckduckgo_
  name: Litescrape MCP Server
  slug: litescrape-mcp-server
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Apple API from Litescrape — 2 operation(s) for apple.
  name: Litescrape Apple API
  phrasing_intents:
  - id: apple_maps_places
    intent: Resolve Apple Maps place IDs to results
    question: How do I turn Apple Maps place IDs into place results?
  - id: apple_maps_reviews
    intent: Get ratings and reviews for a place
    question: What ratings and reviews does Apple Maps show for a place?
  phrasing_ops: 2
  slug: litescrape-apple-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Bing API from Litescrape — 2 operation(s) for bing.
  name: Litescrape Bing API
  phrasing_intents:
  - id: bing_maps
    intent: Search Bing Maps places
    question: How do I find a restaurant on a map with Bing Maps?
  - id: bing_search
    intent: Search the web with Bing
    question: How do I get Bing web results with ads and answer boxes?
  phrasing_ops: 2
  slug: litescrape-bing-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Duckduckgo API from Litescrape — 2 operation(s) for duckduckgo.
  name: Litescrape Duckduckgo API
  phrasing_intents:
  - id: duckduckgo_maps
    intent: Search local places on a map
    question: Where are restaurants near a given latitude and longitude?
  - id: duckduckgo_search
    intent: Search the web with DuckDuckGo
    question: How do I get ranked web results for a keyword?
  phrasing_ops: 2
  slug: litescrape-duckduckgo-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Google API from Litescrape — 11 operation(s) for google.
  name: Litescrape Google API
  phrasing_intents:
  - id: google_ai_mode
    intent: Ask Google AI Mode a question
    question: Can I ask Google AI Mode a follow-up question with a previous token?
  - id: google_ai_overview
    intent: Get the AI Overview from a Google search
    question: Does Google show an AI Overview for a search query?
  - id: google_contributor_reviews
    intent: Get a Google Maps contributor's reviews
    question: How do I see the public review history of a Google Maps contributor?
  - id: google_maps
    intent: Search Google Maps places
    question: Can I search Google Maps for places near a location?
  - id: google_maps_photo_meta
    intent: Get the metadata of a Google Maps photo
    question: Who contributed a Google Maps photo and when was it taken?
  - id: google_maps_popular_times
    intent: Get live foot traffic for a place
    question: How busy is a place right now compared with its usual pattern?
  - id: google_maps_posts
    intent: Get a business's Google Maps posts
    question: How do I read the posts a business published on Google Maps?
  - id: google_reviews
    intent: Get Google Maps reviews for a place
    question: How do I read the reviews Google Maps has for a place?
  phrasing_ops: 11
  slug: litescrape-google-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Tripadvisor API from Litescrape — 3 operation(s) for tripadvisor.
  name: Litescrape Tripadvisor API
  phrasing_intents:
  - id: tripadvisor_place
    intent: Get details of one Tripadvisor place
    question: What is the rating and location of a specific Tripadvisor place?
  - id: tripadvisor_reviews
    intent: Get public reviews for a place
    question: What do guests say about a restaurant or hotel on Tripadvisor?
  - id: tripadvisor_search
    intent: Search Tripadvisor hotels, restaurants and attractions
    question: Which hotels and restaurants are near a location I'm visiting?
  phrasing_ops: 3
  slug: litescrape-tripadvisor-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Yelp API from Litescrape — 2 operation(s) for yelp.
  name: Litescrape Yelp API
  phrasing_intents:
  - id: yelp_reviews
    intent: Get reviews for a business
    question: What are the reviews for a business on Yelp?
  - id: yelp_search
    intent: Search for businesses on Yelp
    question: Which businesses are near a location on Yelp?
  phrasing_ops: 2
  slug: litescrape-yelp-api
- baseURL: https://api.litescrape.com
  baseurl_source: declared
  description: The Zeroclick API from Litescrape — 1 operation(s) for zeroclick.
  name: Litescrape Zeroclick API
  phrasing_intents:
  - id: sellerAgentQuote
    intent: Get a free API quote and purchase guide
    question: How do I get a price quote for an API before buying it?
  phrasing_ops: 1
  slug: litescrape-zeroclick-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/litescrape/capabilities/litescrape-capability-edges.yml
  title: Litescrape Business Capability Map
  type: CapabilityMap
  url: capabilities/litescrape-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/litescrape/agentic-access/litescrape-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litescrape-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/litescrape/rate-limits/litescrape-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/litescrape-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/litescrape/plans/litescrape-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/litescrape-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/litescrape/rules/litescrape-rules.yml
  title: ''
  type: Spectral
  url: rules/litescrape-rules.yml
- group: design
  href: https://artifacts.apis.io/litescrape/json-ld/litescrape-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/litescrape-context.jsonld
- group: design
  href: https://artifacts.apis.io/litescrape/vocabulary/litescrape-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/litescrape-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/litescrape/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/litescrape/data-model/litescrape-data-model.yml
  title: ''
  type: DataModel
  url: data-model/litescrape-data-model.yml
- group: operate
  href: https://artifacts.apis.io/litescrape/changelog/litescrape-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/litescrape-changelog.yml
- group: design
  href: https://artifacts.apis.io/litescrape/conventions/litescrape-conventions.yml
  title: ''
  type: Conventions
  url: conventions/litescrape-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/litescrape/litescrape-mcp-server/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/litescrape/security/litescrape-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/litescrape-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/litescrape/authentication/litescrape-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litescrape-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://litescrape.com/terms
- group: design
  href: https://artifacts.apis.io/litescrape/lifecycle/litescrape-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/litescrape-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/litescrape/errors/litescrape-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/litescrape-problem-types.yml
- group: design
  href: https://artifacts.apis.io/litescrape/conformance/litescrape-conformance.yml
  title: ''
  type: Conformance
  url: conformance/litescrape-conformance.yml
- group: other
  href: https://artifacts.apis.io/litescrape/overlays/litescrape-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/litescrape-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/litescrape/llms/litescrape-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/litescrape-llms.txt
- group: build
  href: https://artifacts.apis.io/litescrape/mcp/litescrape-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/litescrape-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/litescrape/mcp/litescrape-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/litescrape-mcp.yml
- group: agent
  href: https://artifacts.apis.io/litescrape/well-known/litescrape-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/litescrape-well-known.yml
- group: other
  href: https://artifacts.apis.io/litescrape/hosts/litescrape-hosts.yml
  title: ''
  type: Hosts
  url: hosts/litescrape-hosts.yml
- group: other
  href: https://artifacts.apis.io/litescrape/vendors/litescrape-vendors.yml
  title: ''
  type: Vendors
  url: vendors/litescrape-vendors.yml
- group: build
  href: https://artifacts.apis.io/litescrape/packages/litescrape-packages.yml
  title: ''
  type: SDKs
  url: packages/litescrape-packages.yml
- group: build
  href: https://artifacts.apis.io/litescrape/packages/litescrape-packages.yml
  title: ''
  type: Packages
  url: packages/litescrape-packages.yml
- group: auth
  href: https://artifacts.apis.io/litescrape/security/litescrape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litescrape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://litescrape.com
- group: docs
  title: ''
  type: Documentation
  url: https://litescrape.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://litescrape.com/docs/reference
- group: company
  title: ''
  type: Blog
  url: https://litescrape.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://litescrape.com/pricing
- group: other
  title: ''
  type: Playground
  url: https://litescrape.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://litescrape.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://litescrape.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/litescrape
- group: commercial
  href: https://artifacts.apis.io/litescrape/terms/litescrape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/litescrape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/litescrape/privacy/litescrape-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/litescrape-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/litescrape/deprecation/litescrape-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/litescrape-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/litescrape/eligibility/litescrape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/litescrape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/litescrape/ai-preferences/litescrape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/litescrape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/litescrape/data-license/litescrape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/litescrape-data-license.yml
created: '2026-10-07'
description: Litescrape is a search-results and web-data API from Litescrape LLC (Sheridan, Wyoming) that returns structured JSON from Google Search, Google AI Overview and AI Mode, Google Maps and reviews, Google Shopping, Bing, DuckDuckGo, Apple Maps, Yelp, Tripadvisor, Google Play and the Apple App Store, plus a browser-rendered Fetch and Screenshot API, billed at a flat $0.15 per 1,000 requests on prepaid credits with no subscription. It ships Python and TypeScript SDKs, an n8n node, a hosted MCP server at mcp.litescrape.com with a free keyless allowance, and a ZeroClick agent storefront at agents.litescrape.com that publishes its OpenAPI.
finops:
- has_sources: true
  method: derived
  name: Litescrape Finops
  primary_unit: ''
  service_category: ''
  slug: litescrape-finops
  template: true
image: https://litescrape.com/litescrape-og.png
jsonld:
- class_count: 1
  name: Litescrape Context
  property_count: 6
  slug: litescrape-context
layout: provider
mcp_servers:
- description: Official Litescrape MCP server. The hosted Streamable HTTP endpoint answered an unauthenticated initialize (serverInfo litescrape-mcp-server 0.3.0, protocolVersion 2025-06-18, capabilities.tools.listC
  name: Litescrape MCP Server
  slug: litescrape-mcp-server
modified: '2026-10-07'
name: Litescrape
nav: Providers
network: true
overview: 'Litescrape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Apple API, Bing API, Duckduckgo API, and 5 more. Tagged areas include Company, SERP, Web Scraping, Search, and Google Maps.


  The Litescrape catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Litescrape''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Litescrape Plans Pricing
  plan_count: 1
  slug: litescrape-plans-pricing
- name: Litescrape Price Estimates
  plan_count: 0
  slug: litescrape-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Litescrape Rate Limits
  slug: litescrape-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Litescrape API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: litescrape-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.22
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/litescrape/litescrape-2026-10-11T110526.png
security:
- kind: authentication
  name: Litescrape Authentication
  slug: litescrape-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Litescrape Domain Security
  slug: litescrape-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Litescrape Vulnerability Disclosure
  slug: litescrape-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: litescrape-ai-answers
  slug: litescrape-ai-answers
  url: https://artifacts.apis.io/litescrape/skills/litescrape-ai-answers.md
- name: litescrape-google-search
  slug: litescrape-google-search
  url: https://artifacts.apis.io/litescrape/skills/litescrape-google-search.md
- name: litescrape-maps-and-reviews
  slug: litescrape-maps-and-reviews
  url: https://artifacts.apis.io/litescrape/skills/litescrape-maps-and-reviews.md
slug: litescrape
tags:
- Company
- SERP
- Web Scraping
- Search
- Google Maps
- Reviews
- Web Data
- MCP
website: https://litescrape.com
---
