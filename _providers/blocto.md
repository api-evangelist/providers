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
- group: auth
  href: https://artifacts.apis.io/blocto/security/blocto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blocto.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.blocto.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blocto.app
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blocto.app/readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blocto
- group: build
  href: https://artifacts.apis.io/blocto/packages/blocto-packages.yml
  title: ''
  type: Packages
  url: packages/blocto-packages.yml
- group: build
  href: https://artifacts.apis.io/blocto/packages/blocto-packages.yml
  title: ''
  type: SDKs
  url: packages/blocto-packages.yml
- group: agent
  href: https://artifacts.apis.io/blocto/llms/blocto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocto-llms.txt
created: '2026-07-17'
description: Blocto is a Web3 smart-contract wallet built by Portto that lets everyday users interact with decentralized applications without managing seed phrases, using a chain-agnostic account-abstraction architecture. For developers, Blocto ships a client-side integration surface — the JavaScript Blocto SDK, a Blocto-flavored Flow Client Library (FCL) fork, plus Go, Swift and Rust SDKs — to connect dApps to the Blocto wallet for authentication, transaction signing and account-proof verification across Flow, Ethereum, Solana, Aptos, Polygon, BNB Chain, Avalanche, Arbitrum and Optimism. Surfaced as a 500 Global portfolio company and enriched into the API Evangelist network from its public developer documentation and GitHub organization.
image: https://github.com/blocto.png
layout: provider
modified: '2026-07-18'
name: Blocto
nav: Providers
network: true
overview: 'Blocto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Wallets, Blockchain, and Account Abstraction.


  Blocto''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blocto/blocto-2026-07-25T203352.png
security:
- kind: domain-security
  name: Blocto Domain Security
  slug: blocto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: blocto
tags:
- Company
- Web3
- Wallets
- Blockchain
- Account Abstraction
- SDK
- Flow
- Cryptocurrency
website: https://blocto.app
---
