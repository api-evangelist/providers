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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free public JSON-RPC 2.0 API for reading the Aleo zero-knowledge blockchain — latest blocks and heights, transactions and transitions, records, deployed programs, mapping values, public NFTs and token
  name: Aleo RPC API
  slug: aleo-rpc-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.leo.app/
- group: auth
  href: https://artifacts.apis.io/demox-labs/security/demox-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demox-labs-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leo.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leo.app
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leo.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leo.app/aleo-rpc-api/endpoints
- group: company
  title: ''
  type: Blog
  url: https://leo.app/blog
- group: operate
  title: ''
  type: Support
  url: https://help.leo.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demox-labs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leo.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leo.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://leo.app/download
- group: build
  href: https://artifacts.apis.io/demox-labs/packages/demox-labs-packages.yml
  title: ''
  type: Packages
  url: packages/demox-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/demox-labs/packages/demox-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/demox-labs-packages.yml
- group: design
  href: https://artifacts.apis.io/demox-labs/components/demox-labs-components.yml
  title: ''
  type: Components
  url: components/demox-labs-components.yml
- group: auth
  href: https://artifacts.apis.io/demox-labs/authentication/demox-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demox-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/demox-labs/conventions/demox-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demox-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/demox-labs/conformance/demox-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demox-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/demox-labs/lifecycle/demox-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demox-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/demox-labs/mcp/demox-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/demox-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/demox-labs/llms/demox-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demox-labs-llms.txt
created: '2026-07-17'
description: 'Demox Labs is a San Francisco company building privacy infrastructure for zero-knowledge (ZK) blockchains, starting with the Aleo network. It is the maker of Leo Wallet, a privacy-focused, zero-knowledge cryptocurrency wallet that constructs transactions locally on the user''s device and lets holders conceal or disclose any component of a transaction before it is verified on chain. Demox ships developer tooling for the Aleo and Polygon Miden ecosystems: the Aleo SDK and Miden SDK (WebAssembly builds), the Aleo and Miden wallet adapters (modular TypeScript adapters and React components for connecting dApps to compatible wallets), and the public Aleo RPC API, a free JSON-RPC 2.0 endpoint for reading blocks, transactions, transitions, records, programs, mappings, NFTs, and staking data from the Aleo network. Leo Wallet is transitioning to Shield, a next-generation Aleo privacy wallet built by Provable.'
image: https://raw.githubusercontent.com/api-evangelist/demox-labs/refs/heads/main/apis.yml
layout: provider
modified: '2026-07-18'
name: Demox Labs
nav: Providers
network: true
overview: 'Demox Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Zero Knowledge, Cryptocurrency, and Wallets.


  Demox Labs'' developer surface includes documentation, getting-started guide, API reference, engineering blog, support, signup flow, authentication, and 14 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 10.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/demox-labs/demox-labs-2026-07-25T211716.png
security:
- kind: authentication
  name: Demox Labs Authentication
  slug: demox-labs-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Demox Labs Domain Security
  slug: demox-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: demox-labs
tags:
- Company
- Blockchain
- Zero Knowledge
- Cryptocurrency
- Wallets
- Privacy
- Web3
- Developer Tools
- SDK
- JSON-RPC
website: https://www.leo.app/
---
