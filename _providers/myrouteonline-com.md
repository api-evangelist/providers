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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/myrouteonline-com/plans/myrouteonline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myrouteonline-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/myrouteonline-com/hosts/myrouteonline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myrouteonline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myrouteonline-com/vendors/myrouteonline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myrouteonline-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myrouteonline
- group: auth
  href: https://artifacts.apis.io/myrouteonline-com/security/myrouteonline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myrouteonline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myrouteonline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.myrouteonline.com/user-guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.myrouteonline.com/api
- group: company
  title: ''
  type: AboutUs
  url: https://www.myrouteonline.com/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myrouteonline.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myrouteonline.com/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.myrouteonline.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myrouteonline.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://www.myrouteonline.com/contact
coverage:
  checked: '2026-11-18'
  detail: No public API documentation or developer program was found on the provider's website.
  evidence:
  - status: 200
    url: https://myrouteonline.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MyRouteOnline provides multi‑stop route planning software for delivery, fleet, field teams and travelers. Founded by Baruch Axelrod, the company offers an online route optimizer, API for developers, and mobile apps for iOS and Android. It serves over 500,000 users in 127 countries, offering flexible credit‑based pricing, no‑contract plans, and features such as address import, optimization options, delivery tracking, and route export. The platform emphasizes ease of use, affordability, and scalability for small businesses to large enterprises.
layout: provider
modified: '2026-11-18'
name: MyRouteOnline
nav: Providers
network: true
overview: 'MyRouteOnline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Route Planning, Logistics, Fleet Management, Delivery Software, and Multi‑Stop Routing.


  MyRouteOnline''s developer surface includes documentation, API reference, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: MyRouteOnline Plans Pricing
  plan_count: 5
  slug: myrouteonline-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyRouteOnline Domain Security
  slug: myrouteonline-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myrouteonline-com
tags:
- Route Planning
- Logistics
- Fleet Management
- Delivery Software
- Multi‑Stop Routing
- GPS Navigation
website: https://www.myrouteonline.com/
---
