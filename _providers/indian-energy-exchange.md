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
  type: Blog
  url: https://www.iexindia.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.iexindia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iexindia.com/terms-of-uses
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iexindia.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/indian-energy-exchange/security/indian-energy-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indian-energy-exchange-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/indian-energy-exchange/terms/indian-energy-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/indian-energy-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/indian-energy-exchange/privacy/indian-energy-exchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indian-energy-exchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/indian-energy-exchange/eligibility/indian-energy-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/indian-energy-exchange-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/indian-energy-exchange/data-license/indian-energy-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/indian-energy-exchange-data-license.yml
created: '2026-07-17'
description: Indian Energy Exchange (IEX) is India's largest electricity trading platform, operating a nationwide automated exchange for the physical delivery of electricity, renewable energy, and certificates. IEX runs Day-Ahead, Real-Time, Term-Ahead, Renewable Energy Certificate and Energy Saving Certificate market segments, matching buy and sell bids across a member network of distribution utilities, industrial and commercial consumers, and power generators. For members with sophisticated trading needs IEX offers a members-only trading API (currently for the iDAM and RTM segments) supporting order placement, trade-data retrieval and real-time monitoring for automated and high-frequency trading; access is provisioned to registered members rather than published as a public developer portal. Surfaced as a portfolio company and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/indian-energy-exchange.png
layout: provider
modified: '2026-10-06'
name: Indian Energy Exchange
nav: Providers
network: true
overview: 'Indian Energy Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Power Trading, and Exchange.


  Indian Energy Exchange''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indian-energy-exchange/indian-energy-exchange-2026-07-25T222308.png
security:
- kind: domain-security
  name: Indian Energy Exchange Domain Security
  slug: indian-energy-exchange-domain-security
  summary_line: TLSv1.3 · DMARC
slug: indian-energy-exchange
tags:
- Company
- Energy
- Electricity
- Power Trading
- Exchange
- Marketplace
- Renewable Energy
- Trading
- India
website: https://www.iexindia.com/
---
