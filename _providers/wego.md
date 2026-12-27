---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 57.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The affiliate metasearch API: partners add Wego flight and hotel comparison to their own site or app. Client-credentials OAuth2, create a search, poll for results, then hand travelers off to Wego part'
  name: Wego Marketplace (Affiliate) API
  slug: wego-affiliate
- description: B2B distribution API for partners to search and retrieve available flight prices and itineraries from Wego inventory. OAuth2 client-credentials with a flight.search scope; staging access is IP-whiteli
  name: Wego Flight B2B Distribution API v3
  slug: wego-distribution-flight
- description: B2B distribution API for partners to pull static property content, price hotel rates for search criteria, and complete the full booking flow (price-check, book, cancel, retrieve). OAuth2 client-creden
  name: Wego Hotel B2B Distribution API
  slug: wego-distribution-hotel
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: Country-keyed reference data an agent can call before any search, and combine. `getCountryHolidays` returns a market's public holidays for spotting long weekends; `getVisaFreeDestinations` returns whe
  name: Wego Countries API
  phrasing_intents:
  - id: getCountryHolidays
    intent: List public holidays in a market
    question: Which public holidays fall in the next 90 days in a destination country?
  - id: getVisaFreeDestinations
    intent: List visa-free destinations for a passport
    question: Which countries can my passport holder visit without a visa?
  phrasing_ops: 2
  slug: wego-countries-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: 'Send feedback about the Wego CLI/API experience. `submitFeedback` records an optional category plus at least one of a rating (1-5) or a free-text message (the CLI''s `wego feedback`); a category alone '
  name: Wego Feedback API
  phrasing_intents:
  - id: submitFeedback
    intent: Submit feedback about the CLI or API
    question: How do I rate the Wego CLI experience?
  phrasing_ops: 1
  slug: wego-feedback-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: 'The flight funnel: `createFlightSearch` starts an async search, `getFlightSearchResults` reads ranked snapshots while providers answer, `getFlightTrip` opens one trip with every fare. Fares with `kind'
  name: Wego Flights API
  phrasing_intents:
  - id: createFlightSearch
    intent: Start a flight metasearch
    question: How do I find the cheapest flights between two cities for a date?
  - id: getFlightSchedules
    intent: List published flights on a route
    question: Which airlines actually fly a route and what times do they depart?
  - id: getFlightSearchResults
    intent: Read ranked flight results for a search
    question: Which flights beat my price and stopover filters?
  - id: getFlightTrip
    intent: Open one flight trip's details
    question: What does a specific flight itinerary include, and what are its fares?
  - id: getTripExperience
    intent: Read a trip's journey experience signals
    question: Is a flight overnight or does it arrive late?
  - id: getFareOptions
    intent: List bookable options for a fare
    question: What baggage and refund options come with a fare?
  - id: getFareBookingLink
    intent: Build a booking link for a fare
    question: Can I build a wego.com link to book a fare?
  - id: getFlightSearchLink
    intent: Build a shareable flight search link
    question: Can I generate a link that opens a flight search live?
  phrasing_ops: 8
  slug: wego-flights-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Wego — 1 operation(s) for health.
  name: Wego Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API is up
    question: Is the Wego API up right now?
  phrasing_ops: 1
  slug: wego-health-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: 'The hotel funnel, same shape as flights: `createHotelSearch`, `getHotelSearchResults` for ranked hotels, `getHotel` for static detail, `getHotelRates` for bookable rooms and rates (cheapest first, wit'
  name: Wego Hotels API
  phrasing_intents:
  - id: createHotelSearch
    intent: Search hotels for a city or hotel
    question: How do I find hotels in a city for my dates?
  - id: getHotelSearchResults
    intent: Read results of a hotel search
    question: Is my hotel search finished yet?
  - id: getHotelRateBookingLink
    intent: Build a link to book a hotel rate
    question: Where does a guest land to book a chosen hotel rate?
  - id: getHotelSearchLink
    intent: Build a shareable hotel search link
    question: How do I share a hotel search with a link?
  - id: getHotelRates
    intent: List a hotel's rooms and rates
    question: What room types and prices does a hotel offer?
  - id: getHotelReviews
    intent: Read a hotel's guest reviews
    question: What do guests say about a hotel?
  - id: getHotel
    intent: Get a hotel's detail
    question: What are the name, address and stars of a hotel?
  phrasing_ops: 7
  slug: wego-hotels-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: Turn free text into typed travel locations. `getPlaces` resolves a city, airport, district or hotel name to results carrying the codes the flight and hotel searches take as input. `getNearbyPlaces` an
  name: Wego Places API
  phrasing_intents:
  - id: getNearbyPlaces
    intent: Find nearby airports and cities
    question: Which airports are closest to a city or coordinate?
  - id: getPlaces
    intent: Resolve a place name to a code
    question: How do I turn a city name into a Wego place code?
  phrasing_ops: 2
  slug: wego-places-api
