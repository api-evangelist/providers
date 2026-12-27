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
- group: auth
  href: https://artifacts.apis.io/getgoing/security/getgoing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getgoing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getgoing.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getgoing.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.getgoing.com/schedule-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.getgoing.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getgoing.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.getgoing.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bcdtravel.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bcdtravel.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getgoing
created: '2026-07-17'
description: GetGoing is a cloud-based corporate travel and expense (T&E) management platform for small and midsize businesses, built and operated by BCD Travel. It combines self-service booking of flights, hotels, rental cars and rail with automated travel and expense policy enforcement, pre-trip approval flows, streamlined payments and invoicing, traveler safety and duty-of-care, and analytics dashboards in a single product that can be implemented in under two hours. GetGoing pairs the digital self-service experience with BCD Travel's global travel-management expertise and support, and is offered across the United States, United Kingdom, France, Germany, the Netherlands and Belgium. GetGoing does not publish a first-party public developer API; programmatic travel integration is provided by the separate, authorization-gated BCD Travel Developer Hub.
image: https://www.getgoing.com/wp-content/uploads/2024/06/cropped-GetGoing-Favicon-2024.png
layout: provider
modified: '2026-07-20'
name: GetGoing
nav: Providers
network: true
overview: 'GetGoing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Corporate Travel, Travel Management, and Expense Management.


  GetGoing''s developer surface includes pricing, signup flow, support, engineering blog, and 6 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.32
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getgoing/getgoing-2026-07-25T215732.png
security:
- kind: domain-security
  name: GetGoing Domain Security
  slug: getgoing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getgoing
tags:
- Company
- Travel
- Corporate Travel
- Travel Management
- Expense Management
- Booking
- Software-as-a-Service
- Fintech
- Small Business
website: https://www.getgoing.com/
---
