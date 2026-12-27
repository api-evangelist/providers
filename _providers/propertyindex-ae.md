---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PropertyIndex Agentic Access
  operation_count: 8
  slug: propertyindex-ae-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.propertyindex.ae
  baseurl_source: declared
  description: Your key's allowance and usage.
  name: PropertyIndex Account API
  slug: propertyindex-ae-account-api
- baseURL: https://api.propertyindex.ae
  baseurl_source: declared
  description: All published Dubai location nodes as a flat lookup of opaque identifiers and names. Names may repeat; identifiers scope sales and rentals to a node and its descendants.
  name: PropertyIndex Locations API
  slug: propertyindex-ae-locations-api
- baseURL: https://api.propertyindex.ae
  baseurl_source: declared
  description: Monthly PIX index levels and supporting observations by segment.
  name: PropertyIndex Market index API
  slug: propertyindex-ae-market-index-api
- baseURL: https://api.propertyindex.ae
  baseurl_source: declared
  description: Registered Ejari tenancy periods, one row per property period.
  name: PropertyIndex Rentals API
  slug: propertyindex-ae-rentals-api
- baseURL: https://api.propertyindex.ae
  baseurl_source: declared
  description: Registered DLD sale records, one row per registration.
  name: PropertyIndex Sales API
  slug: propertyindex-ae-sales-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/propertyindex-ae/capabilities/propertyindex-ae-capability-edges.yml
  title: PropertyIndex Business Capability Map
  type: CapabilityMap
  url: capabilities/propertyindex-ae-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propertyindex-ae/agentic-access/propertyindex-ae-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propertyindex-ae-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/propertyindex-ae/rate-limits/propertyindex-ae-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propertyindex-ae-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propertyindex-ae/plans/propertyindex-ae-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propertyindex-ae-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/rules/propertyindex-ae-rules.yml
  title: ''
  type: Spectral
  url: rules/propertyindex-ae-rules.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/json-ld/propertyindex-ae-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propertyindex-ae-context.jsonld
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/vocabulary/propertyindex-ae-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propertyindex-ae-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propertyindex-ae/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/data-model/propertyindex-ae-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propertyindex-ae-data-model.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/conventions/propertyindex-ae-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propertyindex-ae-conventions.yml
- group: auth
  href: https://artifacts.apis.io/propertyindex-ae/authentication/propertyindex-ae-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propertyindex-ae-authentication.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/lifecycle/propertyindex-ae-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/propertyindex-ae-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/errors/propertyindex-ae-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propertyindex-ae-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propertyindex-ae/conformance/propertyindex-ae-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propertyindex-ae-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propertyindex-ae/llms/propertyindex-ae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propertyindex-ae-llms.txt
- group: agent
  href: https://artifacts.apis.io/propertyindex-ae/mcp/propertyindex-ae-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propertyindex-ae-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propertyindex-ae/well-known/propertyindex-ae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propertyindex-ae-well-known.yml
- group: other
  href: https://artifacts.apis.io/propertyindex-ae/hosts/propertyindex-ae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propertyindex-ae-hosts.yml
- group: other
  href: https://artifacts.apis.io/propertyindex-ae/vendors/propertyindex-ae-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propertyindex-ae-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.propertyindex.ae/sign-in
- group: auth
  href: https://artifacts.apis.io/propertyindex-ae/security/propertyindex-ae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertyindex-ae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.propertyindex.ae
- group: docs
  title: ''
  type: Documentation
  url: https://api.propertyindex.ae
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.propertyindex.ae
- group: docs
  title: ''
  type: APIReference
  url: https://api.propertyindex.ae
- group: commercial
  title: ''
  type: Pricing
  url: https://www.propertyindex.ae/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propertyindex.ae/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propertyindex.ae/privacy-policy
- group: other
  href: https://artifacts.apis.io/propertyindex-ae/privacy/propertyindex-ae-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propertyindex-ae-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.propertyindex.ae/openapi.json
  - status: 401
    url: https://www.propertyindex.ae/api/mcp
  - status: 200
    url: https://www.propertyindex.ae
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Check the market price of any Dubai property with PIX©, the Dubai real estate index built from every official DLD sale and Ejari rental contract. The most accurate property prices are the sold prices DLD recorded, and PIX© shows them daily.
image: https://www.propertyindex.ae/property-index-uae-logo-square.png
json_schemas:
- name: LocationList
  property_count: 6
  slug: propertyindex-ae-location-list
- name: LocationSingle
  property_count: 2
  slug: propertyindex-ae-location-single
- name: MarketIndexObservationList
  property_count: 6
  slug: propertyindex-ae-market-index-observation-list
- name: RentalList
  property_count: 6
  slug: propertyindex-ae-rental-list
- name: SaleList
  property_count: 6
  slug: propertyindex-ae-sale-list
- name: Usage
  property_count: 14
  slug: propertyindex-ae-usage
jsonld:
- class_count: 13
  name: Propertyindex Ae Context
  property_count: 53
  slug: propertyindex-ae-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.propertyindex.ae.
  name: PropertyIndex MCP Server
  slug: propertyindex-ae-mcp-yml
modified: '2026-11-07'
name: PropertyIndex
nav: Providers
network: true
overview: 'PropertyIndex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Locations API, Market index API, and 2 more. Tagged areas include Company, Real Estate, Dubai, Property Data, and Market Intelligence.


  The PropertyIndex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PropertyIndex''s developer surface includes authentication, documentation, API reference, pricing, and 25 more developer resources.'
plans:
- name: PropertyIndex Plans Pricing
  plan_count: 1
  slug: propertyindex-ae-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: PropertyIndex Rate Limits
  slug: propertyindex-ae-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: PropertyIndex API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 4
    warn: 4
  slug: propertyindex-ae-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 47.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PropertyIndex Authentication
  slug: propertyindex-ae-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PropertyIndex Domain Security
  slug: propertyindex-ae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: get-usage
  slug: propertyindex-ae-get-usage
  url: https://artifacts.apis.io/propertyindex-ae/skills/propertyindex-ae-get-usage.md
- name: list-locations
  slug: propertyindex-ae-list-locations
  url: https://artifacts.apis.io/propertyindex-ae/skills/propertyindex-ae-list-locations.md
- name: list-rentals
  slug: propertyindex-ae-list-rentals
  url: https://artifacts.apis.io/propertyindex-ae/skills/propertyindex-ae-list-rentals.md
- name: list-sales
  slug: propertyindex-ae-list-sales
  url: https://artifacts.apis.io/propertyindex-ae/skills/propertyindex-ae-list-sales.md
slug: propertyindex-ae
tags:
- Company
- Real Estate
- Dubai
- Property Data
- Market Intelligence
website: https://www.propertyindex.ae
---
