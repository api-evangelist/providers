---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FateDial's BaZi MCP Server provides free, open‑source deterministic Chinese calendar tools via a local stdio MCP server.
  name: BaZi MCP Server
  slug: bazi-mcp-server
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fatedial-com/plans/fatedial-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fatedial-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/fatedial-com/cli/fatedial-com-cli.yml
  title: ''
  type: CLI
  url: cli/fatedial-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/fatedial-com/llms/fatedial-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fatedial-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fatedial-com/hosts/fatedial-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fatedial-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fatedial-com/vendors/fatedial-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fatedial-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fatedial-com/packages/fatedial-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fatedial-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fatedial-com/packages/fatedial-com-packages.yml
  title: ''
  type: Packages
  url: packages/fatedial-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fatedial.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fatedial.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fatedial.com/pricing
- group: auth
  href: https://artifacts.apis.io/fatedial-com/security/fatedial-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fatedial-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fatedial.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fatedial.com/developers/bazi-mcp
coverage:
  checked: '2026-12-25'
  detail: The provider offers a local stdio MCP server with no public REST API and no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://fatedial.com/developers/bazi-mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: FateDial provides free, no‑login BaZi and Chinese calendar calculators accessible via a local stdio MCP server. Users can compute Four Pillars BaZi, Zi Wei Dou Shu, Chinese Almanac data, and 2027 Feng Shui Flying Stars directly in the browser without registration. The service is open‑source, published on npm, and its developer documentation is available at https://fatedial.com/developers/bazi-mcp.
image: https://img.fatedial.com/s_1d4d6g2d03715d/share.ad6d269d7f.png
layout: provider
modified: '2026-12-25'
name: FateDial
nav: Providers
network: true
overview: 'FateDial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, BA ZI, Chinese Calendar, Astrology, and Open Source.


  FateDial''s developer surface includes CLI, pricing, documentation, and 10 more developer resources.'
plans:
- name: FateDial Plans Pricing
  plan_count: 2
  slug: fatedial-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FateDial Domain Security
  slug: fatedial-com-domain-security
  summary_line: TLSv1.3
slug: fatedial-com
tags:
- Company
- BA ZI
- Chinese Calendar
- Astrology
- Open Source
website: https://fatedial.com/
---
