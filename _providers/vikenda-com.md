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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 9.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vikenda-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vikenda-com/llms/vikenda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vikenda-com-llms.txt
- group: build
  href: https://artifacts.apis.io/vikenda-com/mcp/vikenda-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vikenda-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vikenda-com/mcp/vikenda-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vikenda-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vikenda-com/well-known/vikenda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vikenda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vikenda-com/hosts/vikenda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vikenda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vikenda-com/vendors/vikenda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vikenda-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vikenda-com/security/vikenda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vikenda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vikenda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vikenda.com/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://api.vikenda.com/api/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vikenda.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vikenda.com/privacy/
created: '2026-11-27'
description: Vikenda provides a comprehensive events almanac for Niagara‑on‑the‑Lake, Ontario. It aggregates verified event listings from venues, municipal calendars, and ticketing platforms, offering real‑time, machine‑readable data via its MCP REST API and OpenAPI spec. The service is free, open to both humans and agents, and emphasizes accuracy, completeness, and traceability of sources.
layout: provider
mcp_servers:
- description: Remote MCP server at api.vikenda.com.
  name: Vikenda MCP Server
  slug: vikenda-com-mcp-yml
modified: '2026-11-27'
name: Vikenda
nav: Providers
network: true
overview: 'Vikenda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event and Calendar.


  Vikenda''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
    skills: unknown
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
  name: Vikenda Domain Security
  slug: vikenda-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vikenda-com
tags:
- Event
- Calendar
website: https://vikenda.com/
---
