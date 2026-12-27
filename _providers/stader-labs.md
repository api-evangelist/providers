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
- group: agent
  href: https://artifacts.apis.io/stader-labs/well-known/stader-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stader-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stader-labs/security/stader-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stader-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.staderlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.staderlabs.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stader-labs
- group: company
  title: ''
  type: Blog
  url: https://www.staderlabs.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://forum.staderlabs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.staderlabs.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.staderlabs.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/stader-labs/terms/stader-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stader-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stader-labs/privacy/stader-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stader-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stader-labs/eligibility/stader-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stader-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stader-labs/ai-preferences/stader-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stader-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stader-labs/data-license/stader-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stader-labs-data-license.yml
created: '2026-07-17'
description: Stader Labs is a non-custodial, smart-contract-driven liquid staking platform for Proof-of-Stake networks. It lets retail users, exchanges, and custodians stake crypto and receive tokenized liquid staking tokens (ETHx, MaticX, BNBx, NEARx and others) that stay usable across 40+ DeFi protocols while earning auto-compounding rewards, with no lock-up and no minimum stake. Stader operates as multi-chain middleware infrastructure across Ethereum, Polygon, BNB Chain, Hedera, Fantom, and NEAR, and its contracts have been audited by Sigma Prime, Halborn, Peckshield, Code4rena, and OtterSec. The project is on-chain and open source rather than a REST/OpenAPI provider; developer surface area is Solidity/Go/Rust smart contracts, node software, and CLI tooling on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stader-labs.png
layout: provider
modified: '2026-07-21'
name: Stader Labs
nav: Providers
network: true
overview: 'Stader Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Liquid Staking, and Blockchain.


  Stader Labs'' developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stader-labs/stader-labs-2026-09-02T160715.png
security:
- kind: domain-security
  name: Stader Labs Domain Security
  slug: stader-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stader-labs
tags:
- Company
- Cryptocurrency
- DeFi
- Liquid Staking
- Blockchain
- Staking
- Web3
- Ethereum
website: https://www.staderlabs.com/
---
