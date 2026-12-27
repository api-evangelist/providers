---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Carbon Intensity API Agentic Access
  operation_count: 27
  slug: carbon-intensity-agentic-access
  summary_line: 27 operations
api_count: 1
apis:
- baseURL: https://api.carbonintensity.org.uk
  baseurl_source: declared
  conformant_ops: 1
  description: Carbon intensity factors by fuel type
  name: Carbon Intensity API Factors API
  slug: carbon-intensity-factors-api
- baseURL: https://api.carbonintensity.org.uk
  baseurl_source: declared
  conformant_ops: 0
  description: Electricity generation mix data (beta)
  name: Carbon Intensity API Generation Mix API
  slug: carbon-intensity-generation-mix-api
- baseURL: https://api.carbonintensity.org.uk
  baseurl_source: declared
  conformant_ops: 2
  description: National carbon intensity data for Great Britain
  name: Carbon Intensity API National Intensity API
  slug: carbon-intensity-national-intensity-api
- baseURL: https://api.carbonintensity.org.uk
  baseurl_source: declared
  conformant_ops: 5
  description: Regional carbon intensity and generation mix data (beta)
  name: Carbon Intensity API Regional API
  slug: carbon-intensity-regional-api
- baseURL: https://api.carbonintensity.org.uk
  baseurl_source: declared
  description: Carbon intensity statistics and aggregations
  name: Carbon Intensity API Statistics API
  slug: carbon-intensity-statistics-api
artifact_total: 26
collections:
- collection_type: open
  name: Carbon Intensity Factors API
  slug: open-carbon-intensity-factors-api
- collection_type: open
  name: Carbon Intensity Factors Generation Mix API
  slug: open-carbon-intensity-generation-mix-api
- collection_type: open
  name: Carbon Intensity Factors National Intensity API
  slug: open-carbon-intensity-national-intensity-api
- collection_type: open
  name: Carbon Intensity Factors Regional API
  slug: open-carbon-intensity-regional-api
- collection_type: open
  name: Carbon Intensity Factors Statistics API
  slug: open-carbon-intensity-statistics-api
common:
- group: commercial
  href: https://artifacts.apis.io/carbon-intensity/plans/carbon-intensity-plans.yml
  title: ''
  type: Plans
  url: plans/carbon-intensity-plans.yml
- group: operate
  href: https://artifacts.apis.io/carbon-intensity/rate-limits/carbon-intensity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbon-intensity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carbon-intensity/finops/carbon-intensity-finops.yml
  title: ''
  type: FinOps
  url: finops/carbon-intensity-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/carbon-intensity/api-definitions/issues
- group: agent
  href: https://artifacts.apis.io/carbon-intensity/agentic-access/carbon-intensity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carbon-intensity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/carbon-intensity/security/carbon-intensity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbon-intensity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carbonintensity.org.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://carbon-intensity.github.io/api-definitions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbon-intensity
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/carbon-intensity/terms
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: other
  title: ''
  type: X
  url: https://x.com/carbonintensity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-energy-system-operator
- group: commercial
  href: https://artifacts.apis.io/carbon-intensity/terms/carbon-intensity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbon-intensity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbon-intensity/eligibility/carbon-intensity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carbon-intensity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carbon-intensity/data-license/carbon-intensity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carbon-intensity-data-license.yml
created: '2026-06-13'
description: The Carbon Intensity API is the official carbon intensity forecasting service for Great Britain, developed by the National Energy System Operator (NESO) in partnership with EDF, the University of Oxford, and WWF. It provides real-time, forecast, and historical carbon intensity data alongside generation mix information for GB electricity, with 96+ hour forecasts and 30-minute temporal resolution across 14 regional DNO boundaries. The API is publicly accessible with no authentication required and is licensed under CC BY 4.0.
examples:
- key_count: 4
  name: Get Current Intensity
  slug: get-current-intensity
- key_count: 4
  name: Get Generation Mix
  slug: get-generation-mix
- key_count: 4
  name: Get Intensity Factors
  slug: get-intensity-factors
- key_count: 4
  name: Get Intensity Stats
  slug: get-intensity-stats
- key_count: 4
  name: Get Regional Intensity
  slug: get-regional-intensity
finops:
- has_sources: false
  method: generated
  name: Carbon Intensity API Finops
  primary_unit: request
  service_category: API
  slug: carbon-intensity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbon-intensity.png
json_schemas:
- name: Generation Mix
  property_count: 3
  slug: generation-mix
- name: Carbon Intensity Factors
  property_count: 14
  slug: intensity-factors
- name: Intensity Period
  property_count: 3
  slug: intensity-period
- name: Regional Intensity
  property_count: 7
  slug: regional-intensity
jsonld:
- class_count: 0
  name: Carbon Intensity Context
  property_count: 35
  slug: carbon-intensity-context
layout: provider
modified: '2026-06-13'
name: Carbon Intensity API
nav: Providers
network: true
overview: 'Carbon Intensity API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Factors API, Generation Mix API, National Intensity API, and 2 more. Tagged areas include Carbon Intensity, Environment, Energy, Electricity, and Climate.


  The Carbon Intensity API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Carbon Intensity API''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Carbon Intensity API Plans
  plan_count: 1
  slug: carbon-intensity-plans
random_paper: 33
rate_limits:
- limit_count: 3
  name: Carbon Intensity API Rate Limits
  slug: carbon-intensity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Carbon Intensity API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: carbon-intensity-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 13.2
      score: 7.0
      weight: 0.15
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.89
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 66.9
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/carbon-intensity/carbon-intensity-2026-06-20T173949.png
security:
- kind: domain-security
  name: Carbon Intensity API Domain Security
  slug: carbon-intensity-domain-security
  summary_line: TLSv1.3
slug: carbon-intensity
tags:
- Carbon Intensity
- Environment
- Energy
- Electricity
- Climate
- Great Britain
- National Grid
website: https://carbonintensity.org.uk/
---
