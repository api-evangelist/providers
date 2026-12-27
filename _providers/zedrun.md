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
  url: https://zed.run
- group: auth
  href: https://artifacts.apis.io/zedrun/security/zedrun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zedrun-domain-security.yml
- group: design
  href: https://artifacts.apis.io/zedrun/lifecycle/zedrun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zedrun-lifecycle.yml
created: '2026-07-17'
description: Zed.run is a digital horse racing platform where players buy, breed, and race NFT racehorses, originally built on the Ethereum and Polygon blockchains and developed by Virtually Human Studio. Players collect uniquely bred digital racehorses as non-fungible tokens, enter them into skill- and bloodline-based races, and trade them on a secondary marketplace. Zed.run was surfaced as a portfolio company of a16z and added to the API Evangelist network for enrichment. As of this enrichment pass the public API host (api.zed.run) returns a "zed shutdown" message, indicating the developer/API surface is currently discontinued or paused, so no live API artifacts could be harvested.
image: https://zed.run/zed-logo-beta.svg
layout: provider
modified: '2026-07-21'
name: Zed.run
nav: Providers
network: true
overview: Zed.run is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Blockchain, NFT, and Web3.
random_paper: 24
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/zedrun/zedrun-2026-10-11T195509.png
security:
- kind: domain-security
  name: Zed.run Domain Security
  slug: zedrun-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zedrun
tags:
- Company
- Gaming
- Blockchain
- NFT
- Web3
- Horse Racing
- Digital Collectibles
- Polygon
website: https://zed.run
---
