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
- group: company
  title: ''
  type: Blog
  url: https://cosmos.network/blog
- group: auth
  href: https://artifacts.apis.io/skip/security/skip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosmos.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cosmos.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cosmos.network/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cosmos.network/sdk/latest/changelog/release-notes
- group: agent
  href: https://artifacts.apis.io/skip/llms/skip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skip-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cosmos
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/interchain
created: '2026-07-17'
description: Skip (originally Skip Protocol, skip.money) is the interchain infrastructure company that rebranded to Cosmos Labs and is now a wholly-owned subsidiary of the Interchain Foundation, leading engineering and growth for the Cosmos blockchain stack. Its skip.money and skip.build domains now redirect to cosmos.network. The team maintains the open-source Cosmos SDK, the Inter-Blockchain Communication protocol (IBC), the CometBFT consensus engine, and Cosmos EVM — the most widely adopted Layer 1 blockchain toolkit, deployed across 200+ chains. There is no independent Skip-branded hosted API; the public developer surface is the Cosmos SDK node REST + gRPC interfaces documented at docs.cosmos.network, with source on the cosmos GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skip.png
layout: provider
modified: '2026-10-06'
name: Skip
nav: Providers
network: true
overview: 'Skip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Interchain, Cosmos, and Infrastructure.


  Skip''s developer surface includes engineering blog, documentation, API reference, changelog, support, and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/skip/skip-2026-09-02T155932.png
security:
- kind: domain-security
  name: Skip Domain Security
  slug: skip-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skip
tags:
- Company
- Blockchain
- Interchain
- Cosmos
- Infrastructure
- Developer Tools
- Web3
website: https://cosmos.network/
---
