---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/hosts/royal-meteorological-institute-belgium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/royal-meteorological-institute-belgium-hosts.yml
- group: auth
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/security/royal-meteorological-institute-belgium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royal-meteorological-institute-belgium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meteo.be/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meteo.be/nl/diensten/algemene-voorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meteo.be/nl/legal/modal/legal_privacy_policy
- group: operate
  title: ''
  type: Support
  url: https://www.meteo.be/nl/over-het-kmi/contact
- group: commercial
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/terms/royal-meteorological-institute-belgium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/royal-meteorological-institute-belgium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/privacy/royal-meteorological-institute-belgium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/royal-meteorological-institute-belgium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/eligibility/royal-meteorological-institute-belgium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/royal-meteorological-institute-belgium-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/royal-meteorological-institute-belgium/data-license/royal-meteorological-institute-belgium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/royal-meteorological-institute-belgium-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: API documentation is behind a login page at https://app.meteo.be/
  evidence:
  - status: 200
    url: https://app.meteo.be/
  reason: customer-only-docs
  state: gated
created: '2026-10-28'
description: The Royal Meteorological Institute of Belgium (KMI) provides weather forecasts, climate data, and meteorological services for Belgium. It operates as a public scientific institute, offering open data on observations, forecasts, climate change analyses, and specialized services for government, businesses, and the public. The institute also publishes data portals and documentation for developers to access weather APIs and datasets.
image: https://www.meteo.be/frontend/img/general/logo-kmi--nl.svg?v20250829-1211
layout: provider
modified: '2026-10-28'
name: RMI Belgium WOW-BE
nav: Providers
network: true
overview: 'RMI Belgium WOW-BE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Climate, Meteorology, Belgium, and Public Sector.


  RMI Belgium WOW-BE''s developer surface includes support and 9 more developer resources.'
plans:
- name: RMI Belgium WOW-BE Plans Pricing
  plan_count: 0
  slug: royal-meteorological-institute-belgium-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: RMI Belgium WOW-BE Rate Limits
  slug: royal-meteorological-institute-belgium-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/royal-meteorological-institute-belgium/royal-meteorological-institute-belgium-2026-11-03T142439.png
security:
- kind: authentication
  name: RMI Belgium WOW-BE Authentication
  slug: royal-meteorological-institute-belgium-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: RMI Belgium WOW-BE Domain Security
  slug: royal-meteorological-institute-belgium-domain-security
  summary_line: TLSv1.3 · DMARC
slug: royal-meteorological-institute-belgium
tags:
- Weather
- Climate
- Meteorology
- Belgium
- Public Sector
website: https://meteo.be/
---
