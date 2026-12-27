---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The gRPC interface to the Apparatus (Topl) blockchain: NodeRpc on the Bifrost full node for submitting transactions, reading blocks and following the chain tip, and the Genus indexer''s BlockService, T'
  name: Apparatus (Topl) Node and Genus gRPC API
  slug: apparatus-node
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://topl.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Topl
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Topl/Knowledge-Base
- group: other
  href: https://artifacts.apis.io/topl/grpc/topl-protobuf.yml
  title: ''
  type: Protobuf
  url: grpc/topl-protobuf.yml
- group: build
  href: https://artifacts.apis.io/topl/packages/topl-packages.yml
  title: ''
  type: Packages
  url: packages/topl-packages.yml
- group: build
  href: https://artifacts.apis.io/topl/packages/topl-packages.yml
  title: ''
  type: SDKs
  url: packages/topl-packages.yml
- group: build
  href: https://artifacts.apis.io/topl/cli/topl-cli.yml
  title: ''
  type: CLI
  url: cli/topl-cli.yml
- group: auth
  href: https://artifacts.apis.io/topl/authentication/topl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topl-authentication.yml
- group: design
  href: https://artifacts.apis.io/topl/conventions/topl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topl-conventions.yml
- group: design
  href: https://artifacts.apis.io/topl/data-model/topl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topl-data-model.yml
- group: design
  href: https://artifacts.apis.io/topl/conformance/topl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topl-conformance.yml
- group: design
  href: https://artifacts.apis.io/topl/lifecycle/topl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/topl-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/topl/changelog/topl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topl-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/topl/plans/topl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/topl/rate-limits/topl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/topl-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/topl/llms/topl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topl-llms.txt
created: '2026-08-30'
description: 'Topl was an impact-technology company founded in 2017 out of Rice University and based in Houston, Texas, building a proof-of-stake blockchain that let organizations prove ethical and sustainable practices on-ledger. It raised a $3M seed in 2020 and a $15M Series A in 2022, and shipped a real developer platform: the Bifrost node, the Genus indexer, the Brambl SDK family for Scala, TypeScript, JavaScript and Dart, and the brambl-cli client. In late 2023 the company rebranded to Apparatus and repositioned around Thunder, a Bitcoin Layer 2. It appears to have wound down after that — the last first-party artifact of any kind shipped on 2024-09-26, all ten remaining public repositories are archived, every documentation and API host now fails to resolve, and the topl.co domain lapsed and was re-registered by an unrelated owner on 2024-12-30. What survives, and what this profile is built from, is the contract itself: a 38-file proto3 module defining 6 gRPC services, 30 RPCs and 138
  messages, still downloadable from the Buf Schema Registry, plus the published SDKs and container images.'
image: https://raw.githubusercontent.com/Topl/Knowledge-Base/main/static/img/apparatus-logo.svg
layout: provider
modified: '2026-09-16'
name: Topl
nav: Providers
network: true
overview: 'Topl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Distributed Ledger, gRPC, and Protobuf.


  Topl''s developer surface includes documentation, CLI, authentication, changelog, and 12 more developer resources.'
plans:
- name: Topl Plans Pricing
  plan_count: 0
  slug: topl-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Topl Rate Limits
  slug: topl-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/topl/topl-2026-09-02T163927.png
security:
- kind: authentication
  name: Topl Authentication
  slug: topl-authentication
  summary_line: 0 schemes
slug: topl
tags:
- Company
- Blockchain
- Distributed Ledger
- gRPC
- Protobuf
- Web3
- Proof of Stake
- Sustainability
- Impact
- Tokenization
- Wound Down
- Defunct
website: https://topl.tech
---
