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
- group: company
  title: ''
  type: Blog
  url: https://payrange.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://payrange.com/feed/
- group: auth
  href: https://artifacts.apis.io/payrange/security/payrange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payrange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payrange.com
- group: operate
  title: ''
  type: Support
  url: https://support.payrange.com/hc/en-us/categories/360006635452-Operator-Support
- group: company
  title: ''
  type: Blog
  url: https://www.payrange.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payrange.com/payrange-pricing-plans/
- group: start
  title: ''
  type: Login
  url: https://manage.payrange.com/
created: '2026-07-17'
description: PayRange is a fintech company providing cashless commerce and self-service retail technology for unattended machines. Its platform enables mobile payments, age and identity verification, and access control across laundromats, vending, car washes, campgrounds, hospitality, micro-markets, coffee, and transit ticketing. Hardware includes the BluKey family, BluCheck, and PayStation, paired with a consumer mobile app and an operator Business Management Suite. Backed by GV and Matrix Partners. No public developer API, documentation, or SDK surface was found during enrichment; integrations appear to run through direct partner and licensing channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payrange.png
layout: provider
modified: '2026-10-06'
name: PayRange
nav: Providers
network: true
overview: 'PayRange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Payments, Fintech, and Mobile Payments.


  PayRange''s developer surface includes engineering blog, support, pricing, and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payrange/payrange-2026-08-07T191653.png
security:
- kind: domain-security
  name: PayRange Domain Security
  slug: payrange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payrange
tags:
- Company
- Enterprise
- Payments
- Fintech
- Mobile Payments
- Unattended Retail
- Vending
- IoT
website: https://www.payrange.com
---
