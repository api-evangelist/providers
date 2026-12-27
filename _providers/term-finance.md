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
  url: https://www.term.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.term.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.term.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.term.finance/latest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/term-finance
- group: company
  title: ''
  type: Blog
  url: https://term.finance/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/cFVMQNHRsx
- group: other
  title: ''
  type: Application
  url: https://app.term.finance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.term.finance/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.term.finance/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/term-finance/llms/term-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/term-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/term-finance/security/term-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/term-finance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/term-finance/terms/term-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/term-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/term-finance/privacy/term-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/term-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/term-finance/eligibility/term-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/term-finance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/term-finance/data-license/term-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/term-finance-data-license.yml
created: '2026-07-17'
description: Term Finance is a noncustodial, fixed-rate lending and borrowing protocol for crypto assets, modeled on the tri-party repo arrangements common in traditional finance (TradFi). Liquidity suppliers and takers are matched through a weekly blind double-auction that aggregates bids and offers into a single market-clearing rate, while collateral backing each loan sits in isolated, non-rehypothecatable smart contracts known as repoLockers. The protocol is deployed across Ethereum, Avalanche, Base, BNB Smart Chain and Plasma, and its Solidity contracts have been audited by Sigma Prime, Runtime Verification, Dedaub and Certora. Term Finance is developer-facing primarily through on-chain smart contracts and a Solidity API reference rather than a hosted REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/term-finance.png
layout: provider
modified: '2026-07-21'
name: Term Finance
nav: Providers
network: true
overview: 'Term Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Lending, Fixed Rate, and Blockchain.


  Term Finance''s developer surface includes documentation, API reference, engineering blog, support, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.2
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
screenshot: https://apis.io/screenshots/term-finance/term-finance-2026-09-02T163131.png
security:
- kind: domain-security
  name: Term Finance Domain Security
  slug: term-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: term-finance
tags:
- Company
- DeFi
- Lending
- Fixed Rate
- Blockchain
- Ethereum
- Smart Contracts
- Auctions
- Repo
website: https://www.term.finance/
---
