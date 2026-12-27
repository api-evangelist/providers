---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/thevenuereport/plans/thevenuereport-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thevenuereport-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/thevenuereport/hosts/thevenuereport-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thevenuereport-hosts.yml
- group: other
  href: https://artifacts.apis.io/thevenuereport/vendors/thevenuereport-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thevenuereport-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thevenuereport/security/thevenuereport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thevenuereport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venuereport.com/
- group: company
  title: ''
  type: AboutUs
  url: https://venuereport.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://venuereport.com/magazine
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venuereport.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venuereport.com/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/thevenuereport
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/thevenuereport
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TheVenueReport
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@thevenuereport5140
coverage:
  checked: '2026-12-24'
  detail: venuereport.com links no developer portal, API docs or spec, docs./developers. subdomains do not resolve, and the only API-shaped host, api.venuereport.com (inferred, not advertised), is the site's private Express backend answering 401 Unauthorized JSON at its root, with no published contract.
  evidence:
  - status: 200
    url: https://venuereport.com/
  - status: 200
    url: https://venuereport.com/about-us
  - status: 401
    url: https://api.venuereport.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Venue Report (formerly styled The Venue Report) is a curated online marketplace and magazine for event venues and group travel. It connects celebrators, event planners and travelers with an invite-only collection of hotels, villas, restaurants, farms, estates and other spaces in over 100 countries, letting them search venues by occasion, type, setting and capacity, message multiple venues at once, book hotel rooms and arrange room blocks. Venues join through a membership program, and The Magazine publishes editorial roundups on weddings, gatherings and group trips. Surfaced via the API Evangelist harvest backlog (source: secondary-market); no public developer API or documentation is published.'
layout: provider
modified: '2026-12-24'
name: Venue Report
nav: Providers
network: true
overview: 'Venue Report is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Venues, Venue Booking, Group Travel, and Weddings.


  Venue Report''s developer surface includes engineering blog, YouTube channel, and 11 more developer resources.'
plans:
- name: Venue Report Plans Pricing
  plan_count: 3
  slug: thevenuereport-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Venue Report Rate Limits
  slug: thevenuereport-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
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
  name: Venue Report Domain Security
  slug: thevenuereport-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thevenuereport
tags:
- Company
- Event Venues
- Venue Booking
- Group Travel
- Weddings
- Event
- Hospitality
- Marketplace
website: https://venuereport.com/
---
