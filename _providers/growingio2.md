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
  href: https://artifacts.apis.io/growingio2/hosts/growingio2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growingio2-hosts.yml
- group: build
  href: https://artifacts.apis.io/growingio2/packages/growingio2-packages.yml
  title: ''
  type: Packages
  url: packages/growingio2-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.growingio.com/
- group: build
  title: ''
  type: SDKs
  url: https://help.growingio.com/v3/product-faq/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://www.growingio.com/news
- group: docs
  title: ''
  type: APIReference
  url: https://docs.growingio.com/v3/developer-manual/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.growingio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/growingio
- group: auth
  href: https://artifacts.apis.io/growingio2/security/growingio2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growingio2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.growingio.com
coverage:
  checked: '2026-12-03'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.growingio.com/v3/developer-manual/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GrowingIO provides a comprehensive analytics platform that helps businesses understand user behavior across web, mobile, and offline channels. Their solution offers data-driven insights, real-time tracking, and tools for growth hacking, enabling companies to optimize marketing, product development, and customer engagement. The platform supports integration with various data sources and offers features such as cohort analysis, funnel tracking, and automated reporting, catering to enterprises seeking to enhance digital growth and operational efficiency.
layout: provider
modified: '2026-12-02'
name: GrowingIO
nav: Providers
network: true
overview: 'GrowingIO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Marketing, Growth, Data, and Platform.


  GrowingIO''s developer surface includes support, API reference, documentation, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growingio2/growingio2-2026-12-08T213437.png
security:
- kind: domain-security
  name: GrowingIO Domain Security
  slug: growingio2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: growingio2
tags:
- Analytics
- Marketing
- Growth
- Data
- Platform
website: https://www.growingio.com
---
