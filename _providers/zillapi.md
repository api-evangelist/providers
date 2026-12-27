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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: ZillAPI Agentic Access
  operation_count: 29
  slug: zillapi-agentic-access
  summary_line: 29 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: Read the authenticated account, its plan and credit balance, and a log of recent API usage.
  name: ZillAPI Account API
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
  description: Extract the unit listings of a multi-unit building, apartment or community from its Zillow URL.
  name: ZillAPI Buildings API
  phrasing_intents:
  - id: getBuildingByUrl
    intent: Extract units from a building URL
    question: How do I pull every unit listing out of a Zillow building or apartments page?
  phrasing_ops: 1
  slug: zillapi-buildings-api
- baseURL: https://api.zillapi.com
  baseurl_source: declared
  description: List asynchronous jobs, check the status of one, and page through its results.
  name: ZillAPI Jobs API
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
  description: Find for-sale, for-rent and recently sold U.S. listings inside a map bounding box.
  name: ZillAPI Listings API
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
  description: Look up a U.S. property by address, Zillow URL or zpid, read its photos, price and tax history, schools, agent, open houses, facts and Zestimate, or queue a batch of lookups.
  name: ZillAPI Properties API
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
  description: Run a filtered listing search, or a search that also fetches the full property record for every result as an async job.
  name: ZillAPI Search API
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
  description: Create, list and revoke signed webhook subscriptions for job events, and review their delivery log.
  name: ZillAPI Webhooks API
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
artifact_total: 45
asyncapis:
- description: ''
  name: Zillapi Webhooks
  slug: zillapi-webhooks
collections:
- collection_type: open
  name: 'Zillapi: Zillow property data Account API'
  slug: open-zillapi-account-api
- collection_type: open
  name: 'ZillAPI: Zillow property data Buildings API'
  slug: open-zillapi-buildings-api
- collection_type: open
  name: 'Zillapi: Zillow property data Jobs API'
  slug: open-zillapi-jobs-api
- collection_type: open
  name: 'ZillAPI: Zillow property data Listings API'
  slug: open-zillapi-listings-api
- collection_type: open
  name: 'ZillAPI: Zillow property data Properties API'
  slug: open-zillapi-properties-api
- collection_type: open
  name: 'ZillAPI: Zillow property data Search API'
  slug: open-zillapi-search-api
- collection_type: open
  name: 'Zillapi: Zillow property data Webhooks API'
  slug: open-zillapi-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/zillapi/finops/zillapi-finops.yml
  title: ''
  type: FinOps
  url: finops/zillapi-finops.yml
- group: commercial
  href: https://artifacts.apis.io/zillapi/plans/zillapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zillapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zillapi/rules/zillapi-rules.yml
  title: ''
  type: Spectral
  url: rules/zillapi-rules.yml
- group: design
  href: https://artifacts.apis.io/zillapi/json-ld/zillapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zillapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/zillapi/vocabulary/zillapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zillapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zillapi/errors/zillapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zillapi-problem-types.yml
- group: other
  href: https://artifacts.apis.io/zillapi/hosts/zillapi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zillapi-hosts.yml
- group: build
  href: https://artifacts.apis.io/zillapi/integrations/zillapi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zillapi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zillapi/vendors/zillapi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zillapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/zillapi/packages/zillapi-packages.yml
  title: ''
  type: SDKs
  url: packages/zillapi-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://zillapi.com/app/playground/?endpoint=property_by_address
- group: company
  title: ''
  type: Website
  url: https://www.zillapi.com/
- group: other
  href: https://artifacts.apis.io/zillapi/capabilities/zillapi-capability-edges.yml
  title: ZillAPI Business Capability Map
  type: X-CapabilityMap
  url: capabilities/zillapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zillapi/skills/zillapi-get-zestimate.md
  title: ''
  type: AgentSkill
  url: skills/zillapi-get-zestimate.md
- group: agent
  href: https://artifacts.apis.io/zillapi/skills/_index.yml
  title: ZillAPI Agent Skills index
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
  url: https://zillapi.com/support/
- group: build
  title: ''
  type: Integrations
  url: https://zillapi.com/integrations/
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
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zillapi.com/legal/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://zillapi.com/legal/dpa/
- group: other
  title: ''
  type: DataResidency
  url: https://zillapi.com/legal/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://zillapi.com/legal/dpa/
- group: other
  title: ''
  type: ExitAssistance
  url: https://zillapi.com/legal/dpa/
