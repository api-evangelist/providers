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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/lifeat/integrations/lifeat-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lifeat-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lifeat/plans/lifeat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifeat-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lifeat/mcp/lifeat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lifeat-mcp.yml
- group: other
  href: https://artifacts.apis.io/lifeat/hosts/lifeat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lifeat-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifeat/vendors/lifeat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lifeat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lifeat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifeat.com/privacy
- group: auth
  href: https://artifacts.apis.io/lifeat/security/lifeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifeat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifeat.com
- group: company
  title: ''
  type: Blog
  url: https://lifeat.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lifeat.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://lifeat.gitbook.io/lifeat
created: '2026-12-23'
description: LifeAt is an immersive digital workspace for deep focus, productivity and well-being. It combines focus music and soundscapes, immersive moving backgrounds and live wallpapers (virtual spaces), a Pomodoro timer, task management and to-do lists, notes, a calendar and co-working ("focus with others") in one app, offered on Free, Pro and Business plans. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/60babc2e4a97ce747f58d8db/61ff2bfa3bd15a6d46775923_Frame%2017.png
layout: provider
mcp_servers:
- description: Hosted documentation MCP server for the LifeAt help center (lifeat.gitbook.io/lifeat), served by GitBook and advertised in the help center's llms.txt ("Agents can also search and read this documentati
  name: LifeAt Docs MCP Server
  slug: lifeat-docs-mcp-server
modified: '2026-12-23'
name: LifeAt
nav: Providers
network: true
overview: 'LifeAt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Focus, Task Management, and Pomodoro.


  LifeAt''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: LifeAt Plans Pricing
  plan_count: 4
  slug: lifeat-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: LifeAt Rate Limits
  slug: lifeat-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LifeAt Domain Security
  slug: lifeat-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lifeat
tags:
- Company
- Productivity
- Focus
- Task Management
- Pomodoro
- Wellbeing
- Remote Work
website: https://lifeat.com
---
