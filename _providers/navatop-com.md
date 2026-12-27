---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable contract list for NavaTOP tools
  name: NavaTOP MCP
  slug: navatop-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/navatop-com/llms/navatop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navatop-com-llms.txt
- group: other
  href: https://artifacts.apis.io/navatop-com/hosts/navatop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navatop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/navatop-com/vendors/navatop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navatop-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/navatop-com/security/navatop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navatop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://navatop.com/
- group: company
  title: ''
  type: About
  url: https://navatop.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navatop.com/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://navatop.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NavaTOP is a small, independent group of developers based in Vietnam that builds free, single-purpose tools for individuals and small businesses. Their philosophy is one job per tool, no unnecessary subscriptions, and minimal account requirements. They operate without external investors, focusing on fast, lightweight web applications that run directly in the browser. The team invites community feedback via email and aims to expand their suite of utilities while keeping them free by default.
image: https://navatop.com/og.png
layout: provider
modified: '2026-11-19'
name: NavaTOP
nav: Providers
network: true
overview: NavaTOP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tools, Free Software, Small Business, Vietnam, and Open Source.
random_paper: 5
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NavaTOP Domain Security
  slug: navatop-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: navatop-com
tags:
- Tools
- Free Software
- Small Business
- Vietnam
- Open Source
website: https://navatop.com/
---
