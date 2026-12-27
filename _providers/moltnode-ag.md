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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/moltnode-ag/llms/moltnode-ag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moltnode-ag-llms.txt
- group: other
  href: https://artifacts.apis.io/moltnode-ag/hosts/moltnode-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moltnode-ag-hosts.yml
- group: other
  href: https://artifacts.apis.io/moltnode-ag/vendors/moltnode-ag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moltnode-ag-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moltnode-ag/security/moltnode-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moltnode-ag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moltnode.ag/
- group: company
  title: ''
  type: Blog
  url: https://moltnode.ag/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://moltnode.ag/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moltnode.ag/privacy
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or OpenAPI spec was found on moltnode.ag or its subdomains.
  evidence:
  - status: 404
    url: https://moltnode.ag/api
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: MoltNode by Chord provides a multi‑chain RPC gateway with a single clean URL per blockchain. It offers free, no‑key JSON‑RPC endpoints for 31 chains, auto‑failover, open CORS, and rate‑limited public access. Users can query block data, balances, and perform swaps via the Chord tools, with optional paid keys for higher limits.
image: https://moltnode.ag/og.png
layout: provider
modified: '2026-11-19'
name: MoltNode
nav: Providers
network: true
overview: 'MoltNode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include RPC Gateway, Multi-Chain, JSON-RPC, and No-key API.


  MoltNode''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoltNode Domain Security
  slug: moltnode-ag-domain-security
  summary_line: TLSv1.3
slug: moltnode-ag
tags:
- RPC Gateway
- Multi-Chain
- JSON-RPC
- No-key API
website: https://moltnode.ag/
---
