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
  type: Website
  url: https://azura.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.azura.xyz/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.azura.xyz/
- group: operate
  title: ''
  type: Support
  url: https://docs.azura.xyz/
- group: company
  title: ''
  type: Blog
  url: https://azura.xyz/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azura.xyz/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://azura.xyz/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.azura.xyz/
- group: start
  title: ''
  type: Login
  url: https://app.azura.xyz/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/azuratrade
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/azuratrade
- group: other
  title: ''
  type: Telegram
  url: https://t.me/azuratrade
- group: agent
  href: https://artifacts.apis.io/azura/well-known/azura-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azura-well-known.yml
- group: auth
  href: https://artifacts.apis.io/azura/security/azura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azura-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/azura/terms/azura-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azura-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azura/privacy/azura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azura/eligibility/azura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azura-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azura/ai-preferences/azura-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azura-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azura/data-license/azura-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azura-data-license.yml
created: '2026-07-17'
description: Azura is an onchain trading platform that lets users trade any onchain asset priced in USD without managing wallets, bridging assets, or paying gas fees. Under the tagline "If it's onchain, it's on Azura," the app offers cross-chain token swaps across multiple blockchains in a single transaction, spot trading with multiple order types, token discovery and analysis, portfolio and PnL tracking, a referral system, and an Azurite rewards program, all with zero platform trading fees. Smart-contract interactions are algorithmically security-audited. Azura is a consumer-facing DeFi product (web app at app.azura.xyz) backed by Initialized Capital; it publishes user documentation and a blog but does not currently expose a public developer API, SDK, or specification surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/azura.png
layout: provider
modified: '2026-07-18'
name: Azura
nav: Providers
network: true
overview: 'Azura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Cryptocurrency, Blockchain, and Trading.


  Azura''s developer surface includes documentation, support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/azura/azura-2026-07-25T202329.png
security:
- kind: domain-security
  name: Azura Domain Security
  slug: azura-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: azura
tags:
- Company
- DeFi
- Cryptocurrency
- Blockchain
- Trading
- Onchain
- Token Swap
- Cross-Chain
- Fintech
website: https://azura.xyz/
---
