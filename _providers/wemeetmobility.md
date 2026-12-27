---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: 'ROOUTY (Wemeet Mobility) advertises an "API Integration" for orders: "Connect Roouty to ERP, OMS, or WMS effortlessly." No public API reference, base URL or machine-readable contract is published; acc'
  name: ROOUTY API
  slug: roouty-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wemeetmobility/plans/wemeetmobility-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wemeetmobility-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wemeetmobility/hosts/wemeetmobility-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wemeetmobility-hosts.yml
- group: other
  href: https://artifacts.apis.io/wemeetmobility/vendors/wemeetmobility-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wemeetmobility-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wemeetmobility.com/
- group: auth
  href: https://artifacts.apis.io/wemeetmobility/security/wemeetmobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wemeetmobility-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wemeetmobility.com/en
- group: company
  title: ROOUTY
  type: ProductWebsite
  url: https://www.roouty.com/en
- group: company
  title: ''
  type: Blog
  url: https://blog.roouty.com/
- group: company
  title: ''
  type: News
  url: https://www.wemeetmobility.com/news
- group: operate
  title: ROOUTY FAQ
  type: Support
  url: https://roouty.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.roouty.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policy.roouty.io/policy_privacy
- group: company
  title: ''
  type: Careers
  url: https://www.wemeetmobility.com/recruit/job-posting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wemeetmobility/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@wemeetmobility
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wemeetmobility
coverage:
  checked: '2026-12-25'
  detail: ROOUTY's site advertises an order API that connects to ERP, OMS and WMS, but it publishes no reference, base URL or spec, and integration is requested through a Google Forms inquiry linked from roouty.com. dev.wemeetmobility.com is a copy of the corporate site, not a developer portal.
  evidence:
  - status: 200
    url: https://www.roouty.com/en
  - status: 200
    url: https://dev.wemeetmobility.com/
  - status: 200
    url: https://www.wemeetmobility.com/en
  reason: sales-gate
  state: gated
created: '2026-12-25'
description: 'Wemeet Mobility (위밋모빌리티, 주식회사 위밋모빌리티) is a Seoul-based logistics technology company offering LIO (Logistics Intelligence Optimization): it diagnoses customers'' logistics flows with data and optimizes them with AI-driven dispatch, route optimization, delivery control and BLE cold-chain monitoring. Its main product is ROOUTY (루티), a route-planning and delivery-management platform with driver apps, the ROOUTY PRO, ROOUTY ONE and ROOUTY PLUS editions and the Cold-Eye cold-chain service; the ROOUTY site says its API integrates with existing ERP, OMS and WMS systems. The company was renamed from Wemeet Place in 2022.'
image: https://www.wemeetmobility.com/og/wemeetmobility.png
layout: provider
modified: '2026-12-25'
name: Wemeet Mobility
nav: Providers
network: true
overview: 'Wemeet Mobility is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Route Optimization, Delivery Management, and Last Mile Delivery.


  Wemeet Mobility''s developer surface includes documentation, engineering blog, product news, support, YouTube channel, and 11 more developer resources.'
plans:
- name: Wemeet Mobility Plans Pricing
  plan_count: 1
  slug: wemeetmobility-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Wemeet Mobility Rate Limits
  slug: wemeetmobility-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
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
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wemeet Mobility Domain Security
  slug: wemeetmobility-domain-security
  summary_line: TLSv1.3
slug: wemeetmobility
tags:
- Company
- Logistics
- Route Optimization
- Delivery Management
- Last Mile Delivery
- Cold Chain
- Artificial Intelligence
- South Korea
website: https://www.wemeetmobility.com/en
---
