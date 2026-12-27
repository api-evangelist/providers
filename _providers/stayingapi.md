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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: StayingAPI Agentic Access
  operation_count: 9
  slug: stayingapi-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: 'Hosted MCP server (Streamable HTTP, OAuth 2.1/PKCE) exposing 7 read-only tools mapping 1:1 to the REST endpoints: search_stays, check_availability, get_listing, get_price, compare_prices, get_reviews,'
  name: StayingAPI MCP Server
  slug: stayingapi-mcp-server
- description: Published portable SKILL.md agent skill in the stayingapi/travel-skills GitHub repo, referenced from the SDK docs, plus n8n workflow recipes.
  name: StayingAPI Agent Skills
  slug: stayingapi-agent-skills
- baseURL: https://api.stayingapi.com/v1
  baseurl_source: declared
  description: Account, plan and credit balance
  name: StayingAPI Account API
  phrasing_intents:
  - id: account
    intent: Check my plan, credits and rate limit
    question: How many credits do I have left on my key?
  phrasing_ops: 1
  slug: stayingapi-account-api
- baseURL: https://api.stayingapi.com/v1
  baseurl_source: declared
  description: Accommodation data endpoints
  name: StayingAPI Data API
  phrasing_intents:
  - id: searchGet
    intent: Search properties across booking platforms
    question: How do I find hotels in Paris across Booking.com, Airbnb and Vrbo?
  - id: searchPost
    intent: Search properties with a JSON body
    question: Can I send a property search in a JSON body instead of query parameters?
  - id: availability
    intent: Check nightly availability for a listing
    question: Is a listing available for my dates?
  - id: listing
    intent: Get a normalized listing
    question: What does a normalized listing include for a booking.com property?
  - id: price
    intent: Get a live price for a listing
    question: What is the live price of a booking.com listing for my dates?
  - id: priceCompare
    intent: Compare prices across booking platforms
    question: Which platform offers the cheapest price for my dates?
  - id: reviews
    intent: Get reviews for a listing
    question: What do guests say about a listing?
  phrasing_ops: 7
  slug: stayingapi-data-api
- baseURL: https://api.stayingapi.com/v1
  baseurl_source: declared
  description: Async job polling
  name: StayingAPI Jobs API
  phrasing_intents:
  - id: pollJob
    intent: Check an async job's status
    question: Has my async job finished?
  phrasing_ops: 1
  slug: stayingapi-jobs-api
arazzos:
- description: Confirm a listing is bookable for a date window, then get a real quote and its reviews.
  name: StayingAPI — check availability, then price the stay
  slug: stayingapi-availability-then-price
- description: Find a property, compare its price across OTAs, and read the cheapest offer.
  name: StayingAPI — cross-OTA price comparison
  slug: stayingapi-cross-ota-price-comparison
artifact_total: 34
collections:
- collection_type: open
  name: Staying Account API
  slug: open-stayingapi-account-api
- collection_type: open
  name: Staying Data API
  slug: open-stayingapi-data-api
- collection_type: open
  name: Staying Jobs API
  slug: open-stayingapi-jobs-api
common:
- group: other
  href: https://artifacts.apis.io/stayingapi/capabilities/stayingapi-capability-edges.yml
  title: StayingAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/stayingapi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.stayingapi.com/
- group: auth
  href: https://artifacts.apis.io/stayingapi/security/stayingapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stayingapi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stayingapi/agentic-access/stayingapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stayingapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stayingapi/authentication/stayingapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stayingapi-authentication.yml
- group: docs
  href: https://artifacts.apis.io/stayingapi/openapi/_original/stayingapi-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/stayingapi-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/stayingapi/llms/stayingapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stayingapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/stayingapi/well-known/stayingapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stayingapi-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://stayingapi.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/stayingapi/mcp/stayingapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stayingapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/stayingapi/mcp/stayingapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stayingapi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stayingapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/stayingapi/packages/stayingapi-packages.yml
  title: ''
  type: Packages
  url: packages/stayingapi-packages.yml
- group: build
  href: https://artifacts.apis.io/stayingapi/packages/stayingapi-packages.yml
  title: ''
  type: SDKs
  url: packages/stayingapi-packages.yml
- group: auth
  href: https://artifacts.apis.io/stayingapi/scopes/stayingapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stayingapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/conventions/stayingapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stayingapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/errors/stayingapi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stayingapi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/lifecycle/stayingapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stayingapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stayingapi.com
- group: operate
  title: ''
  type: Deprecation
  url: https://stayingapi.com/docs/stability
- group: operate
  href: https://artifacts.apis.io/stayingapi/changelog/stayingapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stayingapi-changelog.yml
- group: operate
  title: Public changelog
  type: ChangeLog
  url: https://stayingapi.com/changelog
- group: start
  href: https://artifacts.apis.io/stayingapi/sandbox/stayingapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stayingapi-sandbox.yml
- group: start
  title: Try-It console
  type: Console
  url: https://stayingapi.com/docs/try-it
- group: design
  href: https://artifacts.apis.io/stayingapi/conformance/stayingapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stayingapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/data-model/stayingapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stayingapi-data-model.yml
- group: other
  href: https://artifacts.apis.io/stayingapi/overlays/stayingapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stayingapi-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/stayingapi/rate-limits/stayingapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stayingapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stayingapi/plans/stayingapi-plans.yml
  title: ''
  type: Plans
  url: plans/stayingapi-plans.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/arazzo/stayingapi-cross-ota-price-comparison.yml
  title: Cross-OTA price comparison
  type: Arazzo
  url: arazzo/stayingapi-cross-ota-price-comparison.yml
