---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open-source REST and WebSocket API for querying the Dash Core (layer 1) blockchain. Provides endpoints for blocks (by hash or height), raw blocks, transactions (by txid), raw transactions, addresses (
  name: Dash Insight REST API
  slug: dash-insight-rest-api
- description: Decentralized HTTP API exposing gRPC and JSON-RPC endpoints for both Dash Core layer 1 and Dash Platform layer 2 (DashPay). Core gRPC endpoints cover broadcastTransaction, getBestBlockHeight, getBlock
  name: Dash Platform DAPI (Decentralized API)
  slug: dash-platform-dapi-decentralized-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dash.org/blog/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/dashpay/insight-api/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/dash/security/dash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dash.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dash.org/en/stable/developers/
- group: docs
  title: ''
  type: PlatformDocumentation
  url: https://docs.dash.org/projects/platform/en/stable/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dashpay
- group: other
  title: ''
  type: BlockExplorer
  url: https://explorer.dash.org/insight/
- group: commercial
  href: https://artifacts.apis.io/dash/plans/dash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dash/rate-limits/dash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dash/finops/dash-finops.yml
  title: ''
  type: FinOps
  url: finops/dash-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dashpay/agent-directory
created: '2026-06-14'
description: Dash is a peer-to-peer cryptocurrency network offering fast, low-cost payments with InstantSend, privacy via CoinJoin mixing, and decentralized governance through Masternodes. Developers can query blocks, transactions, addresses, UTXOs, governance objects, and real-time network events through the open-source Insight REST and WebSocket API, and can access Dash Platform layer-2 (DashPay identity, data contracts, documents, tokens) through the Decentralized API (DAPI) over gRPC and JSON-RPC.
finops:
- has_sources: true
  method: generated
  name: Dash Finops
  primary_unit: ''
  service_category: Cryptocurrency Network & Data APIs
  slug: dash-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dash.png
jsonld:
- class_count: 0
  name: Dash Context
  property_count: 0
  slug: dash
layout: provider
modified: '2026-10-06'
name: Dash
nav: Providers
network: true
overview: 'Dash is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Blockchain, Dash, Instant Send, and Masternode.


  The Dash catalog on APIs.io includes 1 JSON-LD context.


  Dash''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Dash Plans Pricing
  plan_count: 2
  slug: dash-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Dash Rate Limits
  slug: dash-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    base: 16.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dash/dash-2026-06-20T175502.png
security:
- kind: domain-security
  name: Dash Domain Security
  slug: dash-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: dash
tags:
- Cryptocurrency
- Blockchain
- Dash
- Instant Send
- Masternode
- Dash Pay
- Governance
- Payments
website: https://www.dash.org
---
