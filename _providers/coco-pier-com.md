---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Structured macroeconomic context (CPI, NFP, PCE, ISM), central-bank policy changes and deterministic post-event FX market reactions for AI agents, served as a hosted remote MCP server at https://fx.co
  name: FXContext
  slug: fxcontext
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/coco-pier-com/integrations/coco-pier-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coco-pier-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coco-pier-com/plans/coco-pier-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coco-pier-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coco-pier-com/conventions/coco-pier-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coco-pier-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coco-pier-com/authentication/coco-pier-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coco-pier-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coco-pier-com/lifecycle/coco-pier-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coco-pier-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coco-pier-com/lifecycle/coco-pier-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coco-pier-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/coco-pier-com/mcp/coco-pier-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coco-pier-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/coco-pier-com/hosts/coco-pier-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coco-pier-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coco-pier-com/vendors/coco-pier-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coco-pier-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coco-pier-com/security/coco-pier-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coco-pier-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coco-pier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coco-pier.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://coco-pier.com/docs/#connect
- group: company
  title: ''
  type: Blog
  url: https://blog.coco-pier.com/
created: '2026-11-04'
description: 'Coco Pier (coco-pier.com, also served at fx.coco-pier.com) publishes FXContext, "macro intelligence for FX agents": a free hosted remote MCP server (Streamable HTTP at https://fx.coco-pier.com/mcp, no account, sign-in or API key) plus a REST endpoint (GET /api/v1/summary) giving AI agents structured macroeconomic context for US CPI, Nonfarm Payrolls, PCE and ISM Manufacturing/Services releases, Federal Reserve, ECB, Bank of England and Bank of Japan policy-statement changes, upcoming calendar risks, historical analogs and deterministic post-event market reactions for EURUSD, GBPUSD and USDJPY. Its six documented MCP tools include get_event_context, get_central_bank_changes, get_market_reaction and get_upcoming_risks. The site states it provides no trade signals or predictions.'
image: https://coco-pier.com/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at fx.coco-pier.com over streamable HTTP; 6 tools listed.
  name: FXContext MCP Server
  slug: fxcontext
modified: '2026-11-04'
name: Coco Pier
nav: Providers
network: true
overview: 'Coco Pier is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Foreign Exchange, Macroeconomics, Financial Data, and Central Banks.


  Coco Pier''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 10 more developer resources.'
plans:
- name: Coco Pier Plans Pricing
  plan_count: 1
  slug: coco-pier-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Coco Pier Rate Limits
  slug: coco-pier-com-rate-limits
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.25
      facet: regulatory
      mean: 20.4
      score: 5.4
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coco Pier Authentication
  slug: coco-pier-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coco Pier Domain Security
  slug: coco-pier-com-domain-security
  summary_line: TLSv1.3
slug: coco-pier-com
tags:
- Company
- Foreign Exchange
- Macroeconomics
- Financial Data
- Central Banks
- Economic Calendar
- MCP
- AI Agents
website: https://coco-pier.com/
---