- group: design
  href: https://artifacts.apis.io/stayingapi/arazzo/stayingapi-availability-then-price.yml
  title: Check availability, then price the stay
  type: Arazzo
  url: arazzo/stayingapi-availability-then-price.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stayingapi.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://stayingapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stayingapi.com/docs/endpoints/search
- group: start
  title: ''
  type: GettingStarted
  url: https://stayingapi.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://stayingapi.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stayingapi
- group: commercial
  title: ''
  type: Pricing
  url: https://stayingapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://stayingapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://stayingapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stayingapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stayingapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/stayingapi/terms/stayingapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stayingapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stayingapi/privacy/stayingapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stayingapi-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/stayingapi/deprecation/stayingapi-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/stayingapi-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/stayingapi/eligibility/stayingapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stayingapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/stayingapi/data-license/stayingapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stayingapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stayingapi/airbnb-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stayingapi/vrbo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stayingapi/google-hotels-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stayingapi/booking-com-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stayingapi/hotel-vacation-rental-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.stayingapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://stayingapi.com/.well-known/agent-skills/index.json
created: '2026-08-03'
description: Unified accommodation-data API returning live search, availability, price, cross-OTA price comparison, and normalized reviews across Airbnb, Booking.com, Vrbo, and Google Hotels via a single normalized JSON schema, so one integration covers four platforms. Delivered over a nine-operation REST API, a hosted MCP server with seven read-only tools, and a typed TypeScript SDK, all drawing on one shared credit balance. Live calls are asynchronous — a scrape returns HTTP 202 with a jobId to poll — while a deterministic stay_test_ sandbox answers synchronously at zero credits. Failed, empty and blocked calls are never billed. Launched July 2026 with a published stability policy, a locked 35-code error catalog, an llms.txt, an RFC 9727 api-catalog and fourteen installable agent skills.
finops:
- has_sources: true
  method: derived
  name: StayingAPI Finops
  primary_unit: credits
  service_category: ''
  slug: stayingapi-finops
  template: false
image: https://stayingapi.com/icon.svg
layout: provider
mcp_servers:
- description: StayingAPI operates a first-party hosted MCP server over Streamable HTTP, authenticated with OAuth 2.1 + PKCE (S256) and dynamic client registration, drawing on the same account and the same single cr
  name: StayingAPI
  slug: stayingapi
modified: '2026-08-09'
name: StayingAPI
nav: Providers
network: true
overview: 'StayingAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Data API, Jobs API, and 2 more. Tagged areas include Travel, Hospitality, Accommodation Data, Hotel API, and Vacation Rentals.


  The StayingAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  StayingAPI''s developer surface includes authentication, changelog, sandbox, developer console, documentation, API reference, getting-started guide, and 47 more developer resources.'
plans:
- name: StayingAPI Plans
  plan_count: 8
  slug: stayingapi-plans
- name: StayingAPI Price Estimates
  plan_count: 0
  slug: stayingapi-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: StayingAPI Rate Limits
  slug: stayingapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: StayingAPI API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 2
  slug: stayingapi-rules
scopes:
- name: StayingAPI Scopes
  scope_count: 1
  slug: stayingapi-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 68.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.75
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 74.4
    discoverability: 85.0
    operational_transparency: 78.6
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/stayingapi/stayingapi-2026-08-17T080426.png
security:
- kind: authentication
  name: StayingAPI Authentication
  slug: stayingapi-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: StayingAPI Domain Security
  slug: stayingapi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 14
skills:
- name: stayingapi-availability-alert
  slug: stayingapi-availability-alert
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-availability-alert.md
- name: stayingapi-cheapest-link-resolver
  slug: stayingapi-cheapest-link-resolver
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-cheapest-link-resolver.md
- name: stayingapi-comp-set-benchmark
  slug: stayingapi-comp-set-benchmark
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-comp-set-benchmark.md
- name: stayingapi-cross-ota-price-comparison
  slug: stayingapi-cross-ota-price-comparison
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-cross-ota-price-comparison.md
- name: stayingapi-event-radar
  slug: stayingapi-event-radar
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-event-radar.md
- name: stayingapi-mcp-agent-scouting
  slug: stayingapi-mcp-agent-scouting
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-mcp-agent-scouting.md
- name: stayingapi-mcp
  slug: stayingapi-mcp
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-mcp.md
- name: stayingapi-new-inventory-lead-gen
  slug: stayingapi-new-inventory-lead-gen
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-new-inventory-lead-gen.md
- name: stayingapi-portfolio-feed
  slug: stayingapi-portfolio-feed
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-portfolio-feed.md
- name: stayingapi-price-drop-watcher
  slug: stayingapi-price-drop-watcher
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-price-drop-watcher.md
- name: stayingapi-rate-parity-monitor
  slug: stayingapi-rate-parity-monitor
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-rate-parity-monitor.md
- name: stayingapi-review-intelligence-digest
  slug: stayingapi-review-intelligence-digest
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-review-intelligence-digest.md
- name: stayingapi-search
  slug: stayingapi-search
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-search.md
- name: stayingapi-str-market-scan
  slug: stayingapi-str-market-scan
  url: https://artifacts.apis.io/stayingapi/skills/stayingapi-str-market-scan.md
slug: stayingapi
tags:
- Travel
- Hospitality
- Accommodation Data
- Hotel API
- Vacation Rentals
- Short-Term Rental
- Airbnb
- Booking.com
- Vrbo
- Google Hotels
- Cross Ota Price Comparison
- Availability
- Reviews
- REST
- MCP
- Agent-Native
- OpenAPI
website: https://www.stayingapi.com/
---
