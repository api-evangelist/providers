---
access_model:
  confidence: low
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/grapecity-com-cn/hosts/grapecity-com-cn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grapecity-com-cn-hosts.yml
- group: build
  href: https://artifacts.apis.io/grapecity-com-cn/packages/grapecity-com-cn-packages.yml
  title: ''
  type: SDKs
  url: packages/grapecity-com-cn-packages.yml
- group: build
  href: https://artifacts.apis.io/grapecity-com-cn/packages/grapecity-com-cn-packages.yml
  title: ''
  type: Packages
  url: packages/grapecity-com-cn-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.grapecity.com.cn/solutions/huozige/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grapecity.com.cn/aboutus/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.grapecity.com.cn/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grapecity.com.cn/solutions/wyn/help/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/grapecity-com-cn/security/grapecity-com-cn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grapecity-com-cn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grapecity.com.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.grapecity.com.cn/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.grapecity.com.cn/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GrapeCity
- group: operate
  title: ''
  type: Support
  url: https://www.grapecity.com.cn/
- group: company
  title: ''
  type: Blog
  url: https://www.grapecity.com.cn/blogs
- group: other
  href: https://artifacts.apis.io/grapecity-com-cn/privacy/grapecity-com-cn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grapecity-com-cn-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: The public documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://www.grapecity.com.cn/solutions/wyn/help/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: GrapeCity (葡萄城) is a professional software development technology and low‑code platform provider with over 40 years of technical accumulation. It focuses on software development technologies, empowering developers with a suite of controls, low‑code solutions, BI tools and services, offering one‑stop solutions that help enterprises improve development efficiency and innovate.
image: https://www.grapecity.com.cn/en/favicon/apple-touch-icon.png
layout: provider
modified: '2026-10-30'
name: grapecity-com-cn
nav: Providers
network: true
overview: 'grapecity-com-cn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Low-Code, Developer Tools, Business Intelligence, and China.


  grapecity-com-cn''s developer surface includes getting-started guide, documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grapecity-com-cn/grapecity-com-cn-2026-11-03T133019.png
security:
- kind: authentication
  name: grapecity-com-cn Authentication
  slug: grapecity-com-cn-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: grapecity-com-cn Domain Security
  slug: grapecity-com-cn-domain-security
  summary_line: TLSv1.2
slug: grapecity-com-cn
tags:
- Software
- Low-Code
- Developer Tools
- Business Intelligence
- China
website: https://grapecity.com.cn/
---
