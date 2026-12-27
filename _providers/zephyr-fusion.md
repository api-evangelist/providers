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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/zephyr-fusion/security/zephyr-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zephyr-fusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zephyrfusion.com/
- group: other
  title: ''
  type: Company
  url: https://www.ycombinator.com/companies/zephyr-fusion
created: '2026-07-17'
description: 'Zephyr Fusion is a Y Combinator (Fall 2025) company building the first in-orbit fusion power source: a compact, megawatt-class magnetic-confinement fusion reactor designed to enable large-scale industry in space at a fraction of the cost of equivalent solar. Founded by former Lawrence Livermore and Oak Ridge National Laboratory physicists, the company targets microgravity manufacturing, orbital data centers, defense, propulsion, and human habitation in space, exploiting the vacuum of space to accommodate larger plasma regions than Earth-based reactors. As an early-stage deep-tech hardware company, Zephyr Fusion currently publishes no public API, developer platform, SDK, or machine-readable specification; this profile captures its identity in the API Evangelist network. An enrichment pass on 2026-07-21 confirmed no API surface exists (no api./docs./developer. hosts resolve; no /developers, /docs, or /.well-known discovery surface is published).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zephyr-fusion.png
layout: provider
modified: '2026-07-21'
name: Zephyr Fusion
nav: Providers
network: true
overview: Zephyr Fusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fusion Energy, Nuclear Fusion, Space, and Deep Tech.
random_paper: 19
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zephyr-fusion/zephyr-fusion-2026-09-02T171628.png
security:
- kind: domain-security
  name: Zephyr Fusion Domain Security
  slug: zephyr-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zephyr-fusion
tags:
- Company
- Fusion Energy
- Nuclear Fusion
- Space
- Deep Tech
- Clean Energy
- Hardware
- Y Combinator
website: https://www.zephyrfusion.com/
---
