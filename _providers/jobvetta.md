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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST access to live, vetted India job openings. `GET /jobs` searches by keyword (`q`), Indian city or state (`location`), posting age in days (`days`, 1–365) and result count (`limit`, 1–20, default 1
  name: Jobvetta REST API
  slug: jobvetta-rest-api
- description: 'Hosted MCP server over Streamable HTTP with two tools — `search_jobs` (q, location, days, limit) and `get_job` (job_id). Discovery is public: tools/list answers without credentials, so a client can en'
  name: Jobvetta MCP Server
  slug: jobvetta-mcp-server
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/jobvetta/security/jobvetta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobvetta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jobvetta.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.jobvetta.com/api
- group: start
  title: ''
  type: SignUp
  url: https://www.jobvetta.com/dashboard
created: '2026-08-02'
description: 'Jobvetta is a jobs API for India — live openings gathered and checked against official employer sources, exposed as a REST API and a hosted MCP server that share one key. Search by keyword, Indian city or state, and posting age; fetch full structured detail for a single job. It is India-only by design: non-Indian locations return no results. The MCP server answers tools/list without credentials, so an agent can discover the two tools before signing up, and installation is a single documented `claude mcp add` command. Free during early access, with a shared limit of 50 tool calls per day and up to 20 jobs per search across both surfaces.'
layout: provider
mcp_servers:
- description: ''
  name: Jobvetta MCP Server
  slug: mcp
modified: '2026-08-02'
name: Jobvetta
nav: Providers
network: true
overview: 'Jobvetta is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Recruiting, Job Search, India, and Employment.


  Jobvetta''s developer surface includes documentation, signup flow, and 2 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobvetta/jobvetta-2026-08-07T171010.png
security:
- kind: domain-security
  name: Jobvetta Domain Security
  slug: jobvetta-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jobvetta
tags:
- Job
- Recruiting
- Job Search
- India
- Employment
- MCP
- Agent-Native
- Developer Tools
website: https://www.jobvetta.com
---
