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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fomo/security/fomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fomo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fomo.family
- group: company
  title: ''
  type: Blog
  url: https://fomo.family/blog
- group: operate
  title: ''
  type: Support
  url: https://fomo.family/answers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fomo.family/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fomo.family/terms
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/us/app/fomo-never-miss-out/id6741115427
- group: commercial
  href: https://artifacts.apis.io/fomo/terms/fomo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fomo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fomo/privacy/fomo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fomo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fomo/eligibility/fomo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fomo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fomo/data-license/fomo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fomo-data-license.yml
created: '2026-07-17'
description: fomo (FOMO Labs Inc.) is a social-first cryptocurrency trading platform available as a mobile app and web platform. It lets mainstream retail investors trade memecoins, altcoins, and stablecoins across multiple blockchains without managing wallets, paying gas fees, or transferring assets manually, wrapping on-chain trading in a social layer where users discover tokens, follow top traders, view real-time buy alerts, copy trades, and compete on leaderboards. Onboarding is quick with Apple Pay funding, and trading is multichain and gasless. Founded in 2025 by former Deutsche Bank and dYdX team members (CEO Paul Erlanger, Se Yong Park, Prashan Dharmasena), the New York company reports 500,000+ active traders, 625,000+ total users, and $4B+ in trading volume. In June 2026 it raised a $75M Series B led by Index Ventures with Union Square Ventures and Benchmark at a $550M valuation. fomo is a consumer-facing product and does not publish a public developer API, SDKs, or API documentation;
  this API Evangelist profile captures its company identity and domain-security posture.
image: https://fomo.family/images/og-image.png
layout: provider
modified: '2026-07-19'
name: fomo
nav: Providers
network: true
overview: 'fomo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Trading, and Social Trading.


  fomo''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 20.6
      score: 13.0
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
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
    developer_ergonomics: 7.1
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fomo/fomo-2026-07-25T214911.png
security:
- kind: domain-security
  name: fomo Domain Security
  slug: fomo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fomo
tags:
- Company
- Fintech
- Cryptocurrency
- Trading
- Social Trading
- Web3
- Blockchain
- Mobile
website: https://fomo.family
---
