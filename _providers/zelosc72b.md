---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: '九识开放API (Zelos Open API, V3.7) lets partners query companies, stations, stops and unmanned delivery vehicles and dispatch them, adding and cancelling delivery tasks, opening cargo compartments, voice '
  name: Zelos Open API
  slug: zelos-open-api
- description: 生态开放API (Zelos Ecosystem Open API, V1.0) on the 九识天穹 open platform lets ecosystem partners query vehicle FSD service periods and expiring vehicles, fetch a vehicle 3D monitoring page URL, estimate cha
  name: Zelos Ecosystem Open API
  slug: zelos-ecosystem-open-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/zelosc72b/well-known/zelosc72b-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zelosc72b-well-known.yml
- group: operate
  href: https://artifacts.apis.io/zelosc72b/rate-limits/zelosc72b-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zelosc72b-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/zelosc72b/changelog/zelosc72b-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zelosc72b-changelog.yml
- group: design
  href: https://artifacts.apis.io/zelosc72b/conventions/zelosc72b-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zelosc72b-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zelosc72b/authentication/zelosc72b-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zelosc72b-authentication.yml
- group: operate
  href: https://artifacts.apis.io/zelosc72b/lifecycle/zelosc72b-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zelosc72b-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zelosc72b/lifecycle/zelosc72b-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zelosc72b-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zelosc72b/errors/zelosc72b-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zelosc72b-error-codes.yml
- group: other
  href: https://artifacts.apis.io/zelosc72b/hosts/zelosc72b-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zelosc72b-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zelosc72b/security/zelosc72b-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zelosc72b-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zelostech.com.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zopen.zelostech.com.cn/
- group: company
  title: ''
  type: Blog
  url: https://zelostech.com.cn/news.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zelostech.com.cn/privacyPolicy.html
- group: company
  title: ''
  type: Blog
  url: https://zelostech.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://zelostech.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zelos-technology
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zelosc72b
created: '2026-12-02'
description: Zelos (九识, legal entity 九识（苏州）智能科技有限公司, also known as Zelos Technology or Zelostech) is a Chinese autonomous-driving company headquartered in Suzhou that builds L4 driverless urban logistics and same-city freight solutions around its RoboVan unmanned delivery vehicle. Through its 九识天穹开放平台 (Zelos open platform) it offers partners algorithms, interfaces, hardware and scenario solutions, including the z-public component framework and Z-Public SDK for vehicle-side autonomous-driving development. It is listed on the EquityZen secondary market as Zelos.
image: https://zelostech.com.cn/cms1_uploads/logo_cai_73e54e5683.png
layout: provider
modified: '2026-12-22'
name: Zelos
nav: Providers
network: true
overview: 'Zelos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Driving, Autonomous Vehicles, Logistics, and Delivery.


  Zelos'' developer surface includes changelog, authentication, engineering blog, support, and 14 more developer resources.'
plans:
- name: Zelos Plans Pricing
  plan_count: 0
  slug: zelosc72b-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 18
  name: Zelos Rate Limits
  slug: zelosc72b-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 15.1
      score: 9.9
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zelos Authentication
  slug: zelosc72b-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Zelos Domain Security
  slug: zelosc72b-domain-security
  summary_line: no transport/DNS hardening detected
slug: zelosc72b
tags:
- Company
- Autonomous Driving
- Autonomous Vehicles
- Logistics
- Delivery
- Robotics
- Artificial Intelligence
- China
website: https://zelostech.com.cn/
---
