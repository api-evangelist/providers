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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/atomic-industries/hosts/atomic-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomic-industries-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomic-industries/vendors/atomic-industries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomic-industries-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atomic-industries/security/atomic-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomic.industries/
- group: company
  title: ''
  type: Blog
  url: https://blog.atomic.industries/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomic.industries/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomic.industries/terms
coverage:
  checked: '2026-12-09'
  detail: Atomic Industries is an injection-molding and tooling manufacturer whose JavaScript site (atomic.industries, capabilities.atomic.industries) offers only a sales quote form and an equipment manifest, with no developer docs, contract, MCP server or SDK; api.atomic.industries does not resolve.
  evidence:
  - status: 200
    url: https://atomic.industries/
  - status: 200
    url: https://atomic.industries/quote
  - status: 200
    url: https://capabilities.atomic.industries/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Atomic Industries is a Y Combinator-backed, Detroit-area manufacturer of injection-molded parts that designs and builds production molds in house, using physics-based simulation and an AI-native engineering stack to move customers from part design to mass production. It runs tooling in Warren and production in Shelby, Michigan, serving automotive, rail, industrial, consumer and defense programs. It publishes no public developer API; work is scoped through a quote request.
image: https://atomic.industries/og-image.png
layout: provider
modified: '2026-12-09'
name: Atomic Industries
nav: Providers
network: true
overview: 'Atomic Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Injection Molding, Tooling, and Industrial AI.


  Atomic Industries'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atomic Industries Domain Security
  slug: atomic-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atomic-industries
tags:
- Company
- Manufacturing
- Injection Molding
- Tooling
- Industrial AI
- Simulation
- Automotive
website: https://atomic.industries/
---
