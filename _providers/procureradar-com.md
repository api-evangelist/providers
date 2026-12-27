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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/procureradar-com/plans/procureradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/procureradar-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/procureradar-com/llms/procureradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/procureradar-com-llms.txt
- group: other
  href: https://artifacts.apis.io/procureradar-com/a2a/procureradar-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/procureradar-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/procureradar-com/mcp/procureradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/procureradar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/procureradar-com/well-known/procureradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/procureradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/procureradar-com/hosts/procureradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/procureradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/procureradar-com/vendors/procureradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/procureradar-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.procureradar.com/ai-ops/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.procureradar.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.procureradar.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.procureradar.com/login
- group: auth
  href: https://artifacts.apis.io/procureradar-com/security/procureradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procureradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://procureradar.com/
coverage:
  checked: '2026-11-21'
  detail: The provider's API reference page https://www.procureradar.com/api returns 404 and no OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 404
    url: https://www.procureradar.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Procureradar is a global B2B buyer intelligence and AI operations platform that helps exporters find verified buyers, RFQ leads, and automate cross‑border trade outreach. It offers AI‑driven Fortune Advisor, AI employee teams, video creation, livestreams, GPU compute rental, and integration with global LLM APIs, providing trade‑rooted, not trade‑limited solutions for worldwide market expansion.
layout: provider
mcp_servers:
- description: Remote MCP server at www.procureradar.com.
  name: procureradar MCP Server
  slug: procureradar-com-mcp-yml
modified: '2026-11-21'
name: procureradar
nav: Providers
network: true
overview: 'procureradar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Artificial Intelligence, Procurement, Lead Generation, and Global.


  procureradar''s developer surface includes sandbox, pricing, and 11 more developer resources.'
plans:
- name: procureradar Plans Pricing
  plan_count: 6
  slug: procureradar-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: procureradar Domain Security
  slug: procureradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: procureradar-com
tags:
- B2B
- Artificial Intelligence
- Procurement
- Lead Generation
- Global
website: https://procureradar.com/
---
