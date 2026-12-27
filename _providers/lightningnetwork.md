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
api_count: 1
apis:
- description: Documentation for the Lightning Network protocol and its API references.
  name: Lightning Network Docs
  slug: lightning-network-docs
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lightningnetwork/hosts/lightningnetwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightningnetwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightningnetwork/vendors/lightningnetwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightningnetwork-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://lightning.network/docs/
- group: auth
  href: https://artifacts.apis.io/lightningnetwork/security/lightningnetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightningnetwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightning.network
coverage:
  checked: '2026-12-05'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://lightning.network/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lightning Network is a decentralized protocol built on Bitcoin that enables instant, low‑cost, high‑throughput payments by creating off‑chain payment channels. It scales transaction capacity to millions per second, supports atomic swaps across blockchains, and reduces fees by settling off‑chain. The network uses smart‑contract scripts to enforce security without on‑chain transactions for each payment, making it suitable for micropayments, streaming money, and other emerging use cases.
layout: provider
modified: '2026-12-05'
name: Lightning Network
nav: Providers
network: true
overview: 'Lightning Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Payments, Blockchain, Open Source, and Decentralized.


  Lightning Network''s developer surface includes documentation and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightningnetwork/lightningnetwork-2026-12-08T224706.png
security:
- kind: domain-security
  name: Lightning Network Domain Security
  slug: lightningnetwork-domain-security
  summary_line: TLSv1.3
slug: lightningnetwork
tags:
- Bitcoin
- Payments
- Blockchain
- Open Source
- Decentralized
website: https://lightning.network
---
