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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for XRP Domains providing decentralized identity services
  name: XRP Domains API
  slug: xrp-domains-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/xrpdomains-xyz/llms/xrpdomains-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xrpdomains-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/xrpdomains-xyz/mcp/xrpdomains-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xrpdomains-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xrpdomains-xyz/well-known/xrpdomains-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xrpdomains-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/xrpdomains-xyz/hosts/xrpdomains-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xrpdomains-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/xrpdomains-xyz/vendors/xrpdomains-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xrpdomains-xyz-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XRPDomains
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xrpdomains.xyz/getting-started/technical
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xrpdomains.xyz/
- group: auth
  href: https://artifacts.apis.io/xrpdomains-xyz/security/xrpdomains-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrpdomains-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xrpdomains.xyz/
coverage:
  checked: '2026-11-29'
  detail: Provider's docs do not expose an OpenAPI or other machine-readable contract; the only openapi.json returns HTML.
  evidence:
  - status: 200
    url: https://xrpdomains.xyz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: XRP Domains provides a decentralized identity layer on the XRP Ledger, offering NFT‑backed web3 domains (.xrp, .xrpl, .rlusd, .xrpfi) that resolve to profiles, wallets, and social links. The platform includes a wallet kit, SDKs, and APIs for developers to integrate identity, payments, and authentication across XRPL, EVM, and Flare networks.
layout: provider
mcp_servers:
- description: Remote MCP server at xrpdomains.xyz.
  name: XRP Domains MCP Server
  slug: xrpdomains-xyz-mcp-yml
modified: '2026-11-28'
name: XRP Domains
nav: Providers
network: true
overview: 'XRP Domains is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Blockchain, XRP, Decentralized, and Web3.


  XRP Domains'' developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 63.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XRP Domains Domain Security
  slug: xrpdomains-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: xrpdomains-xyz
tags:
- Identity
- Blockchain
- XRP
- Decentralized
- Web3
website: https://xrpdomains.xyz/
---
