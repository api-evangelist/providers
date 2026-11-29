---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ambee Agentic Access
  operation_count: 19
  slug: ambee-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Air Quality API from Ambee — 5 operation(s) for air quality.
  name: Ambee Air Quality API
  slug: ambee-air-quality-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Fire API from Ambee — 2 operation(s) for fire.
  name: Ambee Fire API
  slug: ambee-fire-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The NDVI API from Ambee — 2 operation(s) for ndvi.
  name: Ambee NDVI API
  slug: ambee-ndvi-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Pollen API from Ambee — 5 operation(s) for pollen.
  name: Ambee Pollen API
  slug: ambee-pollen-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Soil API from Ambee — 2 operation(s) for soil.
  name: Ambee Soil API
  slug: ambee-soil-api
- baseURL: https://api.ambeedata.com
  baseurl_source: declared
  description: The Weather API from Ambee — 3 operation(s) for weather.
  name: Ambee Weather API
  slug: ambee-weather-api
artifact_total: 20
collections:
- collection_type: open
  name: Ambee Air Quality API
  slug: open-ambee-air-quality-api
- collection_type: open
  name: Ambee Air Quality Fire API
  slug: open-ambee-fire-api
- collection_type: open
  name: Ambee Air Quality NDVI API
  slug: open-ambee-ndvi-api
- collection_type: open
  name: Ambee Air Quality Pollen API
  slug: open-ambee-pollen-api
- collection_type: open
  name: Ambee Air Quality Soil API
  slug: open-ambee-soil-api
- collection_type: open
  name: Ambee Air Quality Weather API
  slug: open-ambee-weather-api
- collection_type: open
  name: Ambee API
  slug: open-ambee
common:
- group: agent
  href: https://artifacts.apis.io/ambee/agentic-access/ambee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ambee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ambee/security/ambee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ambee/authentication/ambee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambee-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.getambee.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ambeedata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getambee
- group: company
  title: ''
  type: Website
  url: https://www.getambee.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ambeedata.com
- group: commercial
  href: https://artifacts.apis.io/ambee/plans/ambee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ambee/rate-limits/ambee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ambee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ambee/finops/ambee-finops.yml
  title: ''
  type: FinOps
  url: finops/ambee-finops.yml
created: '2026-06-21'
description: Ambee is an environmental-intelligence company that aggregates satellite, sensor, and ground-station data into a unified REST API. The Ambee API delivers hyperlocal air quality, pollen, weather, wildfire, soil, and NDVI/vegetation data worldwide via simple lat/lng, postal-code, and place lookups secured with an x-api-key header.
finops:
- has_sources: true
  method: generated
  name: Ambee Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: ambee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ambee.png
layout: provider
modified: '2026-06-21'
name: Ambee
nav: Providers
network: true
overview: 'Ambee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Air Quality API, Fire API, NDVI API, and 3 more. Tagged areas include Environmental Intelligence, Air Quality, Weather, Pollen, and Geospatial.


  The Ambee catalog on APIs.io includes 1 Spectral governance ruleset.


  Ambee''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Ambee Plans Pricing
  plan_count: 2
  slug: ambee-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Ambee Rate Limits
  slug: ambee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ambee API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: ambee-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 31.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.8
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
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ambee/ambee-2026-07-25T200014.png
security:
- kind: authentication
  name: Ambee Authentication
  slug: ambee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ambee Domain Security
  slug: ambee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambee
tags:
- Environmental Intelligence
- Air Quality
- Weather
- Pollen
- Geospatial
website: https://www.getambee.com
---
