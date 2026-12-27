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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/weibo/hosts/weibo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weibo-hosts.yml
- group: build
  href: https://artifacts.apis.io/weibo/packages/weibo-packages.yml
  title: ''
  type: SDKs
  url: packages/weibo-packages.yml
- group: build
  href: https://artifacts.apis.io/weibo/packages/weibo-packages.yml
  title: ''
  type: Packages
  url: packages/weibo-packages.yml
- group: auth
  href: https://artifacts.apis.io/weibo/security/weibo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weibo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weibo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.weibo.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://open.weibo.com
- group: docs
  title: ''
  type: APIReference
  url: https://open.weibo.com/wiki/API
coverage:
  checked: '2026-10-14'
  detail: API spec endpoints return 502 and the main site serves only a JavaScript shell, preventing machine-readable discovery.
  evidence:
  - status: 502
    url: https://api.weibo.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Weibo is a Chinese microblogging platform, often described as the Chinese equivalent of Twitter. It provides a social networking service where users can post, share, and interact with short messages, images, and videos. Weibo offers a range of data APIs for developers to access public posts, user profiles, trends, and analytics, supporting commercial and research use cases. The platform is operated by Sina Corporation and serves hundreds of millions of active users worldwide, making it a significant source of social media data.
layout: provider
modified: '2026-10-13'
name: Weibo
nav: Providers
network: true
overview: 'Weibo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Microblogging, and China.


  Weibo''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.8
  provenance: null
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
screenshot: https://apis.io/screenshots/weibo/weibo-2026-11-03T150115.png
security:
- kind: domain-security
  name: Weibo Domain Security
  slug: weibo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: weibo
tags:
- Company
- Social Media
- Microblogging
- China
website: https://weibo.com
---
