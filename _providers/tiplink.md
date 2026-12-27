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
  url: https://tiplink.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tiplink.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiplink.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiplink.io/docs/getting-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TipLink
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/4bXYT7dxR3
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiplink.io/privacy
- group: build
  href: https://artifacts.apis.io/tiplink/packages/tiplink-packages.yml
  title: ''
  type: Packages
  url: packages/tiplink-packages.yml
- group: build
  href: https://artifacts.apis.io/tiplink/packages/tiplink-packages.yml
  title: ''
  type: SDKs
  url: packages/tiplink-packages.yml
- group: design
  href: https://artifacts.apis.io/tiplink/components/tiplink-components.yml
  title: ''
  type: Components
  url: components/tiplink-components.yml
- group: agent
  href: https://artifacts.apis.io/tiplink/llms/tiplink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiplink-llms.txt
- group: auth
  href: https://artifacts.apis.io/tiplink/security/tiplink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiplink-domain-security.yml
created: '2026-07-17'
description: TipLink is a Solana wallet-link platform that lets anyone create a shareable link or QR code holding crypto or an NFT, so a recipient can claim digital assets without first setting up a wallet. It ships as first-party TypeScript/JavaScript SDKs (notably @tiplink/api) and Solana Wallet Adapter UI components rather than a hosted REST API, and is used for airdrops, tipping, payments, and onboarding new users to Solana. Backed by Multicoin Capital.
image: https://avatars.githubusercontent.com/u/107439378?v=4
layout: provider
modified: '2026-07-21'
name: TipLink
nav: Providers
network: true
overview: 'TipLink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Solana, Wallets, and SDK.


  TipLink''s developer surface includes documentation, getting-started guide, support, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiplink/tiplink-2026-09-02T163815.png
security:
- kind: domain-security
  name: TipLink Domain Security
  slug: tiplink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiplink
tags:
- Company
- Web3
- Solana
- Wallets
- SDK
- Payments
- Cryptocurrency
website: https://tiplink.io
---
