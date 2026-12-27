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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides various endpoints to interact with the Solana Blockchain
  name: Solana JSON RPC
  slug: solana-json-rpc
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/solana-json-rpc/security/solana-json-rpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solana-json-rpc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.solana.com/developing/clients/jsonrpc-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://solana.com/news/rss.xml
created: '2026-05-28'
description: Provides various endpoints to interact with the Solana Blockchain
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solana-json-rpc.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.solana.com over HTTP; 5 tools listed.
  name: Solana JSON RPC MCP Server
  slug: solana-json-rpc
modified: '2026-05-28'
name: Solana JSON RPC
nav: Providers
network: true
overview: 'Solana JSON RPC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency and Public APIs.


  Solana JSON RPC''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.05
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 43.3
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/solana-json-rpc/solana-json-rpc-2026-06-20T194145.png
security:
- kind: domain-security
  name: Solana JSON RPC Domain Security
  slug: solana-json-rpc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: solana-json-rpc
tags:
- Cryptocurrency
- Public APIs
website: https://docs.solana.com/developing/clients/jsonrpc-api
---
