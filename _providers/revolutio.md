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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Revolutio Agentic Access
  operation_count: 8
  slug: revolutio-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.revolutio.com.au
  baseurl_source: declared
  description: Multi-hazard combined analysis returning all available parameters for a site
  name: Revolutio Combined Hazard API
  slug: revolutio-combined-hazard-api
- baseURL: https://api.revolutio.com.au
  baseurl_source: declared
  description: Seismic hazard parameters
  name: Revolutio Seismic API
  slug: revolutio-seismic-api
- baseURL: https://api.revolutio.com.au
  baseurl_source: declared
  description: Snow and ice loading parameters per applicable standards
  name: Revolutio Snow And Ice API
  slug: revolutio-snow-and-ice-api
- baseURL: https://api.revolutio.com.au
  baseurl_source: declared
  description: Site-specific wind hazard analysis per AS/NZS 1170.2 and ASCE 7 standards
  name: Revolutio Wind API
  slug: revolutio-wind-api
artifact_total: 22
collections:
- collection_type: open
  name: Revolutio Hazard Combined Hazard API
  slug: open-revolutio-combined-hazard-api
- collection_type: open
  name: Revolutio Hazard API
  slug: open-revolutio-hazard-api
- collection_type: open
  name: Revolutio Hazard Combined Hazard Seismic API
  slug: open-revolutio-seismic-api
- collection_type: open
  name: Revolutio Hazard Combined Hazard Snow And Ice API
  slug: open-revolutio-snow-and-ice-api
- collection_type: open
  name: Revolutio Hazard Combined Hazard Wind API
  slug: open-revolutio-wind-api
common:
- group: commercial
  href: https://artifacts.apis.io/revolutio/plans/revolutio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revolutio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/revolutio/rate-limits/revolutio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revolutio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/revolutio/finops/revolutio-finops.yml
  title: ''
  type: FinOps
  url: finops/revolutio-finops.yml
- group: other
  href: https://artifacts.apis.io/revolutio/capabilities/revolutio-capability-edges.yml
  title: Revolutio Business Capability Map
  type: CapabilityMap
  url: capabilities/revolutio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revolutio/agentic-access/revolutio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revolutio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/revolutio/security/revolutio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revolutio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/revolutio/authentication/revolutio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revolutio-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revolutio
- group: company
  title: ''
  type: Website
  url: https://www.revolutio.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.revolutio.com.au/support/hazardapi/
- group: docs
  title: ''
  type: Swagger
  url: https://api.revolutio.com.au/swagger/index.html
created: '2025-02-17'
description: Revolutio provides smart structural engineering software and a Hazard API (formerly CHECKWIND.API) that delivers site-specific wind, snow, ice, and seismic load parameters for structural engineering and construction projects. The API is trusted by over 750 companies and 5000 users worldwide across construction, fabrication, power distribution, signage, structural engineering, and telecommunications. It covers 40+ countries and supports standards including AS/NZS 1170.2, AS 4055, and ASCE 7.
examples:
- key_count: 2
  name: Revolutio Combined Hazard Example
  slug: revolutio-combined-hazard-example
- key_count: 2
  name: Revolutio Get Wind Hazard Example
  slug: revolutio-get-wind-hazard-example
finops:
- has_sources: false
  method: generated
  name: Revolutio Finops
  primary_unit: request
  service_category: API
  slug: revolutio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revolutio.png
json_schemas:
- name: Revolutio Wind Hazard Analysis Result
  property_count: 8
  slug: revolutio-wind-result
json_structures:
- name: Revolutio Wind Result Structure
  property_count: 0
  slug: revolutio-wind-result-structure
jsonld:
- class_count: 29
  name: Revolutio Context
  property_count: 0
  slug: revolutio-context
layout: provider
modified: '2026-05-19'
name: Revolutio
nav: Providers
network: true
overview: 'Revolutio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Combined Hazard API, Seismic API, Snow And Ice API, and 1 more. Tagged areas include Engineering, Hazard, Weather, Structural Engineering, and Wind Analysis.


  The Revolutio catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Revolutio''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Revolutio Plans Pricing
  plan_count: 3
  slug: revolutio-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Revolutio Rate Limits
  slug: revolutio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Revolutio — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: revolutio-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: Revolutio API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: revolutio-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 61.1
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/revolutio/revolutio-2026-06-20T193102.png
security:
- kind: authentication
  name: Revolutio Authentication
  slug: revolutio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Revolutio Domain Security
  slug: revolutio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: revolutio
tags:
- Engineering
- Hazard
- Weather
- Structural Engineering
- Wind Analysis
- Construction
website: https://www.revolutio.com.au/
---
