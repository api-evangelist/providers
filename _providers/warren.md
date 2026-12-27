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
  href: https://artifacts.apis.io/warren/security/warren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warren.com.br
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warrenbrasil
- group: company
  title: ''
  type: Blog
  url: https://warren.com.br/magazine
- group: operate
  title: ''
  type: Support
  url: https://faq.warren.com.br
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3.us-east-1.amazonaws.com/compliance.prd.warren.com.br/politica-privacidade.pdf
created: '2026-07-17'
description: Warren (Warren Investimentos e Gestao Patrimonial) is a Brazilian digital wealth-management and investment platform founded in 2017 and based in Porto Alegre. Regulated by Brazil's Central Bank, the CVM securities commission, and ANBIMA, Warren offers a goals-based, fee-only model spanning managed portfolios, ETFs, fixed income, global stocks, gold and crypto, private pension plans, life insurance, currency exchange, and business (PJ) accounts, plus a Warren for Business platform for investment professionals. It is backed by QED Investors, Ribbit Capital, and Citi Ventures. As of this enrichment pass Warren exposes no public developer API, documentation portal, or first-party SDK; its GitHub organization (warrenbrasil) contains internal engineering tooling and courseware rather than a consumer-facing API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warren.png
layout: provider
modified: '2026-07-21'
name: Warren
nav: Providers
network: true
overview: 'Warren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Wealth Management, and Financial Services.


  Warren''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/warren/warren-2026-09-02T170441.png
security:
- kind: domain-security
  name: Warren Domain Security
  slug: warren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: warren
tags:
- Company
- Fintech
- Investment
- Wealth Management
- Financial Services
- Investment Platform
- Brazil
website: https://warren.com.br
---
