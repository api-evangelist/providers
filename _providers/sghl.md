---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/sghl/hosts/sghl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sghl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sghl/security/sghl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sghl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sghl.com.au/
- group: operate
  title: ''
  type: Contact
  url: https://sghl.com.au/contact
- group: company
  title: ''
  type: InvestorRelations
  url: https://sghl.com.au/investor-centre/introduction
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sghl.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sghl.com.au/terms
- group: commercial
  href: https://artifacts.apis.io/sghl/terms/sghl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sghl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sghl/privacy/sghl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sghl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sghl/eligibility/sghl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sghl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sghl/data-license/sghl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sghl-data-license.yml
created: '2026-10-22'
description: 'SGH Ltd (ASX:SGH) is an Australian diversified operating company with market-leading businesses across industrial services, energy and media. In industrial services it owns WesTrac (the sole authorised Caterpillar dealer in WA and NSW/ACT), Boral (construction materials), Coates (equipment hire) and Allight (mobile lighting and power); in energy it wholly owns SGH Energy and holds 30.0% of Beach Energy; in media it holds 20.1% of Southern Cross Media. Its corporate site sghl.com.au publishes no developer portal, API documentation or public API. Surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://sghl.com.au/apple-touch-icon.png
layout: provider
modified: '2026-10-22'
name: SGH Ltd
nav: Providers
network: true
overview: SGH Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Australia, Industrial Services, Energy, and Construction Materials.
plans:
- name: SGH Ltd Plans Pricing
  plan_count: 0
  slug: sghl-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: SGH Ltd Rate Limits
  slug: sghl-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sghl/sghl-2026-11-03T143101.png
security:
- kind: domain-security
  name: SGH Ltd Domain Security
  slug: sghl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sghl
tags:
- Company
- Australia
- Industrial Services
- Energy
- Construction Materials
- Equipment Hire
- Media
- ASX Listed
website: https://sghl.com.au/
---
