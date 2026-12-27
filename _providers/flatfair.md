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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.flatfair.co.uk/rss.xml
- group: auth
  href: https://artifacts.apis.io/flatfair/security/flatfair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatfair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flatfair.co.uk
- group: operate
  title: ''
  type: Support
  url: https://help.flatfair.co.uk/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://blog.flatfair.co.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flatfair.co.uk/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flatfair.co.uk/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.flatfair.co.uk/
- group: commercial
  href: https://artifacts.apis.io/flatfair/terms/flatfair-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flatfair-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flatfair/privacy/flatfair-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flatfair-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flatfair/eligibility/flatfair-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flatfair-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flatfair/data-license/flatfair-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flatfair-data-license.yml
created: '2026-07-17'
description: flatfair is a UK-based tenancy deposit platform for letting agents, landlords, and Build-to-Rent operators, offering deposit alternatives and deposit administration products. Its products include No Deposit (tenants pay 28% of one month's rent plus VAT instead of a five-week cash deposit), Deposits, Unlock Deposits, Deposit Boost, tenant Referencing, and Tenant Guarantor. flatfair is used by more than 850 agents and Build-to-Rent operators to reduce move-in friction and cut deposit administration time by around 60 minutes per tenancy. The company operates a web application for agents and tenants but does not publish a public developer API, SDK, or developer portal.
image: https://www.flatfair.co.uk/hubfs/website-theme/flatfair_logo.svg
layout: provider
modified: '2026-10-06'
name: flatfair
nav: Providers
network: true
overview: 'flatfair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, PropTech, Rentals, and Deposits.


  flatfair''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flatfair/flatfair-2026-07-25T214720.png
security:
- kind: domain-security
  name: flatfair Domain Security
  slug: flatfair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flatfair
tags:
- Company
- Fintech
- PropTech
- Rentals
- Deposits
- Tenancy
- Real Estate
- United Kingdom
website: https://flatfair.co.uk
---
