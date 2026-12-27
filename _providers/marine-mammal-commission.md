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
- description: The Marine Mammal Commission provides science-based oversight of federal agency actions and domestic and international policies affecting the conservation of marine mammals and their ecosystems. The M
  name: Marine Mammal Commission
  slug: marine-mammal-commission
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/marine-mammal-commission/plans/marine-mammal-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marine-mammal-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marine-mammal-commission/rate-limits/marine-mammal-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marine-mammal-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marine-mammal-commission/finops/marine-mammal-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/marine-mammal-commission-finops.yml
- group: auth
  href: https://artifacts.apis.io/marine-mammal-commission/security/marine-mammal-commission-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marine-mammal-commission-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marine-mammal-commission/security/marine-mammal-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marine-mammal-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marine-mammal-commission
- group: company
  title: ''
  type: Website
  url: https://www.mmc.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.mmc.gov/about-the-commission/
created: '2024-12-03'
description: The Marine Mammal Commission is an independent agency of the U.S. federal government established by the Marine Mammal Protection Act of 1972. The Commission provides science-based oversight of federal agency actions and domestic and international policies affecting the conservation of marine mammals and their ecosystems.
finops:
- has_sources: false
  method: generated
  name: Marine Mammal Commission Finops
  primary_unit: request
  service_category: API
  slug: marine-mammal-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marine-mammal-commission.png
layout: provider
modified: '2026-04-28'
name: Marine Mammal Commission
nav: Providers
network: true
overview: 'Marine Mammal Commission is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Conservation, Federal Government, Marine Mammals, and Wildlife.


  Marine Mammal Commission''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Marine Mammal Commission Plans Pricing
  plan_count: 3
  slug: marine-mammal-commission-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Marine Mammal Commission Rate Limits
  slug: marine-mammal-commission-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 10.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.13
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marine-mammal-commission/marine-mammal-commission-2026-06-20T184947.png
security:
- kind: domain-security
  name: Marine Mammal Commission Domain Security
  slug: marine-mammal-commission-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Marine Mammal Commission Vulnerability Disclosure
  slug: marine-mammal-commission-vulnerability-disclosure
  summary_line: no policy recorded
slug: marine-mammal-commission
tags:
- Conservation
- Federal Government
- Marine Mammals
- Wildlife
website: https://www.mmc.gov
---
