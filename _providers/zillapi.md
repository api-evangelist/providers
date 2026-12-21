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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Zillapi Agentic Access
  operation_count: 29
  slug: zillapi-agentic-access
  summary_line: 29 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Account API from Zillapi — 2 operation(s) for account.
  name: Zillapi Account API
  phrasing_intents:
  - id: getMe
    intent: Get my account, plan and credits
    question: Which Zillow plan am I on and how many credits do I have left?
  - id: getUsage
    intent: List recent API usage
    question: How much have I used my API credits recently?
  phrasing_ops: 2
  slug: zillapi-account-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Buildings API from Zillapi — 1 operation(s) for buildings.
  name: Zillapi Buildings API
  phrasing_intents:
  - id: getBuildingByUrl
    intent: Extract units from a building URL
    question: How do I pull every unit listing out of a Zillow building or apartments page?
  phrasing_ops: 1
  slug: zillapi-buildings-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Jobs API from Zillapi — 3 operation(s) for jobs.
  name: Zillapi Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List async data jobs
    question: Which async jobs have I submitted?
  - id: getJob
    intent: Get an async job's status
    question: Has my async job finished yet?
  - id: getJobResults
    intent: Download results of a finished job
    question: Where do I download the results of a job that succeeded?
  phrasing_ops: 3
  slug: zillapi-jobs-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Listings API from Zillapi — 4 operation(s) for listings.
  name: Zillapi Listings API
  phrasing_intents:
  - id: listingsForSale
    intent: Search for-sale listings
    question: How do I find homes for sale in a bounding box?
  - id: listingsForRent
    intent: Search for-rent listings
    question: Which homes are for rent in a given area?
  - id: listingsSold
    intent: Search recently sold listings
    question: What homes sold recently in a neighborhood?
  - id: listingsBbox
    intent: Search listings by bounding box
    question: Can I search any listing type by bounding box with a simple GET?
  phrasing_ops: 4
  slug: zillapi-listings-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Properties API from Zillapi — 13 operation(s) for properties.
  name: Zillapi Properties API
  phrasing_intents:
  - id: getPropertyByUrl
    intent: Look up a property by Zillow URL
    question: How do I get the full property record for a homedetails URL?
  - id: getPropertyByAddress
    intent: Look up a property by address
    question: Can I turn a full address into a property record?
  - id: getPropertyByZpid
    intent: Get a property by Zillow zpid
    question: How do I fetch a property's full record from its zpid?
  - id: getPropertyPhotos
    intent: Get a property's photos
    question: Where do I get the photos of a home with its multi-width image sources?
  - id: getPropertyPriceHistory
    intent: Get a property's price history
    question: What price changes has a home had over time?
  - id: getPropertyTaxHistory
    intent: Get a property's tax history
    question: What taxes has a property paid each year?
  - id: getPropertySchools
    intent: Get schools near a property
    question: Which schools are assigned to or near a home?
  - id: getPropertyNearby
    intent: Get comparable nearby listings
    question: What homes nearby are comparable to a property?
  phrasing_ops: 13
  slug: zillapi-properties-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Search API from Zillapi — 2 operation(s) for search.
  name: Zillapi Search API
  phrasing_intents:
  - id: search
    intent: Search Zillow listings with filters
    question: How do I find homes for sale in a city using normalized filters?
  - id: searchWithDetails
    intent: Search listings and enrich each with full details
    question: Can I get full property details for every listing a search finds?
  phrasing_ops: 2
  slug: zillapi-search-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: The Webhooks API from Zillapi — 3 operation(s) for webhooks.
  name: Zillapi Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhooks
    question: Which webhook URLs have I registered for terminal job events?
  - id: createWebhook
    intent: Register a webhook URL for job events
    question: How do I get terminal job events sent to my own URL?
  - id: revokeWebhook
    intent: Stop sending job events to a webhook
    question: How do I stop job events being delivered to a webhook?
  - id: listWebhookDeliveries
    intent: List delivery attempts for a webhook
    question: Did my webhook receive the job event?
  phrasing_ops: 4
  slug: zillapi-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Zillapi Webhooks
  slug: zillapi-webhooks
collections:
- collection_type: open
  name: 'Zillapi: Zillow property data Account API'
  slug: open-zillapi-account-api
- collection_type: open
  name: 'Zillapi: Zillow property data Buildings API'
  slug: open-zillapi-buildings-api
- collection_type: open
  name: 'Zillapi: Zillow property data Jobs API'
  slug: open-zillapi-jobs-api
- collection_type: open
  name: 'Zillapi: Zillow property data Listings API'
  slug: open-zillapi-listings-api
- collection_type: open
  name: 'Zillapi: Zillow property data Properties API'
  slug: open-zillapi-properties-api
- collection_type: open
  name: 'Zillapi: Zillow property data Search API'
  slug: open-zillapi-search-api
- collection_type: open
  name: 'Zillapi: Zillow property data Webhooks API'
  slug: open-zillapi-webhooks-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.zillapi.com/
