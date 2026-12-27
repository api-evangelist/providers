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
api_count: 1
apis:
- description: Connector for AI assistants to read books from Great Library Project. No public machine‑readable API spec is published; only an MCP endpoint is available.
  name: Great Library Project API
  slug: great-library-project-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/greatlibraryproject-com/llms/greatlibraryproject-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greatlibraryproject-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/greatlibraryproject-com/mcp/greatlibraryproject-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/greatlibraryproject-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/greatlibraryproject-com/well-known/greatlibraryproject-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greatlibraryproject-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/greatlibraryproject-com/hosts/greatlibraryproject-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greatlibraryproject-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/greatlibraryproject-com/security/greatlibraryproject-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greatlibraryproject-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greatlibraryproject.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP endpoint is documented.
  evidence:
  - status: 0
    url: https://api.greatlibraryproject.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: 'greatlibraryproject-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://greatlibraryproject.com/share.png
layout: provider
mcp_servers:
- description: Remote MCP server at greatlibraryproject.com.
  name: Great Library Project MCP Server
  slug: greatlibraryproject-com-mcp-yml
modified: '2026-11-10'
name: Great Library Project
nav: Providers
network: true
overview: Great Library Project is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Interlinear books, Classic literature, and Public Domain.
random_paper: 11
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/greatlibraryproject-com/greatlibraryproject-com-2026-12-08T213210.png
security:
- kind: domain-security
  name: Great Library Project Domain Security
  slug: greatlibraryproject-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greatlibraryproject-com
tags:
- Interlinear books
- Classic literature
- Public Domain
website: https://greatlibraryproject.com/
---
