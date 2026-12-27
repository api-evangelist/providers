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
api_count: 1
apis:
- description: JotOak MCP provides tool listing and minimal API endpoints.
  name: JotOak MCP
  slug: mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jotoak-com/llms/jotoak-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jotoak-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jotoak-com/mcp/jotoak-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jotoak-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/jotoak-com/hosts/jotoak-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jotoak-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jotoak-com/vendors/jotoak-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jotoak-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jotoak.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jotoak.com/developers/mcp/
- group: auth
  href: https://artifacts.apis.io/jotoak-com/security/jotoak-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jotoak-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jotoak.com/
coverage:
  checked: '2026-11-13'
  detail: The provider's developer portal only offers HTML documentation without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://jotoak.com/developers/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: 'jotoak-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://jotoak.com/images/social/jotoak-puzzles-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at jotoak.com.
  name: jotoak-com MCP Server
  slug: jotoak-com-mcp-yml
modified: '2026-11-13'
name: jotoak-com
nav: Providers
network: true
overview: jotoak-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Word Puzzles, Printable, Classroom, and Worksheets.
random_paper: 12
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.18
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jotoak-com/jotoak-com-2026-12-08T222011.png
security:
- kind: domain-security
  name: jotoak-com Domain Security
  slug: jotoak-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jotoak-com
tags:
- Word Puzzles
- Printable
- Classroom
- Worksheets
website: https://jotoak.com/
---
