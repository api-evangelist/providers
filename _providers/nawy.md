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
- group: auth
  href: https://artifacts.apis.io/nawy/security/nawy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nawy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nawy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nawy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.nawy.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nawy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nawy.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/nawy/terms/nawy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nawy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nawy/privacy/nawy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nawy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nawy/eligibility/nawy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nawy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nawy/ai-preferences/nawy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nawy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nawy/data-license/nawy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nawy-data-license.yml
created: '2026-07-17'
description: Nawy is an Egyptian proptech real estate marketplace that lets users buy, sell, rent, and invest in premium property across Egypt, listing 15,000+ properties and 800+ compounds with search, virtual tours, mortgage financing, and its "Nawy Now" instant-purchase and part-exchange offerings. It operates a consumer-facing web and mobile marketplace connecting buyers, sellers, and developers; it was surfaced as a portfolio company of Partech and added to the API Evangelist network. No public developer program, API documentation, or partner integration surface is published as of this enrichment pass.
image: https://nawy.com/assets/images/common/favicon.webp
layout: provider
modified: '2026-07-20'
name: Nawy
nav: Providers
network: true
overview: 'Nawy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Real Estate, PropTech, and Egypt.


  Nawy''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nawy/nawy-2026-08-07T184742.png
security:
- kind: domain-security
  name: Nawy Domain Security
  slug: nawy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nawy
tags:
- Company
- Marketplace
- Real Estate
- PropTech
- Egypt
- Property
- Mortgage
website: https://www.nawy.com/
---
