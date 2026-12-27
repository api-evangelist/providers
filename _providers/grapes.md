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
  url: https://www.grapedao.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grapedao.gitbook.io
- group: docs
  title: ''
  type: Documentation
  url: https://grapedao.gitbook.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Grape-Labs
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/grapedao
- group: build
  href: https://artifacts.apis.io/grapes/packages/grapes-packages.yml
  title: ''
  type: Packages
  url: packages/grapes-packages.yml
- group: build
  href: https://artifacts.apis.io/grapes/packages/grapes-packages.yml
  title: ''
  type: SDKs
  url: packages/grapes-packages.yml
- group: agent
  href: https://artifacts.apis.io/grapes/llms/grapes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grapes-llms.txt
- group: auth
  href: https://artifacts.apis.io/grapes/security/grapes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grapes-domain-security.yml
created: '2026-07-17'
description: Grape (Grape Protocol / GrapeDAO, built by Grape-Labs) is Solana-based decentralized infrastructure that gives online communities and DAOs a set of mainnet-ready primitives for identity, reputation, verification, access control, rewards, and governance. Its products include OG (Vine) Reputation Spaces for season-based on-chain reputation, Grape Verification for identity attestation, the Grape Access Protocol (GPASS) for token/credential-gated access, a GSPL DAO directory, a multi-chain Grape Wallet, and a suite of Discord automation bots. Grape ships no REST/OpenAPI surface; developers integrate through first-party TypeScript SDKs (npm) that wrap its Solana programs directly. Backed by Multicoin Capital, it was surfaced as a VC portfolio lead and enriched into the API Evangelist network.
image: https://grapedao.org/icons/grape-512.png
layout: provider
modified: '2026-07-19'
name: Grapes
nav: Providers
network: true
overview: 'Grapes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Solana, DAO, and Reputation.


  Grapes'' developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/grapes/grapes-2026-07-25T220301.png
security:
- kind: domain-security
  name: Grapes Domain Security
  slug: grapes-domain-security
  summary_line: TLSv1.3 · HSTS
slug: grapes
tags:
- Company
- Web3
- Solana
- DAO
- Reputation
- Governance
- Access Control
- Web3 Infrastructure
website: https://www.grapedao.org
---
