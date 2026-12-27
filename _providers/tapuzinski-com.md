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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tapuzinski-com/llms/tapuzinski-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapuzinski-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tapuzinski-com/mcp/tapuzinski-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tapuzinski-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tapuzinski-com/well-known/tapuzinski-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tapuzinski-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tapuzinski-com/hosts/tapuzinski-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapuzinski-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapuzinski-com/vendors/tapuzinski-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapuzinski-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.tapuzinski.com/login
- group: auth
  href: https://artifacts.apis.io/tapuzinski-com/security/tapuzinski-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapuzinski-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapuzinski.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.tapuzinski.com/api/mcp
  - status: 200
    url: https://tapuzinski.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: 'tapuzinski-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.tapuzinski.com/share-card
layout: provider
mcp_servers:
- description: Remote MCP server at www.tapuzinski.com.
  name: Tapuzinski Market MCP Server
  slug: tapuzinski-com-mcp-yml
modified: '2026-11-26'
name: Tapuzinski Market
nav: Providers
network: true
overview: Tapuzinski Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 30
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.7
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: Tapuzinski Market Domain Security
  slug: tapuzinski-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tapuzinski-com
tags:
- Company
website: https://tapuzinski.com/
---
