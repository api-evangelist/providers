---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.eigenlayer.xyz/'', ''status'': 302, ''note'': ''declared website redirects to https://www.eigencloud.xyz/ — a different registrable domain (eigenlayer.xyz -> eigencloud.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Solidity smart contracts that implement the EigenLayer restaking protocol - StrategyManager, DelegationManager, EigenPodManager, AVSDirectory, and the slasher. Operators register, stakers delegate, an
  name: EigenLayer Core Contracts
  slug: eigenlayer-contracts
- description: Go SDK for building AVS operator software and AVS-side services on top of EigenLayer. Provides typed bindings for the core contracts, BLS aggregation primitives, chain clients, and helpers for registe
  name: EigenSDK (Go)
  slug: eigensdk-go
- description: TypeScript SDK for interacting with the EigenLayer restaking protocol and AVS contracts from Node.js and browser apps - typed contract clients, operator and staker flows, and AVS task helpers.
  name: EigenSDK (TypeScript)
  slug: eigensdk-ts
- description: Operator-facing command-line tool for keys, operator registration, delegation, AVS opt-in, and node-runner administration on EigenLayer.
  name: EigenLayer CLI
  slug: eigenlayer-cli
- baseURL: https://github.com/Layr-Labs/eigenda
  baseurl_source: declared
  description: EigenDA is the data-availability service secured by EigenLayer restakers. Provides client libraries and a disperser API for posting and retrieving blobs of data, used by rollups and other consumers ne
  name: EigenDA
  slug: eigenda
- description: EigenCompute lets developers run arbitrary code in any language, with the execution secured by restakers and the result attested on-chain. Ships an SDK and CLI for packaging workloads, submitting jobs
  name: EigenCompute SDK & CLI
  slug: eigencompute
- description: EigenAI exposes deterministic, verifiable LLM inference over an OpenAI-compatible API surface, with execution and provenance secured by EigenLayer restakers.
  name: EigenAI
  slug: eigenai
artifact_total: 13
asyncapis:
- description: Bidirectional gRPC streaming surface exposed by the EigenDA v1 Disperser. EigenDA is the data-availability service secured by EigenLayer restakers; the Disperser is the consumer-facing entry point use
  name: EigenDA Streaming Surface
  slug: eigenlayer-streaming-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/eigenlayer/plans/eigenlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eigenlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eigenlayer/rate-limits/eigenlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eigenlayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eigenlayer/finops/eigenlayer-finops.yml
  title: ''
  type: FinOps
  url: finops/eigenlayer-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Layr-Labs/eigenlayer-contracts/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Layr-Labs/eigenlayer-contracts/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Layr-Labs/eigenlayer-contracts/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/eigenlayer/security/eigenlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigenlayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eigenlayer.xyz/
- group: company
  title: ''
  type: Website
  url: https://www.eigencloud.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eigencloud.xyz/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Layr-Labs
- group: operate
  title: ''
  type: Forums
  url: https://forum.eigenlayer.xyz/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eigen-labs/
created: '2026-05-23'
description: EigenLayer is a restaking protocol on Ethereum operated by Layr Labs that lets stakers re-use staked ETH (or liquid-staking tokens) to secure additional off-chain services called Actively Validated Services (AVSs). The team has since unified the restaking layer with EigenDA (data availability), EigenCompute (verifiable off-chain compute), and EigenAI (deterministic inference) under the EigenCloud brand. Developer surface includes the EigenLayer core smart contracts, AVS framework, EigenSDK in Go and TypeScript, EigenCloud CLI, and language SDKs for EigenCompute / EigenDA / EigenAI.
finops:
- has_sources: false
  method: generated
  name: EigenLayer Finops
  primary_unit: ''
  service_category: API
  slug: eigenlayer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eigenlayer.png
layout: provider
modified: '2026-05-30'
name: EigenLayer
nav: Providers
network: true
overview: 'EigenLayer is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including EigenDA, and 6 more. Tagged areas include Restaking, AVS, Ethereum, Data Availability, and Verifiable Compute.


  The EigenLayer catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EigenLayer''s developer surface includes documentation, GitHub presence, and 11 more developer resources.'
plans:
- name: EigenLayer Plans Pricing
  plan_count: 1
  slug: eigenlayer-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: EigenLayer Rate Limits
  slug: eigenlayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: EigenLayer — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: eigenlayer-asyncapi-spectral-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 44.8
    developer_ergonomics: 14.0
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 24.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eigenlayer/eigenlayer-2026-06-20T180610.png
security:
- kind: domain-security
  name: EigenLayer Domain Security
  slug: eigenlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eigenlayer
tags:
- Restaking
- AVS
- Ethereum
- Data Availability
- Verifiable Compute
- Cryptocurrency
- Web3
website: https://www.eigenlayer.xyz/
---
