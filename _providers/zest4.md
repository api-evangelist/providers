---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/zest4/vendors/zest4-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zest4-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/zest4/plans/zest4-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zest4-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zest4/well-known/zest4-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zest4-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/zest4/well-known/zest4-homecare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zest4-homecare-security.txt
- group: auth
  href: https://artifacts.apis.io/zest4/well-known/zest4-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zest4-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/zest4/well-known/zest4-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zest4-well-known.yml
- group: other
  href: https://artifacts.apis.io/zest4/hosts/zest4-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zest4-hosts.yml
- group: build
  href: https://artifacts.apis.io/zest4/integrations/zest4-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zest4-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://homecare.zest.jp/login
- group: other
  title: ''
  type: Leadership
  url: https://zest.jp/seminar/partner/shibuya/management
- group: docs
  title: ''
  type: Documentation
  url: https://dev.homecare.zest.jp/
- group: auth
  href: https://artifacts.apis.io/zest4/security/zest4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zest4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zest.jp/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zest4
- group: commercial
  title: ''
  type: Pricing
  url: https://zest.jp/price
- group: company
  title: ''
  type: Blog
  url: https://zest.jp/column
- group: company
  title: ''
  type: News
  url: https://zest.jp/corporate/news
- group: company
  title: ''
  type: About
  url: https://zest.jp/corporate/aboutus
- group: operate
  title: ''
  type: Support
  url: https://zest.jp/corporate/contact
- group: auth
  title: ''
  type: Security
  url: https://zest.jp/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zest.jp/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zest.jp/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zest_inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCwJTB4EzOVDhg2BDXImNvsw
created: '2026-12-02'
description: ZEST (株式会社ゼスト, ZEST Inc.) is a Tokyo-based software company that provides ZEST, a cloud revenue-improvement platform for home medical care, home-visit nursing and home-care providers in Japan. Its products automate and optimise visit scheduling and routes (ZEST SCHEDULE), support field staff (ZEST HUB), visualise business performance (ZEST BOARD), digitise sales and referral relationships (ZEST RRM) and enable multi-professional collaboration (ZEST MEET). No public developer API is advertised on its site.
image: https://storage.googleapis.com/production-os-assets/assets/94b4db8e-e0e8-4d97-975e-3df974df69fd
layout: provider
modified: '2026-12-02'
name: ZEST
nav: Providers
network: true
overview: 'ZEST is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Home Visit Nursing, and Scheduling.


  ZEST''s developer surface includes documentation, pricing, engineering blog, product news, support, YouTube channel, and 18 more developer resources.'
plans:
- name: ZEST Plans Pricing
  plan_count: 1
  slug: zest4-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: ZEST Rate Limits
  slug: zest4-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZEST Domain Security
  slug: zest4-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zest4
tags:
- Company
- Healthcare
- Home Care
- Home Visit Nursing
- Scheduling
- Route Optimization
- Software-as-a-Service
- Japan
website: https://zest.jp/
---
