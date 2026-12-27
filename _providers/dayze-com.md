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
    agent_skills: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Days lived, notable people knowledge packs, and MCP life-context tools.
  name: Dayze API
  slug: dayze-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dayze-com/plans/dayze-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dayze-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dayze-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dayze-com/conformance/dayze-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dayze-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dayze-com/llms/dayze-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayze-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dayze-com/mcp/dayze-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dayze-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dayze-com/mcp/dayze-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dayze-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dayze-com/well-known/dayze-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dayze-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dayze-com/hosts/dayze-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dayze-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dayze-com/vendors/dayze-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dayze-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dayze.com/terms
- group: operate
  title: ''
  type: Support
  url: https://dayze.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dayze.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://dayze.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://dayze.com/news
- group: start
  title: ''
  type: Login
  url: https://dayze.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://dayze.com/docs
- group: company
  title: ''
  type: Blog
  url: https://dayze.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://dayze.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/dayze-com/security/dayze-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayze-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dayze.com/
created: '2026-11-05'
description: 'dayze-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://dayze.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at dayze.com.
  name: dayze-com MCP Server
  slug: dayze-com-mcp-yml
modified: '2026-11-05'
name: dayze-com
nav: Providers
network: true
overview: 'dayze-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Context, Personal CRM, and Life graph.


  dayze-com''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: dayze-com Plans Pricing
  plan_count: 3
  slug: dayze-com-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: dayze-com Domain Security
  slug: dayze-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: notable-search
  slug: dayze-com-notable-search
  url: https://artifacts.apis.io/dayze-com/skills/dayze-com-notable-search.md
slug: dayze-com
tags:
- AI Context
- Personal CRM
- Life graph
website: https://dayze.com/
---
