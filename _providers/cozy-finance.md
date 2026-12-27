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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Cozy-Finance/cozy-developer-guides/issues
- group: company
  title: ''
  type: Website
  url: https://www.cozy.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://csm-docs.cozy.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://csm-docs.cozy.finance/developer-guides/creating-a-safety-module
- group: start
  title: ''
  type: GettingStarted
  url: https://csm-docs.cozy.finance/user-guides/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.cozy.finance/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cozy-Finance
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Cozy-Finance/cozy-developer-guides
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/3HWthTMHDd
- group: start
  title: ''
  type: SignUp
  url: https://earn.cozy.finance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cozy.finance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cozy.finance/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cozyfinance
- group: agent
  href: https://artifacts.apis.io/cozy-finance/llms/cozy-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cozy-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/cozy-finance/security/cozy-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cozy-finance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cozy-finance/terms/cozy-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cozy-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cozy-finance/privacy/cozy-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cozy-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cozy-finance/eligibility/cozy-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cozy-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cozy-finance/ai-preferences/cozy-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cozy-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cozy-finance/data-license/cozy-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cozy-finance-data-license.yml
created: '2026-07-17'
description: Cozy Finance is a decentralized finance (DeFi) risk-management protocol that helps onchain protocols unlock safety-seeking capital through composable, institutional-grade coverage. Its Cozy Safety Module (CSM) lets teams deploy onchain safety modules, rewards managers, and controllers that backstop capital against security incidents and market risk, using mechanisms such as tranching (junior/senior yield), reserves, and market-based protection contracts. The protocol is used by teams around protocols such as Euler, Lido, and Aave, and is backed by Polychain Capital, Electric Capital, Dragonfly, and Coinbase Ventures. The integration surface is Solidity smart contracts documented at csm-docs.cozy.finance, with TypeScript / ethers.js developer guides; there is no REST or HTTP API.
image: https://cdn.prod.website-files.com/692662abd0c5660ff12f5cee/692670cd1c3997f9bb6207b8_Logo.svg
layout: provider
modified: '2026-07-18'
name: Cozy Finance
nav: Providers
network: true
overview: 'Cozy Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Risk Management, Smart Contracts, and Ethereum.


  Cozy Finance''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 16.6
      score: 11.7
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cozy-finance/cozy-finance-2026-07-25T210624.png
security:
- kind: domain-security
  name: Cozy Finance Domain Security
  slug: cozy-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cozy-finance
tags:
- Company
- DeFi
- Risk Management
- Smart Contracts
- Ethereum
- Insurance
- Blockchain
- Web3
website: https://www.cozy.finance/
---
