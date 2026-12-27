---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Shovels Agentic Access
  operation_count: 21
  slug: shovels-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Addresses API from Shovels — 4 operation(s) for addresses.
  name: Shovels Addresses API
  phrasing_intents:
  - id: searchAddresses
    intent: Find addresses with permits
    question: Which addresses have at least one building permit?
  - id: getAddressMetricsCurrent
    intent: Get current metrics for an address
    question: What are the current metrics for a specific address?
  - id: getAddressMetricsMonthly
    intent: Get monthly metrics for an address
    question: What were the monthly metrics for an address over time?
  - id: getAddressResidents
    intent: Get residents of an address
    question: Who lives at a given address?
  phrasing_ops: 4
  slug: shovels-addresses-api
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Contractors API from Shovels — 5 operation(s) for contractors.
  name: Shovels Contractors API
  phrasing_intents:
  - id: searchContractors
    intent: Find contractors in a location
    question: Which electricians have worked in a zip code over the past year?
  - id: getContractorById
    intent: Get a contractor's profile
    question: What license and contact details does a contractor have?
  - id: getContractorPermits
    intent: List a contractor's permits
    question: What permits has a contractor worked on?
  - id: getContractorEmployees
    intent: List a contractor's employees
    question: Who are the employees at a contractor's company?
  - id: getContractorMetrics
    intent: Get a contractor's performance metrics
    question: What are a contractor's performance metrics?
  phrasing_ops: 5
  slug: shovels-contractors-api
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Geography API from Shovels — 7 operation(s) for geography.
  name: Shovels Geography API
  phrasing_intents:
  - id: searchCities
    intent: Find a city's geo ID
    question: How do I get the geo ID for a city so I can look up its permit metrics?
  - id: getCityById
    intent: Get a city's location hierarchy
    question: What is the location hierarchy for a city, like its state and metro area?
  - id: getCityMetricsCurrent
    intent: Get a city's current permit activity
    question: How active are building permits in a city right now?
  - id: searchCounties
    intent: Find a county by name
    question: How do I find a county's FIPS code for a permit lookup?
  - id: searchJurisdictions
    intent: Find a building permit jurisdiction
    question: Which jurisdiction issues permits for a given city?
  - id: searchStates
    intent: Find a US state
    question: How do I find a state's code for a permit lookup?
  - id: searchZipcodes
    intent: Find a US zip code
    question: How do I find a zip code for a permit lookup?
  phrasing_ops: 7
  slug: shovels-geography-api
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Lists API from Shovels — 1 operation(s) for lists.
  name: Shovels Lists API
  phrasing_intents:
  - id: getTags
    intent: List permit and contractor search tags
    question: What permit tags can I use to filter searches?
  phrasing_ops: 1
  slug: shovels-lists-api
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Meta API from Shovels — 2 operation(s) for meta.
  name: Shovels Meta API
  phrasing_intents:
  - id: getMetaReleaseDate
    intent: Get the current data release date
    question: When was the latest Shovels data release published?
  - id: getUsage
    intent: Check rolling 30-day credit usage
    question: How many credits have I used in the last 30 days?
  phrasing_ops: 2
  slug: shovels-meta-api
- baseURL: https://api.shovels.ai/v2
  baseurl_source: declared
  description: The Permits API from Shovels — 2 operation(s) for permits.
  name: Shovels Permits API
  phrasing_intents:
  - id: searchPermits
    intent: Search building permits by location and date
    question: How many permits were issued in a zip code last year?
  - id: getPermitById
    intent: Get a permit by ID
    question: How do I look up one permit record by its ID?
  phrasing_ops: 2
  slug: shovels-permits-api
artifact_total: 29
collections:
- collection_type: open
  name: Shovels Addresses API
  slug: open-shovels-addresses-api
- collection_type: open
  name: Shovels Addresses Contractors API
  slug: open-shovels-contractors-api
- collection_type: open
  name: Shovels Addresses Geography API
  slug: open-shovels-geography-api
- collection_type: open
  name: Shovels Addresses Lists API
  slug: open-shovels-lists-api
- collection_type: open
  name: Shovels Addresses Meta API
  slug: open-shovels-meta-api
- collection_type: open
  name: Shovels Addresses Permits API
  slug: open-shovels-permits-api
- collection_type: open
  name: Shovels API
  slug: open-shovels
common:
- group: other
  href: https://artifacts.apis.io/shovels/capabilities/shovels-capability-edges.yml
  title: Shovels Business Capability Map
  type: CapabilityMap
  url: capabilities/shovels-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/shovels/plans/shovels-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shovels-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shovels/rate-limits/shovels-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shovels-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shovels/finops/shovels-finops.yml
  title: ''
  type: FinOps
  url: finops/shovels-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.shovels.ai/
- group: agent
  href: https://artifacts.apis.io/shovels/agentic-access/shovels-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shovels-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shovels/security/shovels-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shovels-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shovels/security/shovels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shovels-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shovels/authentication/shovels-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shovels-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shovels
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.shovels.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.shovels.ai/feeds/all.atom.xml
- group: other
  href: https://artifacts.apis.io/shovels/compliance/shovels-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shovels-compliance.yml
created: '2026-05-02'
description: Shovels is the intelligence layer for the built world, providing building permit data and contractor intelligence aggregated from 1,800+ jurisdictions across the United States. The platform offers 130M+ building permits, 2.3M+ contractor profiles, property details, resident information, and geographic market metrics. Shovels helps materials suppliers, construction tech companies, energy and climate firms, home services companies, real estate professionals, and telecommunications providers identify qualified contractors, understand work history, and power sales and marketing with rich permit data.
examples:
- key_count: 4
  name: Shovels Search Contractors Example
  slug: shovels-search-contractors-example
- key_count: 4
  name: Shovels Search Permits Example
  slug: shovels-search-permits-example
finops:
- has_sources: true
  method: derived
  name: Shovels Finops
  primary_unit: subscription
  service_category: ''
  slug: shovels-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shovels.png
json_schemas:
- name: Shovels Contractor
  property_count: 15
  slug: shovels-contractor
- name: Shovels Permit
  property_count: 12
  slug: shovels-permit
json_structures:
- name: Shovels Permit Structure
  property_count: 0
  slug: shovels-permit-structure
jsonld:
- class_count: 22
  name: Shovels Context
  property_count: 13
  slug: shovels-context
layout: provider
modified: '2026-05-19'
name: Shovels
nav: Providers
network: true
overview: 'Shovels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Addresses API, Contractors API, Geography API, and 3 more. Tagged areas include Construction, Building Permits, Contractors, Real Estate, and Property Data.


  The Shovels catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shovels'' developer surface includes authentication, engineering blog, and 11 more developer resources.'
plans:
- name: Shovels Plans Pricing
  plan_count: 4
  slug: shovels-plans-pricing
- name: Shovels Price Estimates
  plan_count: 0
  slug: shovels-price-estimates
random_paper: 12
rate_limits:
- limit_count: 5
  name: Shovels Rate Limits
  slug: shovels-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shovels — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: shovels-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Shovels API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: shovels-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 49.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.48
  coverage:
    artifact_dirs: 28
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 27.3
    contract_quality: 71.6
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/shovels/shovels-2026-06-20T193844.png
security:
- kind: authentication
  name: Shovels Authentication
  slug: shovels-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shovels Domain Security
  slug: shovels-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shovels Trust Center
  slug: shovels-trust-center
  summary_line: SOC 2
slug: shovels
tags:
- Construction
- Building Permits
- Contractors
- Real Estate
- Property Data
- Market Intelligence
website: https://www.shovels.ai/
---
