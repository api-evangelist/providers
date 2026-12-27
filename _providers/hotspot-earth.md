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
api_count: 1
apis:
- description: API for Hotspot creator platform, enabling map and guide monetization.
  name: Hotspot API
  slug: hotspot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hotspot-earth/plans/hotspot-earth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotspot-earth-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hotspot-earth/hosts/hotspot-earth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotspot-earth-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotspot-earth/vendors/hotspot-earth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotspot-earth-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://hotspot.earth/login
- group: auth
  href: https://artifacts.apis.io/hotspot-earth/security/hotspot-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotspot-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotspot.earth/
- group: commercial
  title: ''
  type: Pricing
  url: https://hotspot.earth/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://hotspot.earth/mcp
- group: other
  title: ''
  type: Manifesto
  url: https://hotspot.earth/manifesto
- group: operate
  title: ''
  type: Contact
  url: https://hotspot.earth/contact
- group: commercial
  title: ''
  type: Legal
  url: https://hotspot.earth/legal
- group: company
  title: ''
  type: Blog
  url: https://hotspot.earth/blog
coverage:
  checked: '2026-11-11'
  detail: MCP endpoint https://hotspot.earth/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://hotspot.earth/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-11'
description: Hotspot is a platform that enables creators to monetize their curated maps, city guides, and hidden‑gem lists. Users can sell their collections behind a paywall, keep 90% of revenue, and receive weekly Stripe payouts. The service offers a creator studio, pricing plans, and tools for publishing maps quickly, targeting creators who want to turn bookmarked content into income.
layout: provider
modified: '2026-11-11'
name: Hotspot
nav: Providers
network: true
overview: 'Hotspot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Creator Platform, Monetization, Maps, Paywall, and Stripe.


  Hotspot''s developer surface includes pricing, documentation, legal docs, engineering blog, and 8 more developer resources.'
plans:
- name: Hotspot Plans Pricing
  plan_count: 1
  slug: hotspot-earth-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotspot-earth/hotspot-earth-2026-12-08T215130.png
security:
- kind: domain-security
  name: Hotspot Domain Security
  slug: hotspot-earth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotspot-earth
tags:
- Creator Platform
- Monetization
- Maps
- Paywall
- Stripe
website: https://hotspot.earth/
---
