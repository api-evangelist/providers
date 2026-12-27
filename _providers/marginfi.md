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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://marginfi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.marginfi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.marginfi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.marginfi.com/ts-sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.marginfi.com/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mrgnlabs
- group: start
  title: ''
  type: SignUp
  url: https://app.marginfi.com
- group: build
  href: https://artifacts.apis.io/marginfi/packages/marginfi-packages.yml
  title: ''
  type: Packages
  url: packages/marginfi-packages.yml
- group: build
  href: https://artifacts.apis.io/marginfi/packages/marginfi-packages.yml
  title: ''
  type: SDKs
  url: packages/marginfi-packages.yml
- group: build
  href: https://artifacts.apis.io/marginfi/cli/marginfi-cli.yml
  title: ''
  type: CLI
  url: cli/marginfi-cli.yml
- group: agent
  href: https://artifacts.apis.io/marginfi/llms/marginfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marginfi-llms.txt
- group: auth
  href: https://artifacts.apis.io/marginfi/security/marginfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginfi-domain-security.yml
created: '2026-07-17'
description: marginfi is a decentralized borrowing and lending protocol built on the Solana blockchain by mrgn labs. Users lend supported Solana tokens to earn yield and borrow against supplied collateral, with account-health, e-mode, liquid staking token (LST), and leveraged looping (mrgnloop) products layered on top of the core mrgnlend market. marginfi exposes no hosted REST API — developers integrate on-chain through the marginfi-v2 Solana program using the official TypeScript SDK (marginfi-client-v2, mrgn-common) and the Rust (CLI) SDK, with an early-alpha Python SDK (marginpy) and a Rust CPI interface crate also published. It was surfaced through the API Evangelist network as a portfolio company of Multicoin Capital and Pantera Capital.
image: https://docs.marginfi.com/opengraph-image.jpg
layout: provider
modified: '2026-07-20'
name: marginfi
nav: Providers
network: true
overview: 'marginfi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Solana, and Lending.


  marginfi''s developer surface includes documentation, API reference, getting-started guide, signup flow, CLI, and 7 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marginfi/marginfi-2026-07-25T230141.png
security:
- kind: domain-security
  name: marginfi Domain Security
  slug: marginfi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: marginfi
tags:
- Company
- Web3
- DeFi
- Solana
- Lending
- Borrowing
- Blockchain
- SDK
- Cryptocurrency
website: https://marginfi.com
---
