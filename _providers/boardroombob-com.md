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
- description: Model Context Protocol server providing AI strategy frameworks via JSON-RPC over HTTP.
  name: Boardroom Bob MCP
  slug: boardroom-bob-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/boardroombob-com/plans/boardroombob-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boardroombob-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/boardroombob-com/llms/boardroombob-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boardroombob-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/boardroombob-com/mcp/boardroombob-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boardroombob-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/boardroombob-com/hosts/boardroombob-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boardroombob-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/boardroombob-com/vendors/boardroombob-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boardroombob-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boardroombob-com/security/boardroombob-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardroombob-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boardroombob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://boardroombob.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://boardroombob.com/pricing
- group: agent
  title: ''
  type: MCP
  url: https://boardroombob.com/mcp
- group: other
  title: ''
  type: CaseStudies
  url: https://boardroombob.com/case-studies
created: '2026-11-02'
description: Boardroom Bob is an AI‑powered strategy consulting service for solo founders and small teams. It offers a library of 19 proven business frameworks – such as SWOT, Porter’s Five Forces, BCG Matrix and decision‑making tools – that users can apply via an interactive web form. The platform generates structured analyses, diagrams and actionable recommendations, with a strict truthfulness policy that flags unknown information instead of fabricating data. Free users get limited monthly analyses, while paid plans unlock unlimited use and premium support. Boardroom Bob also provides an MCP server for AI agents like Claude and Cursor to run the frameworks directly.
image: https://boardroombob.com/__l5e/assets-v1/20deb611-36ee-4b9a-a94d-8ae72c10810a/boardroombob-social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.boardroombob.com.
  name: Boardroom Bob MCP Server
  slug: boardroombob-com-mcp-yml
modified: '2026-11-02'
name: Boardroom Bob
nav: Providers
network: true
overview: 'Boardroom Bob is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Strategy, Consulting, Startups, and Founder Tools.


  Boardroom Bob''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Boardroom Bob Plans Pricing
  plan_count: 3
  slug: boardroombob-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Boardroom Bob Domain Security
  slug: boardroombob-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: boardroombob-com
tags:
- Artificial Intelligence
- Strategy
- Consulting
- Startups
- Founder Tools
- Company
website: https://boardroombob.com/
---
