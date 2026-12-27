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
- description: ESPN no longer offers a public developer API. Its public API program was retired in 2014, and developer.espn.com now serves an empty page.
  name: ESPN API
  slug: espn-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/espn/hosts/espn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/espn-hosts.yml
- group: other
  href: https://artifacts.apis.io/espn/vendors/espn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/espn-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.espn.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/espn
- group: auth
  href: https://artifacts.apis.io/espn/security/espn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.espn.com
coverage:
  checked: '2026-10-14'
  detail: ESPN developer site returns a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 202
    url: https://www.espn.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: ESPN, the worldwide leader in sports broadcasting, provides comprehensive coverage of live events, news, scores, and analysis across a multitude of sports. Through its digital platforms, ESPN delivers real-time updates, video highlights, and in-depth articles to fans globally. The company also offers a suite of APIs that enable developers to integrate sports data, media content, and interactive features into applications, enhancing user engagement with timely and accurate sports information.
image: https://a1.espncdn.com/combiner/i?img=%2Fi%2Fespn%2Fespn_logos%2Fespn_red.png
layout: provider
modified: '2026-10-13'
name: ESPN
nav: Providers
network: true
overview: 'ESPN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Media, and Broadcasting.


  ESPN''s developer surface includes support and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/espn/espn-2026-11-03T131623.png
security:
- kind: domain-security
  name: ESPN Domain Security
  slug: espn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: espn
tags:
- Company
- Sports
- Media
- Broadcasting
website: https://www.espn.com
---
