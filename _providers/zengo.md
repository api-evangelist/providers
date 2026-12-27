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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/zengo/security/zengo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zengo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zengo.com/
- group: operate
  title: ''
  type: Support
  url: https://help.zengo.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zengo.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZenGo-X
created: '2026-07-17'
description: ZenGo (also styled Zengo) is a consumer, non-custodial keyless cryptocurrency wallet that replaces the traditional seed phrase with MPC (multi-party computation) threshold signatures, splitting the signing key into two independent secret shares so there is no single point of failure or seed phrase to lose. Through its iOS and Android mobile apps and browser extension, users can buy, sell, trade and store Bitcoin, Ethereum and other crypto assets, connect to Web3 dApps and NFTs, and access features such as prediction markets. Founded circa 2018 (formerly KZen Networks) and backed by Insight Partners, the company also publishes open-source MPC and threshold-signature cryptography research through its ZenGo-X GitHub organization. As a consumer wallet product, ZenGo does not currently expose a public developer or product API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zengo.png
layout: provider
modified: '2026-07-21'
name: ZenGo
nav: Providers
network: true
overview: 'ZenGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cryptocurrency, Wallets, and Web3.


  ZenGo''s developer surface includes support and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.48
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zengo/zengo-2026-09-02T171713.png
security:
- kind: domain-security
  name: ZenGo Domain Security
  slug: zengo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zengo
tags:
- Company
- Consumer
- Cryptocurrency
- Wallets
- Web3
- Blockchain
- Security
- MPC
website: https://www.zengo.com/
---
