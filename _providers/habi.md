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
  href: https://artifacts.apis.io/habi/security/habi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://habi.co
- group: company
  title: ''
  type: Blog
  url: https://habi.co/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://centro-ayuda.habi.co/hc/es-419
- group: commercial
  title: ''
  type: TermsOfService
  url: https://habi.co/terminosycondiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://6215805.hs-sites.com/aviso-de-privacidad
- group: commercial
  href: https://artifacts.apis.io/habi/terms/habi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/habi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/habi/privacy/habi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/habi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/habi/eligibility/habi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/habi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/habi/data-license/habi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/habi-data-license.yml
created: '2026-07-17'
description: Habi is a Colombian real estate technology company (proptech) that operates as a direct home buyer and seller — an iBuyer model where Habi itself purchases apartments in cash, typically within 10 days, rather than acting as a traditional agency. It operates across Bogota, Medellin, Cali, Barranquilla and 20+ Colombian cities and is expanding into Mexico. Products include Habimetro (an online property valuation simulator), property listings and search, Habi Credit (mortgage financing), Habi Inmobiliaria (assisted longer-term sales), and an allied-agent partner network. The company reports 40,000+ families served, 4,000+ allied real estate agents, and 550+ real estate experts. Backed by Homebrew. This profile was added to the API Evangelist network and enriched from Habi's public surface; the company publishes no public developer API.
image: https://d1dp0u2gg0hzcd.cloudfront.net/favicon_CO.png
layout: provider
modified: '2026-07-19'
name: Habi
nav: Providers
network: true
overview: 'Habi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, iBuyer, and Colombia.


  Habi''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/habi/habi-2026-07-25T220508.png
security:
- kind: domain-security
  name: Habi Domain Security
  slug: habi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: habi
tags:
- Company
- PropTech
- Real Estate
- iBuyer
- Colombia
- Mexico
- Mortgage
- Home Buying
website: https://habi.co
---
