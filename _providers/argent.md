---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.argent.xyz'', ''status'': 301, ''note'': ''declared website redirects to https://www.ready.co/ — a different registrable domain (argent.xyz -> ready.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.argent.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ready.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ready.co/build-with-ready.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ready.co/ready-wallets/web-wallet/api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.starknetkit.com/docs/latest/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argentlabs
- group: company
  title: ''
  type: Blog
  url: https://www.ready.co/blog
- group: build
  href: https://artifacts.apis.io/argent/packages/argent-packages.yml
  title: ''
  type: Packages
  url: packages/argent-packages.yml
- group: build
  href: https://artifacts.apis.io/argent/packages/argent-packages.yml
  title: ''
  type: SDKs
  url: packages/argent-packages.yml
- group: agent
  href: https://artifacts.apis.io/argent/llms/argent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argent-llms.txt
- group: operate
  href: https://artifacts.apis.io/argent/changelog/argent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/argent-changelog.yml
- group: auth
  href: https://artifacts.apis.io/argent/security/argent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argent-domain-security.yml
created: '2026-07-17'
description: 'Argent (rebranded to Ready, ready.co, in 2025) is a self-custodial smart-contract wallet company focused on Starknet and Ethereum. It builds account-abstraction wallets - the Ready / Argent X browser extension and mobile app, a seedless email and password Web Wallet, and a multisig - plus the open-source developer tooling dapps use to integrate them: the starknetkit connection SDK, session keys (@argent/x-sessions), multicall batching, get-starknet, and the Swift starknet.swift and web3.swift libraries. Argent ships no first-party REST API; integration is via these client SDKs and on-chain smart contracts, with developer documentation hosted at docs.ready.co. Surfaced as an index-ventures portfolio company and enriched here.'
image: https://raw.githubusercontent.com/argentlabs/argent-x/HEAD/assets/readme-header.png
layout: provider
modified: '2026-07-18'
name: Argent
nav: Providers
network: true
overview: 'Argent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wallets, Blockchain, and Starknet.


  Argent''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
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
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/argent/argent-2026-07-25T201139.png
security:
- kind: domain-security
  name: Argent Domain Security
  slug: argent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: argent
tags:
- Company
- Fintech
- Wallets
- Blockchain
- Starknet
- Ethereum
- Web3
- Account Abstraction
- SDK
- Cryptocurrency
website: https://www.argent.xyz
---
