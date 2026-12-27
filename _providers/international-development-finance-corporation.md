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
- description: DFC publishes transaction-level data on its development finance activities including loans, political risk insurance, and equity investments. Data is released as downloadable CSV/Excel datasets rather
  name: DFC Transaction Data
  slug: dfc-transaction-data
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/international-development-finance-corporation/plans/international-development-finance-corporation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/international-development-finance-corporation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/international-development-finance-corporation/rate-limits/international-development-finance-corporation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/international-development-finance-corporation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/international-development-finance-corporation/finops/international-development-finance-corporation-finops.yml
  title: ''
  type: FinOps
  url: finops/international-development-finance-corporation-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dfc.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/international-development-finance-corporation/security/international-development-finance-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/international-development-finance-corporation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dfcgov
- group: company
  title: ''
  type: Website
  url: https://www.dfc.gov
- group: other
  title: ''
  type: Open Data
  url: https://www.dfc.gov/our-impact/dfc-transaction-data
- group: operate
  title: ''
  type: Contact
  url: https://www.dfc.gov/who-we-are/contact-us
created: '2024-12-03'
description: The United States International Development Finance Corporation (DFC) is a development finance institution and agency of the United States federal government. DFC invests in development projects primarily in lower and middle-income countries, providing secure private investment opportunities for emerging markets. DFC does not currently expose a public developer API portal; transaction-level data is published as downloadable datasets.
finops:
- has_sources: false
  method: generated
  name: International Development Finance Corporation Finops
  primary_unit: request
  service_category: API
  slug: international-development-finance-corporation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/international-development-finance-corporation.png
layout: provider
modified: '2026-10-06'
name: International Development Finance Corporation
nav: Providers
network: true
overview: International Development Finance Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Development Finance, Emerging Markets, Federal Government, Investment, and Open Data.
plans:
- name: International Development Finance Corporation Plans Pricing
  plan_count: 3
  slug: international-development-finance-corporation-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: International Development Finance Corporation Rate Limits
  slug: international-development-finance-corporation-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 9.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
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
screenshot: https://apis.io/screenshots/international-development-finance-corporation/international-development-finance-corporation-2026-06-20T183455.png
security:
- kind: domain-security
  name: International Development Finance Corporation Domain Security
  slug: international-development-finance-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: international-development-finance-corporation
tags:
- Development Finance
- Emerging Markets
- Federal Government
- Investment
- Open Data
website: https://www.dfc.gov
---
