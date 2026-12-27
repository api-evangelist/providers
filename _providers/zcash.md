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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The primary JSON-RPC interface exposed by zcashd, the original Zcash full node. Backwards compatible with Bitcoin Core 0.11.2 with Zcash-specific extensions for shielded address management and private
  name: Zcash JSON-RPC API (zcashd)
  slug: zcash-json-rpc-api-zcashd
- description: The Zcash-specific extension to the JSON-RPC interface that enables shielded (private) transaction operations using zero-knowledge proofs. Includes methods for managing shielded addresses (z-addrs), s
  name: Zcash Payment API (z_ methods)
  slug: zcash-payment-api-z-methods
- description: A bandwidth-efficient gRPC service that provides a compact block streaming interface to the Zcash blockchain, enabling lightweight mobile and web wallet clients to sync shielded transactions without d
  name: Lightwalletd gRPC API
  slug: lightwalletd-grpc-api
- description: The JSON-RPC API provided by zebrad, the Zcash Foundation's independent Zcash full node implementation written in Rust. Designed to be a drop-in replacement for zcashd's RPC interface as zcashd is dep
  name: Zebra JSON-RPC API
  slug: zebra-json-rpc-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/zcash/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/zcash/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zcash/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zcash/lightwalletd/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zcash/lightwalletd/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zcash/lightwalletd/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zcash/lightwalletd/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/zcash/lightwalletd/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/zcash/security/zcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zcash-domain-security.yml
description: Zcash is a privacy-preserving cryptocurrency that uses zero-knowledge proofs (zk-SNARKs) to enable shielded transactions. It provides JSON-RPC APIs via zcashd and zebrad for wallet operations, shielded transaction management, blockchain data access, and network interaction.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://z.cash/wp-content/uploads/2022/01/zcash-icon-gold.png
layout: provider
modified: '2026-06-14'
name: Zcash
nav: Providers
network: true
overview: Zcash is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including JSON-RPC API (zcashd), and 3 more. Tagged areas include Cryptocurrency, Privacy, Blockchain, Zero-Knowledge Proofs, and Shielded Transactions.
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 4.51
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 22.5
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
screenshot: https://apis.io/screenshots/zcash/zcash-2026-06-20T201803.png
security:
- kind: domain-security
  name: Zcash Domain Security
  slug: zcash-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zcash
tags:
- Cryptocurrency
- Privacy
- Blockchain
- Zero-Knowledge Proofs
- Shielded Transactions
- ZEC
website: https://z.cash/
---
