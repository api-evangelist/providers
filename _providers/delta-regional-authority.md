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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/delta-regional-authority/plans/delta-regional-authority-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delta-regional-authority-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/delta-regional-authority/rate-limits/delta-regional-authority-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delta-regional-authority-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/delta-regional-authority/finops/delta-regional-authority-finops.yml
  title: ''
  type: FinOps
  url: finops/delta-regional-authority-finops.yml
- group: auth
  href: https://artifacts.apis.io/delta-regional-authority/security/delta-regional-authority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delta-regional-authority-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delta-regional-authority
- group: company
  title: ''
  type: Website
  url: https://www.dra.gov
- group: company
  title: ''
  type: News
  url: https://www.dra.gov/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.dra.gov/contact/
- group: other
  title: ''
  type: USAspending
  url: https://www.usaspending.gov/agency/delta-regional-authority
- group: company
  title: ''
  type: Blog
  url: https://dra.gov/feed/
created: '2024-12-03'
description: The Delta Regional Authority (DRA) is a federal-state partnership established in 2000 to promote and encourage economic development of the lower Mississippi River and Alabama Black Belt regions. DRA does not publish a public REST API; this profile indexes the public website, grants information, and program resources.
finops:
- has_sources: false
  method: generated
  name: Delta Regional Authority Finops
  primary_unit: request
  service_category: API
  slug: delta-regional-authority-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/delta-regional-authority.png
layout: provider
modified: '2026-07-25'
name: Delta Regional Authority
nav: Providers
network: true
overview: 'Delta Regional Authority is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Economic Development, Federal Government, Grants, Mississippi River, and Regional Authority.


  Delta Regional Authority''s developer surface includes product news, engineering blog, and 8 more developer resources.'
plans:
- name: Delta Regional Authority Plans Pricing
  plan_count: 3
  slug: delta-regional-authority-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Delta Regional Authority Rate Limits
  slug: delta-regional-authority-rate-limits
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.16
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delta-regional-authority/delta-regional-authority-2026-06-20T175906.png
security:
- kind: domain-security
  name: Delta Regional Authority Domain Security
  slug: delta-regional-authority-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delta-regional-authority
tags:
- Economic Development
- Federal Government
- Grants
- Mississippi River
- Regional Authority
- Rural Development
website: https://www.dra.gov
---
