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
- description: 'Remote Model Context Protocol server (registry name io.jobslop/jobslop, version 1.0.0, streamable HTTP) that checks US job listings for ghost-job warning signs: look up a job link, search jobs, and re'
  name: JobSlop MCP Server
  slug: jobslop-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jobslop-io/mcp/jobslop-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobslop-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/jobslop-io/hosts/jobslop-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jobslop-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/jobslop-io/security/jobslop-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobslop-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobslop.io/
created: '2026-12-25'
description: 'JobSlop (jobslop.io) is a service for checking US job listings for ghost-job warning signs: it lets job seekers look up a specific job link, search job listings, and read reports on companies'' hiring postings. It publishes a remote Model Context Protocol server (io.jobslop/jobslop, streamable HTTP at https://jobslop.io/mcp) in the official MCP registry. At the time of profiling the jobslop.io website was answering HTTP 503 ''temporarily offline for maintenance''.'
layout: provider
mcp_servers:
- description: 'Check US job listings for ghost-job warning signs: look up a job link, search jobs, company reports.'
  name: JobSlop MCP Server
  slug: jobslop
modified: '2026-12-25'
name: JobSlop
nav: Providers
network: true
overview: JobSlop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Job Listings, Ghost Jobs, and Job Search.
random_paper: 22
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.82
      facet: regulatory
      mean: 18.8
      score: 0.0
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JobSlop Domain Security
  slug: jobslop-io-domain-security
  summary_line: TLSv1.3
slug: jobslop-io
tags:
- Company
- Job
- Job Listings
- Ghost Jobs
- Job Search
- Employment
- MCP
website: https://jobslop.io/
---