- baseURL: https://api.wego.com
  baseurl_source: declared
  description: The authenticated caller. `getCurrentUser` returns the identity behind the bearer token (the CLI's `wego whoami`).
  name: Wego User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the authenticated user
    question: Who am I logged in as on Wego?
  phrasing_ops: 1
  slug: wego-user-api
artifact_total: 21
common:
- group: auth
  href: https://artifacts.apis.io/wego/security/wego-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wego-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wego/security/wego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wego-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wego.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wego.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wego.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wego.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wego.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.wego.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.wego.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wego
- group: commercial
  title: ''
  type: TermsOfService
  url: https://company.wego.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://company.wego.com/data-privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.wego.com/login
- group: agent
  href: https://artifacts.apis.io/wego/llms/wego-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wego-llms.txt
- group: agent
  href: https://artifacts.apis.io/wego/well-known/wego-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wego-well-known.yml
- group: build
  href: https://artifacts.apis.io/wego/packages/wego-packages.yml
  title: ''
  type: Packages
  url: packages/wego-packages.yml
- group: build
  href: https://artifacts.apis.io/wego/packages/wego-packages.yml
  title: ''
  type: SDKs
  url: packages/wego-packages.yml
- group: build
  href: https://artifacts.apis.io/wego/cli/wego-cli.yml
  title: ''
  type: CLI
  url: cli/wego-cli.yml
- group: design
  href: https://artifacts.apis.io/wego/conventions/wego-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wego-conventions.yml
- group: design
  href: https://artifacts.apis.io/wego/lifecycle/wego-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wego-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wego/conformance/wego-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wego-conformance.yml
- group: start
  href: https://artifacts.apis.io/wego/sandbox/wego-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wego-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/wego/plans/wego-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wego-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wego/rate-limits/wego-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wego-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/wego/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/wego/conformance/wego-conformance.yml
  title: ''
  type: Compliance
  url: conformance/wego-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wego/authentication/wego-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wego-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wego/scopes/wego-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wego-scopes.yml
- group: design
  href: https://artifacts.apis.io/wego/errors/wego-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wego-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wego/data-model/wego-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wego-data-model.yml
- group: build
  href: https://artifacts.apis.io/wego/mcp/wego-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wego-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/wego/overlays/wego-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wego-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wego/mcp/wego-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wego-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/wego/terms/wego-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wego-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wego/privacy/wego-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wego-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wego/compliance/wego-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wego-compliance.yml
- group: other
  href: https://artifacts.apis.io/wego/eligibility/wego-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wego-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wego/ai-preferences/wego-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wego-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wego/data-license/wego-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wego-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wego/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wego/cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.wego.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://wego.com/.well-known/agent-skills/index.json
created: '2026-09-04'
description: 'Wego (Wego Pte Ltd, Singapore, with a regional base in Dubai) is a travel metasearch engine and online travel agency serving travelers across the Middle East, North Africa, Southeast Asia and beyond. It compares flights and hotels across airlines, hotels and online travel agencies, and sells Book-on-Wego inventory directly. Wego exposes that same search core through four public API surfaces: the OAuth2-protected Wego API (an agent-native REST contract over places, flights, hotels, fares and rates, published as OpenAPI 3.1 at api.wego.com/openapi, plus a remote MCP server, a wego CLI and a published Agent Skill), a Marketplace/Affiliate metasearch API for partners who embed Wego comparison into their own sites, and Flight and Hotel B2B Distribution APIs for partners syndicating Book-on-Wego inventory.'
finops:
- has_sources: true
  method: derived
  name: Wego Finops
  primary_unit: ''
  service_category: ''
  slug: wego-finops
  template: true
image: https://avatars.githubusercontent.com/u/69198?v=4
layout: provider
mcp_servers:
- description: Wego runs a first-party remote MCP server at https://api.wego.com/mcp. It is the "Wego connector" listed in the Claude connectors directory, and it projects the same flight/hotel/place funnel the REST
  name: Wego MCP server
  slug: wego-mcp-server
modified: '2026-09-04'
name: Wego
nav: Providers
network: true
overview: 'Wego publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Countries API, Feedback API, Flights API, and 7 more. Tagged areas include Company, Travel, Flights, Hotels, and Metasearch.


  The Wego catalog on APIs.io includes 1 Spectral governance ruleset.


  Wego''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, sandbox, and 36 more developer resources.'
plans:
- name: Wego Plans Pricing
  plan_count: 0
  slug: wego-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 6
  name: Wego Rate Limits
  slug: wego-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Wego API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 7
  slug: wego-rules
scopes:
- name: Wego Scopes
  scope_count: 3
  slug: wego-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.92
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 56.3
    developer_ergonomics: 86.0
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 60.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wego/wego-2026-10-11T194316.png
security:
- kind: authentication
  name: Wego Authentication
  slug: wego-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Wego Domain Security
  slug: wego-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wego Trust Center
  slug: wego-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: wego-setup
  slug: wego-agent-onboarding
  url: https://artifacts.apis.io/wego/skills/wego-agent-onboarding.md
- name: wego
  slug: wego-travel-skill
  url: https://artifacts.apis.io/wego/skills/wego-travel-skill.md
slug: wego
tags:
- Company
- Travel
- Flights
- Hotels
- Metasearch
- Booking
- Agent-Native
- Tourism
- Search
website: https://www.wego.com/
---
