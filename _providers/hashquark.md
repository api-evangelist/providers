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
api_count: 2
apis:
- description: Institutional staking API to onboard broker users, generate and track deposits, assign/exit validators, drive pooled staking and Babylon BTC staking across supported proof-of-stake protocols. Authenti
  name: HashKey Cloud Staking API
  slug: hashkey-cloud-staking-api
- description: Reporting API for node status and staking reward data (daily, monthly, quarterly and annual rewards) for integrated staking users. Shares the Quark-Keccak256-ECDSA authentication and the {code,msg,dat
  name: HashKey Cloud Data API
  slug: hashkey-cloud-data-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hashkey.cloud/newsroom
- group: auth
  href: https://artifacts.apis.io/hashquark/security/hashquark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashquark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hashkey.cloud
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hashkeycloud.gitbook.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://hashkeycloud.gitbook.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hashkeycloud.gitbook.io/docs/api/data-api/api-specs
- group: start
  title: ''
  type: GettingStarted
  url: https://hashkeycloud.gitbook.io/docs/api/staking-api/get-started
- group: company
  title: ''
  type: Blog
  url: https://hashkeycloud.medium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashquark-staking
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://group.hashkey.com/en/privacy-policy
- group: other
  title: ''
  type: X
  url: https://twitter.com/HashKeyCloud
- group: auth
  href: https://artifacts.apis.io/hashquark/authentication/hashquark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashquark-authentication.yml
- group: design
  href: https://artifacts.apis.io/hashquark/conventions/hashquark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashquark-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashquark/conformance/hashquark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashquark-conformance.yml
- group: build
  href: https://artifacts.apis.io/hashquark/packages/hashquark-packages.yml
  title: ''
  type: Packages
  url: packages/hashquark-packages.yml
- group: build
  href: https://artifacts.apis.io/hashquark/packages/hashquark-packages.yml
  title: ''
  type: SDKs
  url: packages/hashquark-packages.yml
- group: agent
  href: https://artifacts.apis.io/hashquark/llms/hashquark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashquark-llms.txt
created: '2026-07-17'
description: 'HashKey Cloud, formerly HashQuark, is a Hong Kong-based blockchain infrastructure and Web3 staking provider (part of HashKey Group) that runs enterprise-grade validator nodes across 50+ mainstream proof-of-stake public chains including Ethereum, Cosmos, Solana, Polkadot, Avalanche, Sui and BNB Chain. It exposes a developer platform for institutional staking: a Staking API to onboard users, generate deposits, assign and exit validators and drive pooled staking; a Data API to track node status and daily/monthly/quarterly/ annual reward data; plus a dashboard, a Babylon BTC staking flow and a first-party Go SDK. Requests are authenticated with a custom Quark-Keccak256-ECDSA request-signing scheme keyed to an Ethereum keypair. Originally added to the API Evangelist network as a portfolio-lead stub (surfaced via Qiming), now enriched from HashKey Cloud''s public developer surface.'
image: https://avatars.githubusercontent.com/u/138440702?v=4
layout: provider
modified: '2026-10-06'
name: HashKey Cloud (HashQuark)
nav: Providers
network: true
overview: 'HashKey Cloud (HashQuark) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Staking, Web3, and Validator.


  HashKey Cloud (HashQuark)''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 21.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 22.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hashquark/hashquark-2026-07-25T220753.png
security:
- kind: authentication
  name: HashKey Cloud (HashQuark) Authentication
  slug: hashquark-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HashKey Cloud (HashQuark) Domain Security
  slug: hashquark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hashquark
tags:
- Company
- Blockchain
- Staking
- Web3
- Validator
- Cryptocurrency
- Node Infrastructure
- Proof of Stake
- Ethereum
- DeFi
website: https://www.hashkey.cloud
---
