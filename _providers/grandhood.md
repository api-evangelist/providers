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
  url: https://www.grandhood.dk/blog
- group: auth
  href: https://artifacts.apis.io/grandhood/security/grandhood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grandhood-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grandhood.dk/en/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grandhood.dk/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://firma.grandhood.dk/tilmeld/tilmeld-firma
- group: start
  title: ''
  type: Login
  url: https://firma.grandhood.dk/log-ind
- group: operate
  title: ''
  type: Support
  url: https://www.grandhood.dk/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grandhood.dk/gdpr/vilkar-og-dokumenter
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grandhood.dk/gdpr/vilkar-og-dokumenter
- group: company
  title: ''
  type: About
  url: https://www.grandhood.dk/en/our-vision
created: '2026-07-17'
description: Grandhood is a Danish digital pension provider that lets companies set up and run a modern workplace (company) pension scheme entirely online, without the traditional adviser meetings and paperwork. Employers register with MitID, invite employees, and activate a plan; employees enroll, get built-in digital pension counselling, choose an investment profile, consolidate scattered pension savings, and see real-time savings, returns, and insurance coverage in the Grandhood mobile app. Pensions bundle both long-term savings and present-day insurance protection. Pricing is a simple fixed monthly amount per employee (65-95 DKK/month) plus investment costs, with no deposit-percentage fees and free pension advice. The underlying pension administration is backed by Velliv, Denmark's third-largest pension company. Grandhood is based in Copenhagen (Esplanaden 14B, 1263 København K; CVR 44147750) and is a portfolio company of Speedinvest. Grandhood publishes consumer web and mobile-app products;
  it does not currently expose a public developer API, SDKs, or developer documentation.
image: https://firma.grandhood.dk/resources/themes/grandhood/integration/apple/icon.png
layout: provider
modified: '2026-10-06'
name: Grandhood
nav: Providers
network: true
overview: 'Grandhood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pensions, Retirement, Fintech, and Insurance.


  Grandhood''s developer surface includes engineering blog, pricing, signup flow, support, and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grandhood/grandhood-2026-07-25T220222.png
security:
- kind: domain-security
  name: Grandhood Domain Security
  slug: grandhood-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grandhood
tags:
- Company
- Pensions
- Retirement
- Fintech
- Insurance
- Savings
- Denmark
- Workplace Benefits
website: https://www.grandhood.dk/en/home
---
