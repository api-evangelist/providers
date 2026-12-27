---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Graph subgraph that indexes the Hifi fixed-rate, fixed-term lending protocol — vaults, collateral and debt positions, listed bonds and collaterals, AMM pools and swaps — and serves them over Graph
  name: Hifi Protocol Subgraph
  slug: hifi-subgraph
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mainframe/plans/mainframe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mainframe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mainframe/rate-limits/mainframe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mainframe-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://mainframe.co/blog/
- group: commercial
  title: LGPL-3.0
  type: License
  url: https://github.com/hifi-finance/hifi-subgraph/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/mainframe/security/mainframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainframe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainframe.co/
- group: build
  href: https://artifacts.apis.io/mainframe/packages/mainframe-packages.yml
  title: ''
  type: Packages
  url: packages/mainframe-packages.yml
- group: build
  href: https://artifacts.apis.io/mainframe/packages/mainframe-packages.yml
  title: ''
  type: SDKs
  url: packages/mainframe-packages.yml
- group: agent
  href: https://artifacts.apis.io/mainframe/llms/mainframe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainframe-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hifi.finance/protocol/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hifi-finance
created: '2026-07-17'
description: Mainframe (Mainframe Group, Inc.) is a software development and marketing services company building products for the decentralized finance (DeFi) ecosystem. It offers three service areas — Risk Management (protocol parameter optimization and stability), Development (DeFi and blockchain financial solutions), and Marketing (brand reach and audience engagement) — and has produced projects including Hifi, Pooled NFT, Sheet Heads, and Crown Ribbon. It was surfaced as a portfolio company of a16z and Techstars and added to the API Evangelist network. Mainframe itself publishes only a three-page Webflow marketing site, with no API host and no developer portal (api., docs. and developer.mainframe.co do not resolve), and its MainframeHQ GitHub organization has zero public repositories. Its developer surface lives under its Hifi product instead — the docs.hifi.finance protocol documentation (footer copyright "Mainframe Group Inc."), the github.com/hifi-finance organization, five first-party
  npm packages in the @hifi scope, and a GraphQL subgraph schema for the Hifi lending protocol. That surface is a smart-contract SDK rather than an HTTP API — there is no REST API and no OpenAPI anywhere — and it has gone quiet, with the newest package release dated 2024-01-12 and the documented GraphQL endpoint on The Graph's retired hosted service returning HTTP 404.
graphqls:
- description: 'generated: ''2026-08-13'''
  name: Mainframe / Hifi Protocol GraphQL
  slug: mainframe-hifi-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mainframe.png
layout: provider
modified: '2026-10-06'
name: Mainframe
nav: Providers
network: true
overview: 'Mainframe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Blockchain, Web3, and NFT.


  Mainframe''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Mainframe Plans Pricing
  plan_count: 0
  slug: mainframe-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Mainframe Rate Limits
  slug: mainframe-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mainframe/mainframe-2026-07-25T225915.png
security:
- kind: domain-security
  name: Mainframe Domain Security
  slug: mainframe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mainframe
tags:
- Company
- DeFi
- Blockchain
- Web3
- NFT
- Software Development
- Marketing
- Lending
- GraphQL
- Smart Contracts
- Subgraph
- Ethereum
website: https://mainframe.co/
---
