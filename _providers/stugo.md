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
- group: build
  href: https://artifacts.apis.io/stugo/integrations/stugo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stugo-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/stugo/plans/stugo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stugo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stugo/hosts/stugo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stugo-hosts.yml
- group: other
  href: https://artifacts.apis.io/stugo/vendors/stugo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stugo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stugo/security/stugo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stugo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stugo.com
- group: start
  title: ''
  type: Login
  url: https://owner.stugo.com
- group: operate
  title: ''
  type: Support
  url: https://owner.stugo.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stugo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stugo.com/privacy
created: '2026-12-22'
description: Stugo (Stugo, LLC) runs a marketplace for booking creative studios. Its web and iOS apps let musicians, photographers, videographers and podcasters find music, photo, video and podcast studios nearby, then pick a room, a time slot and an engineer and pay securely. Session files are delivered in the app under SessionSafe, which keeps an access log and proof of delivery for each file. Studio owners list and manage their spaces, bookings, messages, earnings and promo codes through the Stugo for Studios host dashboard.
image: https://stugo.com/img/app-icon.png
layout: provider
modified: '2026-12-24'
name: Stugo
nav: Providers
network: true
overview: 'Stugo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Studio Booking, Marketplace, Music, and Recording Studios.


  Stugo''s developer surface includes support and 9 more developer resources.'
plans:
- name: Stugo Plans Pricing
  plan_count: 2
  slug: stugo-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stugo Domain Security
  slug: stugo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stugo
tags:
- Company
- Studio Booking
- Marketplace
- Music
- Recording Studios
- Photography
- Video Production
- Creative Spaces
website: https://stugo.com
---
