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
api_count: 1
apis:
- description: 'Zebec''s developer platform is delivered as first-party TypeScript SDKs that interact with Zebec''s on-chain streaming, payroll, card, staking, vault, DAO and cross-chain bridge programs across Solana, '
  name: Zebec Developer SDKs
  slug: zebec-developer-sdks
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.zebec.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zebec.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zebec.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zebec.io/getting-started.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zebec-protocol
- group: company
  title: ''
  type: Blog
  url: https://medium.com/zebec-protocol
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zebec.io
- group: auth
  title: ''
  type: Compliance
  url: https://zebec.io/compliance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zebec.io/superapp-terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/jfmmF32aY5
- group: build
  href: https://artifacts.apis.io/zebec/packages/zebec-packages.yml
  title: ''
  type: SDKs
  url: packages/zebec-packages.yml
- group: build
  href: https://artifacts.apis.io/zebec/packages/zebec-packages.yml
  title: ''
  type: Packages
  url: packages/zebec-packages.yml
- group: design
  href: https://artifacts.apis.io/zebec/components/zebec-components.yml
  title: ''
  type: Components
  url: components/zebec-components.yml
- group: agent
  href: https://artifacts.apis.io/zebec/llms/zebec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zebec-llms.txt
- group: agent
  href: https://artifacts.apis.io/zebec/well-known/zebec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zebec-well-known.yml
- group: design
  href: https://artifacts.apis.io/zebec/lifecycle/zebec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zebec-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/zebec/security/zebec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zebec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zebec/security/zebec-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zebec-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/zebec/terms/zebec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zebec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zebec/compliance/zebec-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zebec-compliance.yml
- group: other
  href: https://artifacts.apis.io/zebec/eligibility/zebec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zebec-eligibility.yml
created: '2026-07-17'
description: Zebec is a blockchain-based financial infrastructure network that has been building decentralized payments rails since 2021, best known for real-time streaming payments and payroll. Zebec lets money move continuously by the second rather than in discrete transactions, powering stablecoin payroll, crypto debit cards (Silver, Carbon and Black cards), cross-chain bridging, multisig treasury "Safe" management, staking, and a Web3 Super App. The developer surface is delivered as first-party TypeScript SDKs published to npm under the @zebec-fintech, @zebec-protocol and @zebec-network scopes, spanning Solana (SVM), EVM chains, BNB, NEAR, Stellar, Sui and a cross-chain Wormhole bridge, plus card-purchase SDKs and shared core utilities. Zebec reports over $500M in annual payroll volume, 250+ enterprise clients, 50K+ monthly users and 20+ integrated blockchains with 150+ supported tokens.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zebec.png
layout: provider
modified: '2026-07-21'
name: Zebec
nav: Providers
network: true
overview: 'Zebec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payroll, Blockchain, and Cryptocurrency.


  Zebec''s developer surface includes documentation, getting-started guide, engineering blog, support, and 17 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 19.5
      score: 10.7
      weight: 0.15
    base: 25.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.69
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 23.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zebec/zebec-2026-09-02T171504.png
security:
- kind: domain-security
  name: Zebec Domain Security
  slug: zebec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zebec Trust Center
  slug: zebec-trust-center
  summary_line: SOC 2 (SOC II report by an independent auditor)
slug: zebec
tags:
- Company
- Payments
- Payroll
- Blockchain
- Cryptocurrency
- Streaming Payments
- Web3
- DeFi
- SDK
- Stablecoins
- Solana
- Cards
website: https://www.zebec.io/
---
