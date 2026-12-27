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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/lux-foods/hosts/lux-foods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lux-foods-hosts.yml
- group: other
  href: https://artifacts.apis.io/lux-foods/vendors/lux-foods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lux-foods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lux-foods/security/lux-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lux-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luxfoods.xyz
- group: company
  title: ''
  type: Blog
  url: https://www.luxfoods.xyz/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.luxfoods.xyz/media/
created: '2026-12-23'
description: Lux Foods (Lux Foods Inc., San Francisco, California; Y Combinator Fall 2026) is an agricultural biomanufacturing company growing premium fruit without sunlight. It engineers compact, fruit-dominant plants for sugar-fed vessel culture under low light, multiplies them through asexual cloning, and designs the biology and robotic workflow together so that production scales by repeating a unit rather than reproducing an outdoor farm indoors. Lux Foods publishes no public developer API.
image: https://www.luxfoods.xyz/images/luxfoods-leaf-192.png
layout: provider
modified: '2026-12-23'
name: Lux Foods
nav: Providers
network: true
overview: 'Lux Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Food, Biomanufacturing, and Controlled Environment Agriculture.


  Lux Foods'' developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Lux Foods Plans Pricing
  plan_count: 0
  slug: lux-foods-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Lux Foods Rate Limits
  slug: lux-foods-rate-limits
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lux Foods Domain Security
  slug: lux-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lux-foods
tags:
- Company
- Agriculture
- Food
- Biomanufacturing
- Controlled Environment Agriculture
- Plant Biotechnology
- Y Combinator
website: https://www.luxfoods.xyz
---
