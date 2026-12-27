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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/smogrank-com/llms/smogrank-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smogrank-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smogrank-com/mcp/smogrank-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smogrank-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/smogrank-com/hosts/smogrank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smogrank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/smogrank-com/vendors/smogrank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smogrank-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/smogrank-com/security/smogrank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smogrank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smogrank.com/
- group: docs
  title: ''
  type: APIReference
  url: https://smogrank.com/data
- group: docs
  title: ''
  type: Documentation
  url: https://smogrank.com/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smogrank.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smogrank.com/privacy
created: '2026-11-24'
description: SmogRank provides real‑time air‑quality rankings for cities worldwide, aggregating data from government monitors, research stations and low‑cost sensors via OpenAQ and other sources. The platform visualises PM2.5 levels, offers historical trends, and supplies an API for developers to access city‑level pollution data, supporting environmental research, public awareness, and application integration.
image: https://smogrank.com/card/board/24h.png?v=2026112503
layout: provider
mcp_servers:
- description: Remote MCP server at smogrank.com.
  name: SmogRank MCP Server
  slug: smogrank-com-mcp-yml
modified: '2026-11-24'
name: SmogRank
nav: Providers
network: true
overview: 'SmogRank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Air Quality, Data, Environmental, and Real-Time.


  SmogRank''s developer surface includes API reference, documentation, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmogRank Domain Security
  slug: smogrank-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: smogrank-com
tags:
- Air Quality
- Data
- Environmental
- Real-Time
website: https://smogrank.com/
---
