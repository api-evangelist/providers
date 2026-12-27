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
- description: API for Wenco Mining Systems fleet management platform.
  name: Wenco Mining API
  slug: wenco-mining-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/wenco-mining-systems/hosts/wenco-mining-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wenco-mining-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/wenco-mining-systems/vendors/wenco-mining-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wenco-mining-systems-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.wencomine.com/resources/news
- group: auth
  href: https://artifacts.apis.io/wenco-mining-systems/security/wenco-mining-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wenco-mining-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wencomine.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wencomine.com/resources/blog
- group: other
  title: ''
  type: Resources
  url: https://www.wencomine.com/resources
- group: operate
  title: ''
  type: Contact
  url: https://www.wencomine.com/contact
- group: commercial
  title: ''
  type: Legal
  url: https://www.wencomine.com/legal
coverage:
  checked: '2026-11-28'
  detail: OpenAPI discovery URLs on api.wencomine.com and trust.wencomine.com returned HTML pages, not machine‑readable specs.
  evidence:
  - status: 200
    url: https://trust.wencomine.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wenco Mining Systems provides advanced fleet management and automation solutions for mining operations. Their platform integrates dispatching, machine guidance, asset health monitoring, and data reporting to improve productivity, safety, and cost efficiency across mines worldwide. Leveraging real-time data and cloud services, Wenco helps mining companies optimize equipment utilization, reduce downtime, and enhance operational visibility.
image: https://cdn.prod.website-files.com/5fc81643ff1b2d4f89f0ee53/60106d3f3fb5ed1cd4de3343_Wenco%20Hero_med%20res.jpg
layout: provider
modified: '2026-11-28'
name: Wenco Mining Systems
nav: Providers
network: true
overview: 'Wenco Mining Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Fleet Management, Automation, and Data Analytics.


  Wenco Mining Systems'' developer surface includes engineering blog, legal docs, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wenco Mining Systems Domain Security
  slug: wenco-mining-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wenco-mining-systems
tags:
- Company
- Mining
- Fleet Management
- Automation
- Data Analytics
website: https://www.wencomine.com/
---