created: '2026-07-13'
description: 'ZillAPI is an independent provider of U.S. residential property data through a REST API, a hosted MCP server and agent skills: property records, Zestimates (when Zillow has one), photos, schools, tax and price history, listing search, async batch jobs and signed webhooks. Uses publicly available Zillow data retrieved by automated tools. Not affiliated with Zillow Group. ZillAPI is run by Zero Point Studio d.o.o., headquartered in Zagreb, Croatia; its data covers the US market.'
finops:
- has_sources: true
  method: derived
  name: ZillAPI Finops
  primary_unit: 1,000 credits
  service_category: ''
  slug: zillapi-finops
  template: false
image: https://zillapi.com/og.png
json_schemas:
- name: BatchPropertyRequest
  property_count: 5
  slug: zillapi-batch-property-request
- name: BuildingUnit
  property_count: 5
  slug: zillapi-building-unit
- name: Job
  property_count: 9
  slug: zillapi-job
- name: Me
  property_count: 7
  slug: zillapi-me
- name: SearchRequest
  property_count: 5
  slug: zillapi-search-request
- name: SearchWithDetailsRequest
  property_count: 7
  slug: zillapi-search-with-details-request
- name: UsageRow
  property_count: 6
  slug: zillapi-usage-row
- name: WebhookCreate
  property_count: 3
  slug: zillapi-webhook-create
- name: WebhookCreated
  property_count: 8
  slug: zillapi-webhook-created
- name: WebhookDelivery
  property_count: 8
  slug: zillapi-webhook-delivery
- name: Webhook
  property_count: 7
  slug: zillapi-webhook
jsonld:
- class_count: 18
  name: Zillapi Context
  property_count: 103
  slug: zillapi-context
layout: provider
mcp_servers:
- description: MCP server exposing ZillAPI's Zillow Data API as agent tools. Look up U.S. properties by address or zpid, fetch Zestimates, and search listings inside a bounding box, and export address lists or searc
  name: ZillAPI MCP Server
  slug: zillapi
- description: Zillow data, Zestimates & listings via automated retrieval. Not affiliated with Zillow Group.
  name: MCP registry server.json (com.zillapi/zillow-mcp)
  slug: mcp-registry-server-json-com-zillapi-zillow-mcp
modified: '2026-12-24'
name: ZillAPI
nav: Providers
network: true
overview: 'ZillAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Buildings API, Jobs API, and 4 more. Tagged areas include Real Estate, PropTech, Property Data, Zillow, and Zestimate.


  The ZillAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ZillAPI''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 52 more developer resources.'
plans:
- name: ZillAPI Plans Pricing
  plan_count: 3
  slug: zillapi-plans-pricing
- name: ZillAPI Plans
  plan_count: 9
  slug: zillapi-plans
- name: ZillAPI Price Estimates
  plan_count: 0
  slug: zillapi-price-estimates
random_paper: 37
rate_limits:
- limit_count: 4
  name: ZillAPI Rate Limits
  slug: zillapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: ZillAPI API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: zillapi-rules
scopes:
- name: ZillAPI Scopes
  scope_count: 1
  slug: zillapi-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 76.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.38
      facet: regulatory
      mean: 15.1
      score: 57.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.26
  coverage:
    artifact_dirs: 48
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.3
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 77.5
    developer_ergonomics: 76.7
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
  previous_composite: 68.0
  provenance:
    agentic_access: derived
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zillapi/zillapi-2026-08-17T083106.png
security:
- kind: authentication
  name: ZillAPI Authentication
  slug: zillapi-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ZillAPI Domain Security
  slug: zillapi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ZillAPI Vulnerability Disclosure
  slug: zillapi-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: get-zestimate
  slug: zillapi-get-zestimate
  url: https://artifacts.apis.io/zillapi/skills/zillapi-get-zestimate.md
- name: lookup-zillow-property
  slug: zillapi-lookup-zillow-property
  url: https://artifacts.apis.io/zillapi/skills/zillapi-lookup-zillow-property.md
- name: zillow
  slug: zillapi-plugin-zillow
  url: https://artifacts.apis.io/zillapi/skills/zillapi-plugin-zillow.md
- name: search-zillow-listings
  slug: zillapi-search-zillow-listings
  url: https://artifacts.apis.io/zillapi/skills/zillapi-search-zillow-listings.md
- name: verify-zillow-webhook
  slug: zillapi-verify-zillow-webhook
  url: https://artifacts.apis.io/zillapi/skills/zillapi-verify-zillow-webhook.md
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
