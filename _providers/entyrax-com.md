---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    mcp_registry_listing: listed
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
  score: 8.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/entyrax-com/plans/entyrax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entyrax-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/entyrax-com/llms/entyrax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entyrax-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/entyrax-com/mcp/entyrax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entyrax-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/entyrax-com/well-known/entyrax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entyrax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/entyrax-com/hosts/entyrax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entyrax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entyrax-com/vendors/entyrax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entyrax-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.entyrax.com/html/pricing
- group: auth
  href: https://artifacts.apis.io/entyrax-com/security/entyrax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entyrax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entyrax.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://entyrax.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: API reference page https://www.entyrax.com/api returns 404, no OpenAPI or other contract discovered.
  evidence:
  - status: 404
    url: https://www.entyrax.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Entyrax provides a semantic decision engine for complex product catalogs, focusing on hardware components such as GPUs, CPUs, monitors, and power supplies in the Brazilian market. It offers structured data, graph reasoning, confidence scores, and detailed compatibility recommendations to help users avoid overkill, bottlenecks, and mismatched components.
layout: provider
mcp_servers:
- description: Remote MCP server at entyrax.com.
  name: Entyrax MCP Server
  slug: entyrax-com-mcp-yml
modified: '2026-11-06'
name: Entyrax
nav: Providers
network: true
overview: 'Entyrax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hardware, Decision Engine, Semantic, Brazil, and Compatibility.


  Entyrax''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Entyrax Plans Pricing
  plan_count: 3
  slug: entyrax-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 65.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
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
security:
- kind: domain-security
  name: Entyrax Domain Security
  slug: entyrax-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: entyrax-com
tags:
- Hardware
- Decision Engine
- Semantic
- Brazil
- Compatibility
website: https://entyrax.com/
---
