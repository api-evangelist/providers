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
  href: https://artifacts.apis.io/brightspeed/hosts/brightspeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightspeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightspeed/vendors/brightspeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightspeed-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.brightspeed.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.brightspeed.com/business-solutions/business-hub-support/my-billing/sign-up-for-paperless-billing/
- group: auth
  href: https://artifacts.apis.io/brightspeed/security/brightspeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightspeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightspeed.com
- group: company
  title: ''
  type: Blog
  url: https://www.brightspeed.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightspeed.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightspeed.com/privacy-notice
coverage:
  checked: '2026-12-13'
  detail: Brightspeed's website provides no public API documentation or developer portal.
  evidence:
  - status: 404
    url: https://api.brightspeed.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-12'
description: Brightspeed provides high-speed fiber internet services across the United States, offering residential and business plans with advanced Wi‑Fi 7 routers, digital voice, and home tech support. The company focuses on reliable connectivity, transparent pricing, and customer support, aiming to enable modern digital lifestyles and remote work.
image: https://www.brightspeed.com/content/dam/brightspeed/images/icons/cropped-Asset-1-192x192.png
layout: provider
modified: '2026-12-12'
name: Brightspeed
nav: Providers
network: true
overview: 'Brightspeed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet, Fiber, Residential, and Business.


  Brightspeed''s developer surface includes support, signup flow, engineering blog, and 6 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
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
  name: Brightspeed Domain Security
  slug: brightspeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightspeed
tags:
- Company
- Internet
- Fiber
- Residential
- Business
website: https://www.brightspeed.com
---
