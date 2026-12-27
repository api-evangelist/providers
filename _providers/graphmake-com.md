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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/graphmake-com/plans/graphmake-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphmake-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/graphmake-com/llms/graphmake-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphmake-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/graphmake-com/mcp/graphmake-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/graphmake-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/graphmake-com/hosts/graphmake-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphmake-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/graphmake-com/vendors/graphmake-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphmake-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graphmake.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphmake.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://graphmake.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://graphmake.com/blog
- group: auth
  href: https://artifacts.apis.io/graphmake-com/security/graphmake-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphmake-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graphmake.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://graphmake.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GraphMake provides a free online infographic and graph maker with over 125 tools, 80+ widget types, and 103 templates. Users can create charts, diagrams, timelines, and more, exporting to PNG, SVG or PDF without signup. The platform also offers an AI‑powered layout generator and a public render API for script‑based image creation.
image: https://graphmake.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at graphmake.com.
  name: GraphMake MCP Server
  slug: graphmake-com-mcp-yml
modified: '2026-11-10'
name: GraphMake
nav: Providers
network: true
overview: 'GraphMake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Infographic Maker, Graph Creator, Chart Tools, Diagram Tools, and SVG Export.


  GraphMake''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: GraphMake Plans Pricing
  plan_count: 2
  slug: graphmake-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/graphmake-com/graphmake-com-2026-12-08T213134.png
security:
- kind: domain-security
  name: GraphMake Domain Security
  slug: graphmake-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: graphmake-com
tags:
- Infographic Maker
- Graph Creator
- Chart Tools
- Diagram Tools
- SVG Export
- Online Editor
website: https://graphmake.com/
---
