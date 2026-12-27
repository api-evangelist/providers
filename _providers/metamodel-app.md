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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The MetaModel developer portal provides API documentation and tools for integrating calculators and MCP tools.
  name: MetaModel API
  slug: metamodel-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/metamodel-app/plans/metamodel-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metamodel-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/metamodel-app/llms/metamodel-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metamodel-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/metamodel-app/mcp/metamodel-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/metamodel-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/metamodel-app/hosts/metamodel-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metamodel-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/metamodel-app/vendors/metamodel-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metamodel-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.metamodel.app/support
- group: start
  title: ''
  type: SignUp
  url: https://www.metamodel.app/auth/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metamodel.app/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.metamodel.app/developers
- group: auth
  href: https://artifacts.apis.io/metamodel-app/security/metamodel-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metamodel-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metamodel.app/
coverage:
  checked: '2026-11-18'
  detail: Developer portal page is a JavaScript‑rendered single‑page app, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.metamodel.app/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MetaModel provides an engineer-to-order (ETO) platform that lets manufacturers quote engineered products quickly. Users can upload spreadsheets or describe requirements, and MetaModel generates live configurators, 3D drawings, and detailed quotes. The service supports calculators for pricing, financing, and design, and offers an open API for developers to integrate calculations into their own applications. It aims to streamline custom product quoting and reduce manual engineering effort.
image: https://www.metamodel.app/og-homepage.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.metamodel.app.
  name: MetaModel MCP Server
  slug: metamodel-app-mcp-yml
modified: '2026-11-18'
name: MetaModel
nav: Providers
network: true
overview: 'MetaModel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Manufacturing, Quoting, and Configurator.


  MetaModel''s developer surface includes support, signup flow, pricing, and 8 more developer resources.'
plans:
- name: MetaModel Plans Pricing
  plan_count: 2
  slug: metamodel-app-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metamodel-app/metamodel-app-2026-12-08T230916.png
security:
- kind: domain-security
  name: MetaModel Domain Security
  slug: metamodel-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metamodel-app
tags:
- Engineering
- Manufacturing
- Quoting
- Configurator
website: https://metamodel.app/
---
