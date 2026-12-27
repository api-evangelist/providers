---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract (MCP) listing EnerviaPower tools.
  name: EnerviaPower MCP
  slug: enerviapower-mcp
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/enerviapower-com/llms/enerviapower-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enerviapower-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/enerviapower-com/mcp/enerviapower-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enerviapower-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/enerviapower-com/well-known/enerviapower-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enerviapower-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/enerviapower-com/hosts/enerviapower-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enerviapower-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/enerviapower-com/vendors/enerviapower-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enerviapower-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.enerviapower.com/news
- group: auth
  href: https://artifacts.apis.io/enerviapower-com/security/enerviapower-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enerviapower-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enerviapower.com/
- group: company
  title: ''
  type: Blog
  url: https://www.enerviapower.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.enerviapower.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enerviapower.com/privacy
- group: other
  href: https://artifacts.apis.io/enerviapower-com/privacy/enerviapower-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enerviapower-com-privacy-policy.yml
created: '2026-11-06'
description: راهکارهای پیشرفته ذخیره‌سازی انرژی (BESS)، اینورتر هیبرید و انرژی خورشیدی برای مصارف مسکونی، تجاری و صنعتی؛ به همراه خدمات نصب، بازدید، تعمیر و تعویض. راهکارهای ذخیره‌سازی انرژی، برق خورشیدی و برق اضطراری با باتری LiFePO4 — خانگی، تجاری و صنعتی.
image: https://www.enerviapower.com/images/brand/logo-full.webp
layout: provider
mcp_servers:
- description: Remote MCP server at www.enerviapower.com.
  name: Enervia Power MCP Server
  slug: enerviapower-com-mcp-yml
modified: '2026-11-06'
name: Enervia Power
nav: Providers
network: true
overview: 'Enervia Power is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include BESS and Enervia Power.


  Enervia Power''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enervia Power Authentication
  slug: enerviapower-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Enervia Power Domain Security
  slug: enerviapower-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: enerviapower-com
tags:
- BESS
- Enervia Power
website: https://enerviapower.com/
---