- group: other
  href: https://artifacts.apis.io/zillapi/capabilities/zillapi-capability-edges.yml
  title: Zillapi Business Capability Map
  type: CapabilityMap
  url: capabilities/zillapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/skills/zillapi-get-zestimate.md
  title: ''
  type: AgentSkill
  url: skills/zillapi-get-zestimate.md
- group: agent
  href: https://artifacts.apis.io/zillapi/skills/_index.yml
  title: Zillapi Agent Skills index (5 provider-published skills across 3 distributions)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/mcp/zillapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zillapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/mcp/zillapi-server.json
  title: MCP registry server.json (com.zillapi/zillow-mcp)
  type: MCPServer
  url: mcp/zillapi-server.json
- group: other
  href: https://artifacts.apis.io/zillapi/overlays/zillapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zillapi-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/zillapi/security/zillapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zillapi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/agentic-access/zillapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zillapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zillapi/authentication/zillapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zillapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zillapi/scopes/zillapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zillapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/zillapi/conventions/zillapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zillapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/zillapi/errors/zillapi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zillapi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zillapi/lifecycle/zillapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zillapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zillapi/conformance/zillapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zillapi-conformance.yml
- group: build
  href: https://artifacts.apis.io/zillapi/packages/zillapi-packages.yml
  title: ''
  type: Packages
  url: packages/zillapi-packages.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/well-known/zillapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zillapi-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://zillapi.com/.well-known/api-catalog
- group: design
  href: https://artifacts.apis.io/zillapi/asyncapi/zillapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zillapi-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/zillapi/rate-limits/zillapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zillapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zillapi/plans/zillapi-plans.yml
  title: ''
  type: Plans
  url: plans/zillapi-plans.yml
- group: auth
  href: https://artifacts.apis.io/zillapi/security/zillapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zillapi-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ZeroPointRepo/zillow-skills/blob/main/SECURITY.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zillapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zillapi.com/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://zillapi.com/api/properties/
- group: start
  title: ''
  type: GettingStarted
  url: https://zillapi.com/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://zillapi.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZeroPointRepo
- group: commercial
  title: ''
  type: Pricing
  url: https://zillapi.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://zillapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://zillapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zillapi.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zillapi.com/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@zillapi.com
- group: commercial
  href: https://artifacts.apis.io/zillapi/terms/zillapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zillapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zillapi/privacy/zillapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zillapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zillapi/eligibility/zillapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zillapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zillapi/ai-preferences/zillapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zillapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zillapi/data-license/zillapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zillapi-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.zillapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zillapi.com/.well-known/agent-skills/index.json
created: '2026-07-13'
description: Independent third-party provider of Zillow-sourced U.S. residential property data via a REST API, hosted MCP server, and agent skills. Returns ~300+ fields per property including price, Zestimate, rent Zestimate, photos, schools, taxes, and full price history, plus listing search, building extraction, async batch jobs, and signed webhooks. ZillAPI is run by Zero Point Studio d.o.o., headquartered in Zagreb, Croatia; its data covers the US market.
finops:
- has_sources: true
  method: derived
  name: Zillapi Finops
  primary_unit: 1,000 credits
  service_category: ''
  slug: zillapi-finops
  template: false
image: https://zillapi.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.zillapi.com over HTTP requiring OAuth; 4 tools listed.
  name: Zillapi MCP Server
  slug: zillapi
- description: 'Zillow MCP for AI agents: property data, Zestimates & listings — 300+ fields per home. Free tier.'
  name: MCP registry server.json (com.zillapi/zillow-mcp)
  slug: mcp-registry-server-json-com-zillapi-zillow-mcp
modified: '2026-09-11'
name: Zillapi
nav: Providers
network: true
overview: 'Zillapi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Buildings API, Jobs API, and 4 more. Tagged areas include Real Estate, PropTech, Property Data, Zillow, and Zestimate.


  The Zillapi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zillapi''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Zillapi Plans
  plan_count: 9
  slug: zillapi-plans
- name: Zillapi Price Estimates
  plan_count: 0
  slug: zillapi-price-estimates
random_paper: 37
rate_limits:
- limit_count: 3
  name: Zillapi Rate Limits
  slug: zillapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Zillapi API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: zillapi-rules
scopes:
- name: Zillapi Scopes
  scope_count: 1
  slug: zillapi-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 68.4
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zillapi/zillapi-2026-08-17T083106.png
security:
- kind: authentication
  name: Zillapi Authentication
  slug: zillapi-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Zillapi Domain Security
  slug: zillapi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zillapi Vulnerability Disclosure
  slug: zillapi-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: get-zestimate
  slug: zillapi-get-zestimate
- name: lookup-zillow-property
  slug: zillapi-lookup-zillow-property
- name: zillow
  slug: zillapi-plugin-zillow
- name: search-zillow-listings
  slug: zillapi-search-zillow-listings
- name: verify-zillow-webhook
  slug: zillapi-verify-zillow-webhook
slug: zillapi
tags:
- Real Estate
- PropTech
- Property Data
- Zillow
- Zestimate
- Valuation
- AVM
- Listings
- MCP
- AI Agents
- REST API
website: https://www.zillapi.com/
---
