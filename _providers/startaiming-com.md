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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/startaiming-com/plans/startaiming-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/startaiming-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/startaiming-com/llms/startaiming-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startaiming-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/startaiming-com/mcp/startaiming-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/startaiming-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/startaiming-com/well-known/startaiming-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/startaiming-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/startaiming-com/hosts/startaiming-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/startaiming-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/startaiming-com/vendors/startaiming-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/startaiming-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/startaiming-com/security/startaiming-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startaiming-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://startaiming.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://startaiming.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://startaiming.com/blog
- group: other
  title: ''
  type: Hiring
  url: https://startaiming.com/hiring
created: '2026-11-25'
description: Aim provides AI‑powered market intelligence that aggregates public data about competitors, funding events, product launches, and industry trends. By delivering curated insights directly into users’ workflows—Slack, email, or custom agents—Aim helps businesses make faster, data‑driven decisions without manual research. The platform offers free public spaces and paid plans with deeper historical data, alerts, and API access for integration into enterprise tools.
image: https://startaiming.com/opengraph-image?9665f0ac8c66df66
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.startaiming.com requiring OAuth.
  name: Aim MCP Server
  slug: startaiming-com-mcp-yml
modified: '2026-11-25'
name: Aim
nav: Providers
network: true
overview: 'Aim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Intelligence and Business Intelligence.


  Aim''s developer surface includes getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: Aim Plans Pricing
  plan_count: 3
  slug: startaiming-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aim Domain Security
  slug: startaiming-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: startaiming-com
tags:
- Market Intelligence
- Business Intelligence
website: https://startaiming.com/
---
