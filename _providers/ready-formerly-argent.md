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
  url: https://www.ready.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ready.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ready.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ready.co/build-with-ready
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ready.co/ready-wallets/web-wallet/api-reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argentlabs
- group: company
  title: ''
  type: Blog
  url: https://www.ready.co/blog
- group: operate
  title: ''
  type: Support
  url: https://help.ready.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ready.co/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ready.co
- group: build
  href: https://artifacts.apis.io/ready-formerly-argent/packages/ready-formerly-argent-packages.yml
  title: ''
  type: Packages
  url: packages/ready-formerly-argent-packages.yml
- group: build
  href: https://artifacts.apis.io/ready-formerly-argent/packages/ready-formerly-argent-packages.yml
  title: ''
  type: SDKs
  url: packages/ready-formerly-argent-packages.yml
- group: agent
  href: https://artifacts.apis.io/ready-formerly-argent/llms/ready-formerly-argent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ready-formerly-argent-llms.txt
- group: design
  href: https://artifacts.apis.io/ready-formerly-argent/lifecycle/ready-formerly-argent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ready-formerly-argent-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ready-formerly-argent/security/ready-formerly-argent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ready-formerly-argent-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ready-formerly-argent/privacy/ready-formerly-argent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ready-formerly-argent-privacy-policy.yml
created: '2026-07-17'
description: Ready (formerly Argent) is a self-custodial crypto wallet and smart-account platform for Starknet and Ethereum. It builds account-abstraction wallets (Ready Wallet, Ready Multisig, Web Wallet), the Ready Card for cashing out, and developer tooling for dApps — session keys, paymasters / gas abstraction, outside execution, multicalls, and signature/cosigner verification — shipped as first-party client SDKs (StarknetKit, @argent/x-sessions, web3.swift, starknet.swift). The company rebranded from Argent to Ready; developer resources live at docs.ready.co and the argentlabs GitHub organization. Its developer surface is client SDKs rather than a public REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ready-formerly-argent.png
layout: provider
modified: '2026-07-20'
name: Ready (formerly Argent)
nav: Providers
network: true
overview: 'Ready (formerly Argent) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Wallets, and Blockchain.


  Ready (formerly Argent)''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 20.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ready-formerly-argent/ready-formerly-argent-2026-09-02T152952.png
security:
- kind: domain-security
  name: Ready (formerly Argent) Domain Security
  slug: ready-formerly-argent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ready-formerly-argent
tags:
- Company
- Fintech
- Cryptocurrency
- Wallets
- Blockchain
- Starknet
- Ethereum
- SDK
- Web3
- Account Abstraction
website: https://www.ready.co/
---
