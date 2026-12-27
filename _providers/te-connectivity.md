---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/te-connectivity/security/te-connectivity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/te-connectivity-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TEConnectivity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/te-connectivity
- group: company
  title: ''
  type: Website
  url: https://www.te.com/
- group: commercial
  href: https://artifacts.apis.io/te-connectivity/plans/te-connectivity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/te-connectivity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/te-connectivity/rate-limits/te-connectivity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/te-connectivity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/te-connectivity/finops/te-connectivity-finops.yml
  title: ''
  type: FinOps
  url: finops/te-connectivity-finops.yml
created: '2026-05-06'
description: TE Connectivity is a global manufacturer of connectors and sensors headquartered in Galway, Ireland with operational headquarters in Berwyn, Pennsylvania. TE provides electrical connectivity and sensor solutions for transportation, industrial, and communications markets, with strong automotive Tier 1 supply relationships.
finops:
- has_sources: true
  method: generated
  name: TE Connectivity Finops
  primary_unit: ''
  service_category: Industrial / Connectors
  slug: te-connectivity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/te-connectivity.png
layout: provider
modified: '2026-05-06'
name: TE Connectivity
nav: Providers
network: true
overview: TE Connectivity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Connectors, Sensors, Automotive, Industrial, and Tier 1 Supplier.
plans:
- name: TE Connectivity Plans Pricing
  plan_count: 1
  slug: te-connectivity-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: TE Connectivity Rate Limits
  slug: te-connectivity-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/te-connectivity/te-connectivity-2026-06-20T194955.png
security:
- kind: domain-security
  name: TE Connectivity Domain Security
  slug: te-connectivity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: te-connectivity
tags:
- Connectors
- Sensors
- Automotive
- Industrial
- Tier 1 Supplier
website: https://www.te.com/
---
