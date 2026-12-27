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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ithaca.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://porto.sh
- group: docs
  title: ''
  type: Documentation
  url: https://porto.sh/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://porto.sh/sdk
- group: company
  title: ''
  type: Blog
  url: https://ithaca.xyz/updates
- group: operate
  title: ''
  type: ChangeLog
  url: https://porto.sh/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ithacaxyz
- group: build
  href: https://artifacts.apis.io/ithaca/packages/ithaca-packages.yml
  title: ''
  type: SDKs
  url: packages/ithaca-packages.yml
- group: build
  href: https://artifacts.apis.io/ithaca/packages/ithaca-packages.yml
  title: ''
  type: Packages
  url: packages/ithaca-packages.yml
- group: agent
  href: https://artifacts.apis.io/ithaca/llms/ithaca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ithaca-llms.txt
- group: operate
  href: https://artifacts.apis.io/ithaca/changelog/ithaca-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/ithaca-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://porto.sh/contracts/security-and-bug-bounty
- group: auth
  href: https://artifacts.apis.io/ithaca/security/ithaca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ithaca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ithaca/security/ithaca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ithaca-domain-security.yml
created: '2026-07-17'
description: Ithaca is a crypto-infrastructure company (backed by Paradigm) building open-source developer tooling to accelerate the crypto frontier. Its flagship product, Porto, is a TypeScript SDK for passwordless authentication and payments on the web — letting applications and wallets create, manage, and interact with next-generation Ethereum accounts (keychains with passkeys, permissions, subscriptions, and native cross-chain interoperability) without passwords, extensions, seed phrases, or API keys. The stack also includes the Account smart contracts (Solidity), the Relay cross-chain transaction router and RPC server (Rust) for EIP-7702 accounts, and Odyssey, an experimental open-source Layer 2 testnet. The Ithaca team has since joined Tempo (tempo.xyz), and the Porto product is sunsetting on 2026-07-24 with users moving to porto.sh.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ithaca.png
layout: provider
modified: '2026-07-19'
name: Ithaca
nav: Providers
network: true
overview: 'Ithaca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Infrastructure, Ethereum, Authentication, and Payments.


  Ithaca''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 10 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 19.5
      score: 12.7
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ithaca/ithaca-2026-07-25T223010.png
security:
- kind: domain-security
  name: Ithaca Domain Security
  slug: ithaca-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Ithaca Vulnerability Disclosure
  slug: ithaca-vulnerability-disclosure
  summary_line: contact published
slug: ithaca
tags:
- Company
- Crypto Infrastructure
- Ethereum
- Authentication
- Payments
- Account Abstraction
- Smart Contracts
- Web3
- SDK
- Cross-Chain
website: https://www.ithaca.xyz
---
