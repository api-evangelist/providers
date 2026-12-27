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
  href: https://artifacts.apis.io/packaging-corp-of-america/hosts/packaging-corp-of-america-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/packaging-corp-of-america-hosts.yml
- group: other
  href: https://artifacts.apis.io/packaging-corp-of-america/vendors/packaging-corp-of-america-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/packaging-corp-of-america-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.packagingcorp.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.packagingcorp.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/packaging-corp-of-america/security/packaging-corp-of-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packaging-corp-of-america-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pca
- group: company
  title: ''
  type: Website
  url: https://www.packagingcorp.com
- group: company
  title: ''
  type: Blog
  url: https://www.packagingcorp.com/feed/
coverage:
  checked: '2026-12-22'
  detail: Packaging Corporation of America provides no public API surface and its website contains no developer documentation.
  evidence:
  - status: 200
    url: https://www.packagingcorp.com
  reason: not-a-software-company
  state: none
created: '2026-03-21'
description: Packaging Corporation of America (PCA) is a leading provider of corrugated packaging solutions in the United States, serving food, beverage, industrial and e‑commerce customers. The company offers a broad portfolio of services including packaging design, testing, optimization, project management, and standards & certifications. PCA emphasizes sustainable growth, responsible environmental practices, and long‑term relationships with its clients. The corporate site provides extensive information on senior management, community outreach, investor relations, and corporate governance, but no public APIs are currently documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packaging-corp-of-america.png
layout: provider
modified: '2026-04-28'
name: Packaging Corporation of America
nav: Providers
network: true
overview: 'Packaging Corporation of America is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Containerboard, Corrugated Packaging, Fortune 500, Manufacturing, and Packaging.


  Packaging Corporation of America''s developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: Packaging Corporation of America Schedules Conference ...
  url: https://www.barchart.com/story/news/34819629/packaging-corporation-of-america-schedules-conference-call-to-discuss-third-quarter-2025-operating-results
- date: ''
  title: Packaging Corp of America schedules Q1 2026 earnings call
  url: https://intellectia.ai/news/monitor/packaging-corp-of-america-schedules-q1-2026-earnings-call
- date: ''
  title: Packaging Corp of America tops profit estimates as box ...
  url: https://seekingalpha.com/news/4578344-packaging-corp-of-america-tops-profit-estimates-as-box-demand-improves
- date: ''
  title: Packaging Corp of America stock (US6951561022)
  url: https://www.ad-hoc-news.de/boerse/news/ueberblick/packaging-corp-of-america-stock-us6951561022-earnings-momentum-and/69384919
- date: ''
  title: Orion Press Releases
  url: https://www.orionlabs.io/category/press-releases/
random_paper: 39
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
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/packaging-corp-of-america/packaging-corp-of-america-2026-06-20T191310.png
security:
- kind: domain-security
  name: Packaging Corporation of America Domain Security
  slug: packaging-corp-of-america-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packaging-corp-of-america
tags:
- Containerboard
- Corrugated Packaging
- Fortune 500
- Manufacturing
- Packaging
website: https://www.packagingcorp.com
---
