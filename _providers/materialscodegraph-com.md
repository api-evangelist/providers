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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MaterialsCodeGraph provides an MCP server for AI-driven materials simulations.
  name: MaterialsCodeGraph API
  slug: materialscodegraph-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/materialscodegraph-com/llms/materialscodegraph-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/materialscodegraph-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/materialscodegraph-com/mcp/materialscodegraph-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/materialscodegraph-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/materialscodegraph-com/hosts/materialscodegraph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/materialscodegraph-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/materialscodegraph-com/vendors/materialscodegraph-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/materialscodegraph-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://materialscodegraph.com/terms.html
- group: start
  title: ''
  type: SignUp
  url: https://app.materialscodegraph.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://materialscodegraph.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/materialscodegraph-com/security/materialscodegraph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/materialscodegraph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://materialscodegraph.com/
coverage:
  checked: '2026-11-18'
  detail: All attempts to fetch OpenAPI or GraphQL specs returned 401 unauthorized, and no documentation host provides a machine-readable contract.
  evidence:
  - status: 401
    url: https://api.materialscodegraph.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MaterialsCodeGraph provides an MCP server enabling AI agents to run materials simulations such as thermal conductivity calculations using tools like Quantum ESPRESSO, GPUMD, and kALDo. It offers a free binding quote before each run and maintains a permanent record of simulation results, facilitating seamless integration of materials science workflows into AI-driven applications.
layout: provider
mcp_servers:
- description: Remote MCP server at api.materialscodegraph.com.
  name: MaterialsCodeGraph MCP Server
  slug: materialscodegraph-com-mcp-yml
modified: '2026-11-18'
name: MaterialsCodeGraph
nav: Providers
network: true
overview: 'MaterialsCodeGraph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Materials Simulation, MCP Server, Thermal Conductivity, Quantum ESPRESSO, and Academic.


  MaterialsCodeGraph''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/materialscodegraph-com/materialscodegraph-com-2026-12-08T230323.png
security:
- kind: domain-security
  name: MaterialsCodeGraph Domain Security
  slug: materialscodegraph-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: materialscodegraph-com
tags:
- Materials Simulation
- MCP Server
- Thermal Conductivity
- Quantum ESPRESSO
- Academic
website: https://materialscodegraph.com/
---
