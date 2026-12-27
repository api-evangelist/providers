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
  url: https://www.3jane.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.3jane.xyz
- group: docs
  title: Smart Contract Addresses (Ethereum Mainnet)
  type: APIReference
  url: https://docs.3jane.xyz/developers/addresses
- group: start
  title: Supply USDC
  type: GettingStarted
  url: https://docs.3jane.xyz/usd3-susd3/supply-usdc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3jane-protocol
- group: start
  title: Launch App
  type: SignUp
  url: https://app.3jane.xyz/farm
- group: operate
  title: Discord
  type: Support
  url: https://discord.com/invite/xzfNggwBjH
- group: company
  title: Mirror
  type: Blog
  url: https://mirror.xyz/0x763E83224239b339788c36652EFA9f40107EFf2C
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/3janexyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.3jane.xyz/pdf/terms-of-service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.3jane.xyz/pdf/policy.pdf
- group: other
  title: ''
  type: Whitepaper
  url: https://www.3jane.xyz/pdf/whitepaper.pdf
- group: operate
  title: ''
  type: FAQ
  url: https://docs.3jane.xyz/resources/faq
- group: other
  title: Security Audits
  type: Audits
  url: https://docs.3jane.xyz/resources/audits
- group: agent
  href: https://artifacts.apis.io/3jane/llms/3jane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3jane-llms.txt
- group: agent
  href: https://artifacts.apis.io/3jane/well-known/3jane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3jane-well-known.yml
- group: auth
  href: https://artifacts.apis.io/3jane/security/3jane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3jane-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/3jane/terms/3jane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3jane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3jane/privacy/3jane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3jane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3jane/eligibility/3jane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3jane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/3jane/ai-preferences/3jane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/3jane-ai-preferences.yml
created: '2026-07-17'
description: 3Jane is an Ethereum-mainnet credit-based money market that issues algorithmic, real-time uncollateralized USDC credit lines underwritten against verifiable financial proofs rather than on-chain collateral. Its 3CA credit-assessment algorithm and Jane Score combine on-chain history with off-chain signals (bank data via Plaid, VantageScore/credit metadata, zkTLS proofs via Reclaim Protocol and EigenLayer). Capital suppliers deposit USDC to mint USD3, a yieldcoin with a senior claim on interest repayments, or stake it for sUSD3, a junior tranche that earns levered yield while absorbing first losses. Backing comes from Fintech Credit Conduits (warehouse loans and forward-flow programs for U.S. fintech lenders) and Crypto Credit Lines. The protocol is governed by a timelock and multisig and coordinated by the JANE token. 3Jane raised a $5.2M seed round led by Paradigm, with Coinbase Ventures and Wintermute Ventures participating.
image: https://3jane.xyz/og-image.png
layout: provider
modified: '2026-07-17'
name: 3Jane
nav: Providers
network: true
overview: '3Jane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Defi, DeFi, Lending, and Credit.


  3Jane''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, FAQ, and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.4
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 20.4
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
screenshot: https://apis.io/screenshots/3jane/3jane-2026-07-25T181152.png
security:
- kind: domain-security
  name: 3Jane Domain Security
  slug: 3jane-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 3jane
tags:
- Company
- Crypto Defi
- DeFi
- Lending
- Credit
- Uncollateralized Lending
- Stablecoins
- Money Market
- Ethereum
- Yield
website: https://www.3jane.xyz
---
