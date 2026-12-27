---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'HPSILab API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HPSILab API
  slug: hpsilab-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/hpsilab-com/plans/hpsilab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hpsilab-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hpsilab-com/rules/hpsilab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hpsilab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hpsilab-com/vocabulary/hpsilab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hpsilab-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/hpsilab-com/authentication/hpsilab-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hpsilab-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hpsilab-com/conformance/hpsilab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hpsilab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hpsilab-com/llms/hpsilab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hpsilab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hpsilab-com/a2a/hpsilab-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hpsilab-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hpsilab-com/mcp/hpsilab-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hpsilab-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hpsilab-com/well-known/hpsilab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hpsilab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hpsilab-com/hosts/hpsilab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hpsilab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hpsilab-com/vendors/hpsilab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hpsilab-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hpsilab-com/packages/hpsilab-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hpsilab-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hpsilab-com/packages/hpsilab-com-packages.yml
  title: ''
  type: Packages
  url: packages/hpsilab-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hpsilab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hpsilab.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hpsilab.com/pricing
- group: start
  title: ''
  type: Login
  url: https://hpsilab.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://hpsilab.com/developer/v2
- group: auth
  href: https://artifacts.apis.io/hpsilab-com/security/hpsilab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hpsilab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hpsilab.com/
coverage:
  checked: '2026-11-11'
  detail: Developer portal provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://hpsilab.com/developer/v2
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HPSILab provides a Quant Finance MCP server for AI agents and developers, offering stock and options analytics, risk signals, Monte Carlo analysis, volatility tools, and market data through both MCP and a REST API. Users can watch three stocks for free with important risk change alerts, while paid plans extend access to ten stocks, pre‑trade checks, decision intelligence, and advanced analytics such as option pressure, implied volatility, and strategy backtesting.
image: https://hpsilab.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.hpsilab.com.
  name: HPSILab MCP Server
  slug: hpsilab-com-mcp-yml
modified: '2026-11-11'
name: HPSILab
nav: Providers
network: true
overview: 'HPSILab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Quant, Artificial Intelligence, Stocks, and Options.


  The HPSILab catalog on APIs.io includes 1 Spectral governance ruleset.


  HPSILab''s developer surface includes authentication, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: HPSILab Plans Pricing
  plan_count: 2
  slug: hpsilab-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: HPSILab API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: hpsilab-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 28.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hpsilab-com/hpsilab-com-2026-12-08T215209.png
security:
- kind: authentication
  name: HPSILab Authentication
  slug: hpsilab-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HPSILab Domain Security
  slug: hpsilab-com-domain-security
  summary_line: TLSv1.3
slug: hpsilab-com
tags:
- Finance
- Quant
- Artificial Intelligence
- Stocks
- Options
website: https://hpsilab.com/
---
