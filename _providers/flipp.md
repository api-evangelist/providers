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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/flipp/vendors/flipp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flipp-vendors.yml
- group: agent
  href: https://artifacts.apis.io/flipp/well-known/flipp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flipp-well-known.yml
- group: other
  href: https://artifacts.apis.io/flipp/hosts/flipp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flipp-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corp.flipp.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.flipp.com/hc/en-ca
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.flipp.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.flipp.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.flipp.com/
- group: auth
  href: https://artifacts.apis.io/flipp/security/flipp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flipp.com
coverage:
  checked: '2026-12-01'
  detail: Developer documentation requires login via ReadMe, preventing public access to API specifications.
  evidence:
  - status: 200
    url: https://developers.flipp.com
  reason: auth-required
  state: gated
created: '2026-12-01'
description: Flipp provides a digital platform that aggregates weekly flyers, coupons, and deals from thousands of retailers, allowing users to create shopping lists, compare prices, and save money on groceries and other products. The service offers a mobile app for iOS and Android, integrates loyalty cards, and delivers personalized recommendations based on user preferences and location. Flipp’s mission is to simplify the shopping experience by centralizing promotions and enabling consumers to discover the best offers in their area.
image: https://flipp.com/assets/app-logo.png
layout: provider
modified: '2026-12-01'
name: Flipp
nav: Providers
network: true
overview: 'Flipp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopping, Coupons, Retail, and Mobile.


  Flipp''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flipp/flipp-2026-12-08T205932.png
security:
- kind: domain-security
  name: Flipp Domain Security
  slug: flipp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flipp
tags:
- Company
- Shopping
- Coupons
- Retail
- Mobile
website: https://flipp.com
---
