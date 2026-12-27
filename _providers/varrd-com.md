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
    agent_card: flavored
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
  score: 4.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/varrd-com/plans/varrd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varrd-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/varrd-com/llms/varrd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varrd-com-llms.txt
- group: other
  href: https://artifacts.apis.io/varrd-com/a2a/varrd-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/varrd-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/varrd-com/mcp/varrd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/varrd-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/varrd-com/hosts/varrd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varrd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/varrd-com/vendors/varrd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/varrd-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/varrd-com/security/varrd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varrd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varrd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.varrd.com/guides/mcp-trading.html
- group: docs
  title: ''
  type: APIReference
  url: https://app.varrd.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://varrd.com/guides/pricing.html
created: '2026-11-27'
description: VARRD is a fintech company that builds AI‑powered validation, risk management, and prediction‑market tools for trading desks, clearing firms, and brokers. Their platform lets users test trading ideas, guard against over‑fitting, and access quant research without exposing proprietary data. The service is offered both as SaaS and through enterprise integrations, targeting financial institutions seeking data‑driven decision support.
image: https://www.varrd.com/og-image-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.varrd.com.
  name: VARRD MCP Server
  slug: varrd-com-mcp-yml
modified: '2026-11-27'
name: VARRD
nav: Providers
network: true
overview: 'VARRD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Validation, Risk Management, Prediction Markets, Quant Research, and Clearing Firms.


  VARRD''s developer surface includes documentation, API reference, pricing, and 8 more developer resources.'
plans:
- name: VARRD Plans Pricing
  plan_count: 4
  slug: varrd-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: VARRD Domain Security
  slug: varrd-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: varrd-com
tags:
- Validation
- Risk Management
- Prediction Markets
- Quant Research
- Clearing Firms
- Trading Desks
website: https://varrd.com/
---
