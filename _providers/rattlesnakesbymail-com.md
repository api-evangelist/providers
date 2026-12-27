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
    agent_card: flavored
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
    markdown_negotiation: true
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract exposing operations for Rattlesnakes By Mail via MCP endpoint.
  name: Rattlesnakes By Mail MCP
  slug: rattlesnakes-by-mail-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rattlesnakesbymail-com/llms/rattlesnakesbymail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rattlesnakesbymail-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rattlesnakesbymail-com/a2a/rattlesnakesbymail-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rattlesnakesbymail-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rattlesnakesbymail-com/mcp/rattlesnakesbymail-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rattlesnakesbymail-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/rattlesnakesbymail-com/hosts/rattlesnakesbymail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rattlesnakesbymail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rattlesnakesbymail-com/vendors/rattlesnakesbymail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rattlesnakesbymail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rattlesnakesbymail-com/security/rattlesnakesbymail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rattlesnakesbymail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rattlesnakesbymail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rattlesnakesbymail.com/.md
- group: other
  title: ''
  type: DataExport
  url: https://rattlesnakesbymail.com/data
coverage:
  checked: '2026-11-23'
  detail: Only an MCP JSON-RPC endpoint is advertised, which requires POST and provides no OpenAPI or other spec.
  evidence:
  - status: 405
    url: https://rattlesnakesbymail.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rattlesnakes By Mail is a reference site that tracks and publishes how AI crawlers and search engines such as OpenAI, Anthropic, Google, Apple and Perplexity access and read web pages. It provides daily request counts, detailed claims, and data exports, offering transparency about crawler behavior and its impact on content usage.
image: https://rattlesnakesbymail.com/images/rattlesnakes-by-mail.png
layout: provider
mcp_servers:
- description: Remote MCP server at rattlesnakesbymail.com.
  name: Rattlesnakes By Mail MCP Server
  slug: rattlesnakesbymail-com-mcp-yml
modified: '2026-11-22'
name: Rattlesnakes By Mail
nav: Providers
network: true
overview: 'Rattlesnakes By Mail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Crawlers, Data Transparency, Analytics, and Open Data.


  Rattlesnakes By Mail''s developer surface includes documentation and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rattlesnakes By Mail Domain Security
  slug: rattlesnakesbymail-com-domain-security
  summary_line: TLSv1.3
slug: rattlesnakesbymail-com
tags:
- Artificial Intelligence
- Crawlers
- Data Transparency
- Analytics
- Open Data
website: https://rattlesnakesbymail.com/
---
