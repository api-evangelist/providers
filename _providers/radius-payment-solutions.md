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
  href: https://artifacts.apis.io/radius-payment-solutions/hosts/radius-payment-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radius-payment-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/radius-payment-solutions/vendors/radius-payment-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radius-payment-solutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.radius.com/en-us/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.radius.com/en-gb/support/
- group: auth
  title: ''
  type: Security
  url: https://www.radius.com/en-gb/telematics/vehicle-cameras/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.radius.com/en-us/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.radius.com/en-gb/telematics/explained/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.radius.com/en-us/news/
- group: start
  title: ''
  type: Login
  url: https://www.radius.com/en-gb/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.radius.com/en-gb/business-energy/management/
- group: docs
  title: ''
  type: Documentation
  url: https://www.radius.com/en-gb/support/expenses/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.radius.com/en-us/blog/
- group: auth
  href: https://artifacts.apis.io/radius-payment-solutions/security/radius-payment-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radius-payment-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radius.com
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are HTML without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.radius.com/en-gb/support/expenses/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Radius Payment Solutions provides fleet mobility, telematics, and fuel card services for businesses in the United States and United Kingdom. Their platform offers vehicle tracking, asset monitoring, electric vehicle charging solutions, and a range of fuel card options for commercial fleets, enabling real-time data, compliance reporting, and optimized route planning.
image: https://cms-radius-com-bucket.s3.eu-west-2.amazonaws.com/meta_home_9914df4c89.png
layout: provider
modified: '2026-12-17'
name: Radius Payment Solutions
nav: Providers
network: true
overview: 'Radius Payment Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telematics, Vehicle Tracking, Asset Tracking, Dash Cams, and Fleet Management.


  Radius Payment Solutions'' developer surface includes support, pricing, documentation, engineering blog, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radius Payment Solutions Domain Security
  slug: radius-payment-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: radius-payment-solutions
tags:
- Telematics
- Vehicle Tracking
- Asset Tracking
- Dash Cams
- Fleet Management
- Compliance
website: https://radius.com
---
