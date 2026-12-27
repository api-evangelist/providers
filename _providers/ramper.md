---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://ramper.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ramper.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ramper.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ramper.xyz/embedded-wallet-sdk/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.ramper.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ramper-xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.ramper.xyz/embedded-wallet-sdk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.ramper.xyz/embedded-wallet-sdk/privacy-policy
- group: build
  href: https://artifacts.apis.io/ramper/packages/ramper-packages.yml
  title: ''
  type: Packages
  url: packages/ramper-packages.yml
- group: build
  href: https://artifacts.apis.io/ramper/packages/ramper-packages.yml
  title: ''
  type: SDKs
  url: packages/ramper-packages.yml
- group: design
  href: https://artifacts.apis.io/ramper/components/ramper-components.yml
  title: ''
  type: Components
  url: components/ramper-components.yml
- group: auth
  href: https://artifacts.apis.io/ramper/authentication/ramper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ramper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ramper/security/ramper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ramper/llms/ramper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ramper-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ramper/terms/ramper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ramper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ramper/privacy/ramper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ramper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ramper/eligibility/ramper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ramper-eligibility.yml
created: '2026-07-17'
description: Ramper is a Web3 embedded-wallet and social-login platform that lets DApps onboard users with familiar Web2 credentials (Email, Google, Facebook, Apple, Twitter) and instantly create non-custodial, self-custody wallets with no seed phrases, browser extensions, or downloads. Its Embedded Wallet SDK ships as first-party npm packages for web (@ramper-v2/core, @ramper-v2/multi, @ramper/ethereum, @ramper/near, @ramper/terra, @ramper/chiliz, @ramper/viction), React Native mobile, Unity, and Telegram Mini Apps, and is compatible with ethers.js across EVM chains plus NEAR, Solana, BNB Chain, Sei, and Viction. Ramper also provides an embeddable WalletView (balances, transfers, transaction signing, fiat on-ramp) and a fiat NFT Checkout SDK. Developers integrate via an App ID / App Secret issued from the Developer Dashboard.
image: https://ramper.xyz/thumbnail.png
layout: provider
modified: '2026-07-20'
name: Ramper
nav: Providers
network: true
overview: 'Ramper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Wallets, Embedded Wallets, and Blockchain.


  Ramper''s developer surface includes documentation, getting-started guide, engineering blog, authentication, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 21.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ramper/ramper-2026-09-02T152843.png
security:
- kind: authentication
  name: Ramper Authentication
  slug: ramper-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Ramper Domain Security
  slug: ramper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ramper
tags:
- Company
- Web3
- Wallets
- Embedded Wallets
- Blockchain
- Social Login
- Authentication
- SDK
- NFT
- Cryptocurrency
- DeFi
website: https://ramper.xyz
---
