---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: The NISIC gateway to invasive species information covers federal, state, local, and international sources on plants, animals, and pathogens that are non-native to ecosystems and whose introduction cau
  name: National Invasive Species Information Center
  slug: national-invasive-species-information-center
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/national-invasive-species-information-center/plans/national-invasive-species-information-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-invasive-species-information-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-invasive-species-information-center/rate-limits/national-invasive-species-information-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-invasive-species-information-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-invasive-species-information-center/finops/national-invasive-species-information-center-finops.yml
  title: ''
  type: FinOps
  url: finops/national-invasive-species-information-center-finops.yml
- group: auth
  href: https://artifacts.apis.io/national-invasive-species-information-center/security/national-invasive-species-information-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-invasive-species-information-center-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invasivespeciesinfo.gov/
created: '2024-12-03'
description: National Invasive Species Information Center (NISIC) is the gateway to invasive species information covering federal, state, local, and international sources. Invasive species are plants, animals, or pathogens that are non-native to the ecosystem under consideration, and whose introduction causes or is likely to cause harm.
finops:
- has_sources: false
  method: generated
  name: National Invasive Species Information Center Finops
  primary_unit: request
  service_category: API
  slug: national-invasive-species-information-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-invasive-species-information-center.png
layout: provider
modified: '2026-04-28'
name: National Invasive Species Information Center
nav: Providers
network: true
overview: National Invasive Species Information Center is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Environment, Federal Government, and Invasive Species.
plans:
- name: National Invasive Species Information Center Plans Pricing
  plan_count: 3
  slug: national-invasive-species-information-center-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: National Invasive Species Information Center Rate Limits
  slug: national-invasive-species-information-center-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-invasive-species-information-center/national-invasive-species-information-center-2026-06-20T190030.png
security:
- kind: domain-security
  name: National Invasive Species Information Center Domain Security
  slug: national-invasive-species-information-center-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: national-invasive-species-information-center
tags:
- Environment
- Federal Government
- Invasive Species
website: https://www.invasivespeciesinfo.gov/
---
