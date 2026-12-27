---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/arq/security/arq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arqfinance.com
- group: operate
  title: ''
  type: Support
  url: https://help.arqfinance.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.arqfinance.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.arqfinance.com/en-MX/blog
- group: start
  title: ''
  type: SignUp
  url: https://join.arqfinance.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arqfinance.com/en-MX/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arqfinance.com/en-MX/legal
- group: other
  href: https://artifacts.apis.io/arq/privacy/arq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arq-privacy-policy.yml
created: '2026-07-17'
description: Arq (formerly DolarApp) is a Latin American cross-border fintech app that gives travelers, investors, and professionals digital dollar and digital euro accounts at real market rates without hidden fees. Founded in 2021, the mobile-first platform offers currency conversion, a borderless payment card, global accounts to send and receive international payments, bill payment, PIX transfers, stock and ETF investing, and high-yield Trade and Save accounts, plus ARQ Premium and Prestige tiers. Arq raised $70M from Sequoia Capital and Founders Fund and serves over 2 million users across the Americas. Arq is a consumer mobile product and does not publish a public API or developer portal; this profile captures its verified public identity and web surface for the API Evangelist network.
image: https://www.arqfinance.com/og-image-en.png
layout: provider
modified: '2026-07-18'
name: Arq
nav: Providers
network: true
overview: 'Arq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Payments, and Cross-Border Payments.


  Arq''s developer surface includes support, engineering blog, signup flow, and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arq/arq-2026-07-25T201245.png
security:
- kind: domain-security
  name: Arq Domain Security
  slug: arq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arq
tags:
- Company
- Fintech
- Financial Services
- Payments
- Cross-Border Payments
- Stablecoins
- Digital Wallet
- Banking
- Investing
- Latin America
- Mexico
website: https://www.arqfinance.com
---
