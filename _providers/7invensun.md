---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: auth
  href: https://artifacts.apis.io/7invensun/security/7invensun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7invensun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.7invensun.com/
- group: company
  title: ''
  type: Blog
  url: https://www.7invensun.com/newsRepublic
- group: operate
  title: ''
  type: Support
  url: https://www.7invensun.com/lxwm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.7invensun.com/yszc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7invensun
- group: agent
  href: https://artifacts.apis.io/7invensun/llms/7invensun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7invensun-llms.txt
- group: build
  href: https://artifacts.apis.io/7invensun/packages/7invensun-packages.yml
  title: ''
  type: Packages
  url: packages/7invensun-packages.yml
- group: commercial
  href: https://artifacts.apis.io/7invensun/plans/7invensun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7invensun-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7invensun/rate-limits/7invensun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7invensun-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/7invensun/privacy/7invensun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7invensun-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: The only HTTP API host 7Invensun runs, api.7invensun.com, answers HTTP 401 with the body "请登录" (please log in) on every path including its root and every /.well-known/ path, and no public reference, portal or spec for it is published anywhere — developer., docs. and open.7invensun.com do not resolve, and the aSeeVR device SDK is handed to registered customers and OEM partners from a download center rather than documented publicly.
  evidence:
  - status: 401
    url: https://api.7invensun.com/
  - status: 401
    url: https://api.7invensun.com/v3/api-docs
  - status: 404
    url: https://www.7invensun.com/llms.txt
  - status: 404
    url: https://www.7invensun.com/apis.json
  reason: customer-only-docs
  state: gated
created: '2026-09-05'
description: 7Invensun Technology (Beijing 7invensun Technology Co., Ltd. / 北京七鑫易维信息技术有限公司) is a Beijing-based eye-tracking company founded in 2009 that develops eye-tracking hardware, gaze-estimation algorithms and device SDKs. Its aSee product family spans glasses-style, desktop and high-speed research eye trackers (aSee Glasses, aSee Glasses Elite, aSee Pro, aSee Pro Plus, aSee A series), aSee VR modules embedded in XR headsets, an aSee Mobile developer accessory, and eye-controlled communication aids for people with ALS, high paraplegia and cerebral palsy. The company packages these into solutions for in-vehicle driver monitoring (DMS), spatial computing and XR foveated rendering, phone and tablet gaze interaction, and safety monitoring, and states it serves more than 1,000 customers across research and education, healthcare, energy, transport and aerospace. Its developer surface is a native device SDK distributed from its own download center and through OEM agreements, not a public
  web API.
image: https://img.wanwang.xin/sitefiles10185/10185530/%E7%BD%91%E7%AB%99icon.png
layout: provider
modified: '2026-09-05'
name: 7Invensun Technology
nav: Providers
network: true
overview: '7Invensun Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Eye Tracking, Computer Vision, Artificial Intelligence, and Hardware.


  7Invensun Technology''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: 7Invensun Technology Plans Pricing
  plan_count: 0
  slug: 7invensun-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: 7Invensun Technology Rate Limits
  slug: 7invensun-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 15.1
      score: 3.8
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7invensun/7invensun-2026-10-11T092306.png
security:
- kind: domain-security
  name: 7Invensun Technology Domain Security
  slug: 7invensun-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 7invensun
tags:
- Company
- Eye Tracking
- Computer Vision
- Artificial Intelligence
- Hardware
- Virtual Reality
- Augmented Reality
- Assistive Technology
- Automotive
- China
website: https://www.7invensun.com/
---
