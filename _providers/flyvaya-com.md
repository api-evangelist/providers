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
  href: https://artifacts.apis.io/flyvaya-com/hosts/flyvaya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyvaya-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyvaya-com/vendors/flyvaya-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyvaya-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flyvaya
- group: auth
  href: https://artifacts.apis.io/flyvaya-com/security/flyvaya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyvaya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyvaya.com
- group: operate
  title: ''
  type: Support
  url: https://flyvaya.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyvaya.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyvaya.com/privacy
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/app/id6758175498
created: '2026-12-16'
description: 'Vaya is a consumer iOS app for logging the places you visit, ranking your favorites (with an emphasis on restaurants) and discovering recommendations from friends. Its site, flyvaya.com, describes it as "Rank, log, and share places" and states that Vaya is operated by Fix AI, Inc.; the App Store lists the app as "Vaya: Rank & Share Restaurants" by Vaya, Inc. The company is backed by Y Combinator. Its public site publishes terms of service, a privacy policy and a support page (email and Instagram contact); it does not advertise a public developer API or developer documentation.'
image: https://flyvaya.com/apple-touch-icon.png
layout: provider
modified: '2026-12-16'
name: Vaya
nav: Providers
network: true
overview: 'Vaya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer App, Mobile App, Restaurant, and Recommendations.


  Vaya''s developer surface includes support and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaya Domain Security
  slug: flyvaya-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flyvaya-com
tags:
- Company
- Consumer App
- Mobile App
- Restaurant
- Recommendations
- Social
- Travel
- Y Combinator
website: https://flyvaya.com
---
