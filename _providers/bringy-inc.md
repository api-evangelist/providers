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
  href: https://artifacts.apis.io/bringy-inc/security/bringy-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bringy-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bringy.com
- group: company
  title: ''
  type: Blog
  url: https://bringy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://api.whatsapp.com/send?phone=201066636111
created: '2026-07-17'
description: 'Bringy, Inc. is a digital insurance brokerage operating in Egypt, founded in 2019 and licensed by the Egyptian Financial Regulatory Authority (FRA License #100). Through its website and iOS/Android mobile apps, Bringy lets consumers compare, select, purchase, and manage insurance policies online, positioning itself as a digital insurance advisor that guides customers from policy selection through claims and compensation. Coverage lines include car, business, medical, personal-accident, and home insurance, with payment via Visa, Mastercard, Meeza, mobile wallets, and installment providers (ValU, Sympl, Souhoola). Bringy was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. It publishes a consumer marketing site and blog but no public developer API, SDKs, or developer documentation at this time.'
image: https://bringy.com/images/bringy-app-logo-b6ace5dccf93393959db92fb24bf6df1.png?vsn=d
layout: provider
modified: '2026-07-18'
name: Bringy
nav: Providers
network: true
overview: 'Bringy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Financial Services, and Insurance Brokerage.


  Bringy''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bringy-inc/bringy-inc-2026-07-25T203910.png
security:
- kind: domain-security
  name: Bringy Domain Security
  slug: bringy-inc-domain-security
  summary_line: TLSv1.3
slug: bringy-inc
tags:
- Company
- Insurance
- Insurtech
- Financial Services
- Insurance Brokerage
- Fintech
- Egypt
- Consumer
website: https://bringy.com
---
