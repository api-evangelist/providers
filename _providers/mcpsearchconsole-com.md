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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API providing Google Search Console data via MCP server.
  name: Search Console MCP API
  slug: search-console-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mcpsearchconsole-com/plans/mcpsearchconsole-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpsearchconsole-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mcpsearchconsole-com/llms/mcpsearchconsole-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpsearchconsole-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpsearchconsole-com/well-known/mcpsearchconsole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpsearchconsole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpsearchconsole-com/hosts/mcpsearchconsole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpsearchconsole-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpsearchconsole.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mcpsearchconsole.com/login
- group: company
  title: ''
  type: Blog
  url: https://mcpsearchconsole.com/blog
- group: auth
  href: https://artifacts.apis.io/mcpsearchconsole-com/security/mcpsearchconsole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpsearchconsole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpsearchconsole.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcpsearchconsole.com/mcp
  - status: 200
    url: https://mcpsearchconsole.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Search Console MCP provides a hosted read‑only Google Search Console server that connects Search Console data to AI assistants like Claude, ChatGPT, or Cursor. It offers a free plan with basic access and a paid tier at €4.99 per month for extended usage. The service is designed for developers to integrate Search Console metrics into AI workflows without needing API keys, emphasizing simplicity and privacy.
layout: provider
modified: '2026-11-18'
name: Search Console MCP
nav: Providers
network: true
overview: 'Search Console MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Search Console, AI Integration, read-only API, Google, and Software-as-a-Service.


  Search Console MCP''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Search Console MCP Plans Pricing
  plan_count: 3
  slug: mcpsearchconsole-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/mcpsearchconsole-com/mcpsearchconsole-com-2026-12-08T230500.png
security:
- kind: domain-security
  name: Search Console MCP Domain Security
  slug: mcpsearchconsole-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mcpsearchconsole-com
tags:
- Search Console
- AI Integration
- read-only API
- Google
- Software-as-a-Service
website: https://mcpsearchconsole.com/
---
