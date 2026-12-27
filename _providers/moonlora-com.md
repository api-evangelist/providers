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
    agentic_access: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Moonlora Agentic Access
  operation_count: 3
  slug: moonlora-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: 'Free moon phase data (Meeus algorithm, 1900-2100). Attribution required: link to https://moonlora.com.'
  name: Moonlora Moon API
  slug: moonlora-moon-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/moonlora-com/agentic-access/moonlora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moonlora-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moonlora-com/rules/moonlora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/moonlora-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/moonlora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moonlora-com/conformance/moonlora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonlora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moonlora-com/llms/moonlora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonlora-com-llms.txt
- group: build
  href: https://artifacts.apis.io/moonlora-com/mcp/moonlora-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/moonlora-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moonlora-com/mcp/moonlora-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moonlora-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/moonlora-com/hosts/moonlora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonlora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonlora-com/vendors/moonlora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moonlora-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://moonlora.com/developers
- group: auth
  href: https://artifacts.apis.io/moonlora-com/security/moonlora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonlora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonlora.com/
created: '2026-11-19'
description: Moonlora provides a modern lunar calendar and moon phase tracking service, offering real-time moon data, detailed lunar phase visualizations, and personalized location‑based moonrise and moonset times. The platform integrates with various applications via its API, enabling developers to embed accurate lunar information into weather apps, gardening tools, and cultural event planners. Moonlora emphasizes open data, reliable uptime, and comprehensive documentation for developers.
image: https://moonlora.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at moonlora.com.
  name: Moonlora MCP Server
  slug: moonlora-com-mcp-yml
modified: '2026-11-19'
name: Moonlora
nav: Providers
network: true
overview: 'Moonlora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lunar, Astronomy, Calendar, and Developers.


  The Moonlora catalog on APIs.io includes 1 Spectral governance ruleset.


  Moonlora''s developer surface includes API reference and 11 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Moonlora API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: moonlora-com-rules
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 11.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonlora Domain Security
  slug: moonlora-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: moonlora-com
tags:
- Lunar
- Astronomy
- Calendar
- Developers
website: https://moonlora.com/
---
