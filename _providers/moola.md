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
  url: https://moola.market
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moola.market/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moola.market/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moolamarket
- group: agent
  href: https://artifacts.apis.io/moola/llms/moola-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moola-llms.txt
- group: operate
  title: ''
  type: Support
  url: http://discord.gg/NsphyqbESK
- group: start
  title: ''
  type: SignUp
  url: https://app.moola.market/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.moola.market/#/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.moola.market/#/privacy-policy
- group: auth
  href: https://artifacts.apis.io/moola/security/moola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moola-domain-security.yml
- group: other
  title: ''
  type: X
  url: https://twitter.com/moola_market
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moola-market
- group: commercial
  href: https://artifacts.apis.io/moola/terms/moola-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moola-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moola/privacy/moola-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moola-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moola/eligibility/moola-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moola-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moola/data-license/moola-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moola-data-license.yml
created: '2026-07-17'
description: 'Moola Market is a non-custodial, decentralized liquidity protocol on the Celo blockchain that democratizes access to yield and credit. Depositors earn compound interest that is paid by borrowers who take out over-collateralized loans, delegated loans, or flash loans. The protocol shares ancestry with the Aave v2 codebase, is open source and independently audited, and issues interest-bearing mTokens (mcUSD, mcEUR, mcREAL, mCELO) redeemable one-to-one for the underlying Celo stable assets. Moola is a smart-contract protocol rather than an HTTP API: developers integrate by calling on-chain contracts (deposit, withdraw, borrow, repay, flash loan) from a supported wallet. Backed by Polychain Capital.'
image: https://moola.market/assets/logo.svg
layout: provider
modified: '2026-07-20'
name: Moola
nav: Providers
network: true
overview: 'Moola is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Lending, Borrowing, and Yield.


  Moola''s developer surface includes documentation, support, signup flow, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.0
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
screenshot: https://apis.io/screenshots/moola/moola-2026-08-07T184233.png
security:
- kind: domain-security
  name: Moola Domain Security
  slug: moola-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moola
tags:
- Company
- DeFi
- Lending
- Borrowing
- Yield
- Flash Loans
- Celo
- Blockchain
- Smart Contracts
- Cryptocurrency
website: https://moola.market
---
