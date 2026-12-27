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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Analytics platform API for measuring traffic, distinguishing humans, bots, and AI agents.
  name: Measure Events API
  slug: measure-events-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/measure-events/plans/measure-events-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/measure-events-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/measure-events/llms/measure-events-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measure-events-llms.txt
- group: agent
  href: https://artifacts.apis.io/measure-events/mcp/measure-events-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/measure-events-mcp.yml
- group: other
  href: https://artifacts.apis.io/measure-events/hosts/measure-events-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measure-events-hosts.yml
- group: auth
  href: https://artifacts.apis.io/measure-events/security/measure-events-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measure-events-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://measure.events/
- group: commercial
  title: ''
  type: Pricing
  url: https://measure.events/pricing
- group: company
  title: ''
  type: Blog
  url: https://measure.events/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://measure.events/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://measure.events/terms
- group: start
  title: ''
  type: SignUp
  url: https://lets.measure.events/sign-up
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://measure.events/openapi.json
  - status: 404
    url: https://lets.measure.events/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Turbo Puffin LLC provides Measure, an analytics platform that distinguishes humans, AI agents, and bots visiting websites. It offers a privacy‑first approach with no cookies or fingerprinting, delivering real‑time traffic insights via a native MCP server. Users can start a 14‑day trial, with pricing at $29 per month for up to 40 sites, and additional sites at $0.50 each. The service emphasizes data minimization, storing only salted hashes for two days, and supports integration through simple script tags.
layout: provider
mcp_servers:
- description: Remote MCP server at measure.events.
  name: Turbo Puffin LLC MCP Server
  slug: measure-events-mcp-yml
modified: '2026-11-18'
name: Turbo Puffin LLC
nav: Providers
network: true
overview: 'Turbo Puffin LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, MCP, Privacy, and Artificial Intelligence.


  Turbo Puffin LLC''s developer surface includes pricing, engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: Turbo Puffin LLC Plans Pricing
  plan_count: 1
  slug: measure-events-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/measure-events/measure-events-2026-12-08T230525.png
security:
- kind: domain-security
  name: Turbo Puffin LLC Domain Security
  slug: measure-events-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: measure-events
tags:
- Company
- Analytics
- MCP
- Privacy
- Artificial Intelligence
- Bots
website: https://measure.events/
---
