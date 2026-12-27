---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LayerZero Agentic Access
  operation_count: 26
  slug: layerzero-agentic-access
  summary_line: 26 operations · 3 acting
api_count: 4
apis:
- baseURL: https://transfer.layerzero-api.com/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Discovery API from LayerZero — 3 operation(s) for discovery.
  name: LayerZero Discovery API
  slug: layerzero-discovery-api
- baseURL: https://scan.layerzero-api.com/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The messages API from LayerZero — 7 operation(s) for messages.
  name: LayerZero Messages API
  slug: layerzero-messages-api
- baseURL: https://metadata.layerzero-api.com/v1/metadata/experiment/ofts
  baseurl_source: contract
  conformant_ops: 0
  description: The ofts API from LayerZero — 2 operation(s) for ofts.
  name: LayerZero Ofts API
  slug: layerzero-ofts-api
- baseURL: https://transfer.layerzero-api.com/v1
  baseurl_source: contract
  description: The Transfer API from LayerZero — 4 operation(s) for transfer.
  name: LayerZero Transfer API
  slug: layerzero-transfer-api
- baseURL: https://metadata.layerzero-api.com/v1/metadata/experiment/ofts
  baseurl_source: contract
  conformant_ops: 1
  description: The Open API API from LayerZero — 1 operation(s) for open api.
  name: LayerZero Open API
  slug: layerzero-open-api-api
artifact_total: 19
collections:
- collection_type: open
  name: LayerZero OFT Transfer Discovery API
  slug: open-layerzero-discovery-api
- collection_type: open
  name: LayerZero OFT Transfer Discovery messages API
  slug: open-layerzero-messages-api
- collection_type: open
  name: LayerZero OFT Transfer Discovery ofts API
  slug: open-layerzero-ofts-api
- collection_type: open
  name: LayerZero OFT Transfer Discovery openapi API
  slug: open-layerzero-openapi-api
- collection_type: open
  name: LayerZero OFT Discovery Transfer API
  slug: open-layerzero-transfer-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/LayerZero-Labs/devtools/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/LayerZero-Labs/devtools/releases
- group: agent
  href: https://artifacts.apis.io/layerzero/agentic-access/layerzero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/layerzero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/layerzero/security/layerzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layerzero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/layerzero/authentication/layerzero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layerzero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://layerzero.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layerzero.network/v2
- group: build
  title: ''
  type: GitHub
  url: https://github.com/LayerZero-Labs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/LayerZero-Labs/devtools
- group: other
  title: ''
  type: Explorer
  url: https://layerzeroscan.com/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/layerzero
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LayerZero_Core
- group: company
  title: ''
  type: Blog
  url: https://layerzero.network/blog
- group: other
  title: ''
  type: Whitepaper
  url: https://layerzero.network/whitepaper
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.layerzero.network/v2/developers/changelog
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/layerzero/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/layerzero/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/layerzero/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: LayerZero is an omnichain interoperability protocol that enables seamless cross-chain messaging, token transfers, and OApp/OFT deployments across 90+ blockchains. It provides REST APIs for querying cross-chain message status, estimating fees, tracking OFT deployments, and executing value transfers across 150+ supported chains.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/layerzero.png
jsonld:
- class_count: 9
  name: context Context
  property_count: 6
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.layerzero.network over HTTP; 3 tools listed.
  name: LayerZero MCP Server
  slug: layerzero
modified: '2026-06-13'
name: LayerZero
nav: Providers
network: true
overview: 'LayerZero publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Messages API, Ofts API, and 2 more. Tagged areas include Blockchain, Cross-Chain, Omnichain, Interoperability, and Web3.


  The LayerZero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LayerZero''s developer surface includes authentication, documentation, GitHub presence, engineering blog, changelog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 29
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: LayerZero API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: layerzero-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.9
    developer_ergonomics: 27.9
    discoverability: 73.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/layerzero/layerzero-2026-06-20T184335.png
security:
- kind: authentication
  name: LayerZero Authentication
  slug: layerzero-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LayerZero Domain Security
  slug: layerzero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layerzero
tags:
- Blockchain
- Cross-Chain
- Omnichain
- Interoperability
- Web3
- DeFi
- Messaging
- Token Transfers
website: https://layerzero.network/
---
