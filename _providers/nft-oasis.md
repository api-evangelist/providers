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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NFT Oasis offers a metaverse platform; its public site provides no machine‑readable API specifications.
  name: NFT Oasis API
  slug: nft-oasis-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nft-oasis/mcp/nft-oasis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nft-oasis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nft-oasis/well-known/nft-oasis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nft-oasis-well-known.yml
- group: other
  href: https://artifacts.apis.io/nft-oasis/hosts/nft-oasis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nft-oasis-hosts.yml
- group: other
  href: https://artifacts.apis.io/nft-oasis/vendors/nft-oasis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nft-oasis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nft-oasis/security/nft-oasis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nft-oasis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-17'
  detail: The provider's website is built on Wix and serves only JavaScript‑rendered pages, with no publicly available OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.nftoasis.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: 'NFT Oasis is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.nftoasis.co.
  name: NFT Oasis MCP Server
  slug: nft-oasis-mcp-yml
modified: '2026-12-17'
name: NFT Oasis
nav: Providers
network: true
overview: NFT Oasis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 36
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 4.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NFT Oasis Domain Security
  slug: nft-oasis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nft-oasis
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
