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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API referenced in Ganty developer portal
  name: Ganty API
  slug: ganty-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ganty-app/plans/ganty-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ganty-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ganty-app/llms/ganty-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ganty-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ganty-app/mcp/ganty-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ganty-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ganty-app/well-known/ganty-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ganty-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ganty-app/hosts/ganty-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ganty-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ganty-app/vendors/ganty-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ganty-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://ganty.app/en/help
- group: company
  title: ''
  type: Newsroom
  url: https://ganty.app/en/news
- group: auth
  href: https://artifacts.apis.io/ganty-app/security/ganty-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ganty-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ganty.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ganty.app/en/
- group: docs
  title: ''
  type: Documentation
  url: https://ganty.app/en/guide
- group: docs
  title: ''
  type: APIReference
  url: https://ganty.app/en/integrations/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://ganty.app/en/guide/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ganty.app/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ganty.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ganty.app/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://ganty.app/en/blog
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are HTML without a published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://ganty.app/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Ganty provides a free AI‑powered Gantt chart maker that lets users create, edit, and share project schedules online. The platform offers drag‑and‑drop scheduling, automatic dependency handling, and AI‑generated timelines from simple project descriptions. It targets teams of up to three members with a no‑credit‑card free tier, and includes features such as task dependencies, resource allocation, and multiple chart views. Ganty also supplies resources, case studies, and integration options for various workflows.
image: https://ganty.app/en/opengraph-image.png?7acb0c961509a4fd
layout: provider
mcp_servers:
- description: Remote MCP server at ganty.app.
  name: Ganty MCP Server
  slug: ganty-app-mcp-yml
modified: '2026-11-09'
name: Ganty
nav: Providers
network: true
overview: 'Ganty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Project Management, Gantt, and Scheduling.


  Ganty''s developer surface includes support, documentation, API reference, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Ganty Plans Pricing
  plan_count: 4
  slug: ganty-app-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 25.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ganty-app/ganty-app-2026-12-08T211403.png
security:
- kind: domain-security
  name: Ganty Domain Security
  slug: ganty-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ganty-app
tags:
- Company
- Artificial Intelligence
- Project Management
- Gantt
- Scheduling
website: https://ganty.app/
---
