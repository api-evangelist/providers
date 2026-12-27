---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/orcarw-com/plans/orcarw-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orcarw-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/orcarw-com/llms/orcarw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orcarw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orcarw-com/mcp/orcarw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orcarw-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orcarw-com/well-known/orcarw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orcarw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orcarw-com/hosts/orcarw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orcarw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orcarw-com/vendors/orcarw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orcarw-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.orcarw.com/login
- group: auth
  href: https://artifacts.apis.io/orcarw-com/security/orcarw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orcarw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orcarw.com/
- group: company
  title: ''
  type: Blog
  url: https://www.orcarw.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orcarw.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orcarw.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at the API host.
  evidence:
  - status: 0
    url: https://api.orcarw.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Orca provides a platform for running your virtual assistant (VA) company. It offers tools to find VA scouts, build client lists, manage pay runs, and handle payments securely. Users can onboard VAs, set rates, and operate without a hiring directory, enabling flexible remote staffing solutions for businesses worldwide.
image: https://www.orcarw.com/opengraph-image?81873e4383b6acd8
layout: provider
mcp_servers:
- description: Remote MCP server at www.orcarw.com.
  name: Orca MCP Server
  slug: orcarw-com-mcp-yml
modified: '2026-11-20'
name: Orca
nav: Providers
network: true
overview: 'Orca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Assistant, Platform, Remote Work, and Staffing.


  Orca''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Orca Plans Pricing
  plan_count: 3
  slug: orcarw-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 15.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orca Domain Security
  slug: orcarw-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orcarw-com
tags:
- Company
- Virtual Assistant
- Platform
- Remote Work
- Staffing
website: https://orcarw.com/
---
