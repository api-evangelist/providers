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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SQLAI Agentic Access
  operation_count: 1
  slug: sqlai-dev-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.sqlai.dev
  baseurl_source: declared
  description: The Run Sql API from SQLAI — 1 operation(s) for run sql.
  name: SQLAI Run Sql API
  slug: sqlai-dev-run-sql-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/sqlai-dev/agentic-access/sqlai-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sqlai-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sqlai-dev/rules/sqlai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sqlai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sqlai-dev/errors/sqlai-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sqlai-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sqlai-dev/conformance/sqlai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sqlai-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sqlai-dev/llms/sqlai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sqlai-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/sqlai-dev/mcp/sqlai-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sqlai-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/sqlai-dev/hosts/sqlai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sqlai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sqlai-dev/vendors/sqlai-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sqlai-dev-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sqlai.dev/docs/
- group: auth
  href: https://artifacts.apis.io/sqlai-dev/security/sqlai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sqlai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sqlai.dev/
created: '2026-11-25'
description: SQLAI provides a free online SQL verification tool that lets users paste a schema and query to execute in the browser using SQLite or DuckDB. It returns real errors and results without relying on LLM guesses. The service also offers a paid MCP endpoint for AI agents to programmatically verify SQL. The platform emphasizes transparency, open-source principles, and easy integration for developers and AI workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sqlai.dev.
  name: SQLAI MCP Server
  slug: sqlai-dev-mcp-yml
modified: '2026-11-25'
name: SQLAI
nav: Providers
network: true
overview: 'SQLAI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Run Sql API. Tagged areas include Company, SQL, Verification, Open Source, and Artificial Intelligence.


  The SQLAI catalog on APIs.io includes 1 Spectral governance ruleset.


  SQLAI''s developer surface includes API reference and 10 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: SQLAI API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: sqlai-dev-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 7.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SQLAI Domain Security
  slug: sqlai-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sqlai-dev
tags:
- Company
- SQL
- Verification
- Open Source
- Artificial Intelligence
website: https://sqlai.dev/
---
