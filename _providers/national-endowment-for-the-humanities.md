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
- description: Funded Project Query Form API exposing programmatic access to NEH grant records. Documentation is published as a PDF describing query parameters and response structure.
  name: NEH Funded Project Query API
  slug: funded-project-query
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/national-endowment-for-the-humanities/plans/national-endowment-for-the-humanities-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-endowment-for-the-humanities-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-endowment-for-the-humanities/rate-limits/national-endowment-for-the-humanities-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-endowment-for-the-humanities-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-endowment-for-the-humanities/finops/national-endowment-for-the-humanities-finops.yml
  title: ''
  type: FinOps
  url: finops/national-endowment-for-the-humanities-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.neh.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/national-endowment-for-the-humanities/security/national-endowment-for-the-humanities-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-endowment-for-the-humanities-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-endowment-for-the-humanities
- group: company
  title: ''
  type: Website
  url: https://www.neh.gov/
- group: other
  title: ''
  type: OpenData
  url: https://www.neh.gov/data
- group: other
  title: ''
  type: BulkData
  url: https://securegrants.neh.gov/open/data/
- group: operate
  title: ''
  type: Contact
  url: https://www.neh.gov/about/contact
created: '2024-12-03'
description: The National Endowment for the Humanities (NEH) is the nation's largest public funder of the humanities, which include history, philosophy, literature, language, ethics, law, archaeology, political theory, comparative religion, anthropology, sociology, and media and cultural studies. NEH does not publish a fully documented public REST API, but it offers a Funded Project Query Form API and bulk XML datasets covering all grants awarded since 1965, plus evaluator and panelist information from 1988 onward.
finops:
- has_sources: false
  method: generated
  name: National Endowment for the Humanities Finops
  primary_unit: request
  service_category: API
  slug: national-endowment-for-the-humanities-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-endowment-for-the-humanities.png
layout: provider
modified: '2026-10-06'
name: National Endowment for the Humanities
nav: Providers
network: true
overview: National Endowment for the Humanities is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Humanities, Grants, and Open Data.
plans:
- name: National Endowment for the Humanities Plans Pricing
  plan_count: 3
  slug: national-endowment-for-the-humanities-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: National Endowment for the Humanities Rate Limits
  slug: national-endowment-for-the-humanities-rate-limits
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.4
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
screenshot: https://apis.io/screenshots/national-endowment-for-the-humanities/national-endowment-for-the-humanities-2026-06-20T190014.png
security:
- kind: domain-security
  name: National Endowment for the Humanities Domain Security
  slug: national-endowment-for-the-humanities-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-endowment-for-the-humanities
tags:
- Federal Government
- Humanities
- Grants
- Open Data
website: https://www.neh.gov/
---
