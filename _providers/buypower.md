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
  href: https://artifacts.apis.io/buypower/hosts/buypower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buypower-hosts.yml
- group: other
  href: https://artifacts.apis.io/buypower/vendors/buypower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buypower-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://blog.buypower.ng/tag/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.buypower.ng/
- group: company
  title: ''
  type: Blog
  url: https://blog.buypower.ng/
- group: auth
  href: https://artifacts.apis.io/buypower/security/buypower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buypower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.buypower.ng
coverage:
  checked: '2026-12-13'
  detail: The main site returns a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.buypower.ng
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: 'BuyPower is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-13'
name: BuyPower
nav: Providers
network: true
overview: 'BuyPower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  BuyPower''s developer surface includes getting-started guide, documentation, engineering blog, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 7.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 26.8
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuyPower Domain Security
  slug: buypower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buypower
tags:
- Company
website: http://www.buypower.ng
---
