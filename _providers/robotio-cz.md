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
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ROBOTio.cz Agentic Access
  operation_count: 3
  slug: robotio-cz-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://robotio.cz/api/agent
  baseurl_source: declared
  description: The Availability API from ROBOTio.cz — 1 operation(s) for availability.
  name: ROBOTio.cz Availability API
  slug: robotio-cz-availability-api
- baseURL: https://robotio.cz/api/agent
  baseurl_source: declared
  description: The Catalog API from ROBOTio.cz — 1 operation(s) for catalog.
  name: ROBOTio.cz Catalog API
  slug: robotio-cz-catalog-api
- baseURL: https://robotio.cz/api/agent
  baseurl_source: declared
  description: The Quote Request API from ROBOTio.cz — 1 operation(s) for quote request.
  name: ROBOTio.cz Quote Request API
  slug: robotio-cz-quote-request-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/robotio-cz/agentic-access/robotio-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robotio-cz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/robotio-cz/rules/robotio-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/robotio-cz-rules.yml
- group: agent
  href: https://artifacts.apis.io/robotio-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/robotio-cz/errors/robotio-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robotio-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robotio-cz/conformance/robotio-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robotio-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robotio-cz/llms/robotio-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robotio-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/robotio-cz/mcp/robotio-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/robotio-cz-mcp.yml
- group: other
  href: https://artifacts.apis.io/robotio-cz/hosts/robotio-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robotio-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/robotio-cz/vendors/robotio-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robotio-cz-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://robotio.cz/blog
- group: auth
  href: https://artifacts.apis.io/robotio-cz/security/robotio-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robotio-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robotio.cz/
created: '2026-11-23'
description: ROBOTio.cz is a European specialist in renting and selling humanoid robots such as Unitree G1 and H2, offering fully managed services for corporate events, trade fairs, conferences, and product launches. They provide robot performers, hosts, and interactive experiences, handling logistics, setup, and on‑site operation across the Czech Republic, Slovakia, Austria, Germany, and Poland.
image: https://images.robotio.cz/social/2026-11/cs/robotio-cs-og.jpg?v=20261112
layout: provider
mcp_servers:
- description: Remote MCP server at robotio.cz.
  name: ROBOTio.cz MCP Server
  slug: robotio-cz-mcp-yml
modified: '2026-11-23'
name: ROBOTio.cz
nav: Providers
network: true
overview: 'ROBOTio.cz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Availability API, Catalog API, and Quote Request API. Tagged areas include Robotics, Event Services, Rentals, Czech Republic, and Humanoid Robots.


  The ROBOTio.cz catalog on APIs.io includes 1 Spectral governance ruleset.


  ROBOTio.cz''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: ROBOTio.cz API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: robotio-cz-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 4.1
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ROBOTio.cz Domain Security
  slug: robotio-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: robotio-cz-get-quote
  slug: robotio-cz-get-quote
  url: https://artifacts.apis.io/robotio-cz/skills/robotio-cz-get-quote.md
slug: robotio-cz
tags:
- Robotics
- Event Services
- Rentals
- Czech Republic
- Humanoid Robots
website: https://robotio.cz/
---
