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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) server exposing PDGA data for AI agents.
  name: Disc Golf MCP
  slug: disc-golf-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/discgolfmcp-com/llms/discgolfmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/discgolfmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/discgolfmcp-com/well-known/discgolfmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/discgolfmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/discgolfmcp-com/hosts/discgolfmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/discgolfmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/discgolfmcp-com/vendors/discgolfmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/discgolfmcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/discgolfmcp-com/security/discgolfmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discgolfmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://discgolfmcp.com/
coverage:
  checked: '2026-11-05'
  detail: Provider's site is open but offers no public machine‑readable API specification.
  evidence:
  - status: 200
    url: https://discgolfmcp.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Disc Golf MCP provides a Model Context Protocol (MCP) server exposing comprehensive PDGA data for AI agents, including players, events, courses, season statistics, and results. The service offers free, non‑commercial access and connects via a streamable HTTP endpoint, supporting detailed queries such as player statistics, event information, and course locations. It aims to facilitate AI‑driven disc golf analytics and applications.
image: https://discgolfmcp.com/og.png
layout: provider
modified: '2026-11-05'
name: Disc Golf MCP
nav: Providers
network: true
overview: Disc Golf MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Disc Golf, Sports, Data, and PDGA.
random_paper: 7
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: derived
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
  name: Disc Golf MCP Domain Security
  slug: discgolfmcp-com-domain-security
  summary_line: TLSv1.3
slug: discgolfmcp-com
tags:
- Disc Golf
- Sports
- Data
- PDGA
website: https://discgolfmcp.com/
---
