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
api_count: 1
apis:
- description: Booking API for The Inn Collection Group properties, as documented in the public guides.
  name: Inn Collection Booking API
  slug: inn-collection-booking-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/inncollectiongroup/well-known/inncollectiongroup-vouchers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inncollectiongroup-vouchers-security.txt
- group: agent
  href: https://artifacts.apis.io/inncollectiongroup/well-known/inncollectiongroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inncollectiongroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/inncollectiongroup/hosts/inncollectiongroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inncollectiongroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/inncollectiongroup/vendors/inncollectiongroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inncollectiongroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inncollectiongroup.com/legals/terms-conditions/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inncollectiongroup.com/news/plans-approved-for-the-park/
- group: company
  title: ''
  type: Newsroom
  url: https://www.inncollectiongroup.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.inncollectiongroup.com/guides/
- group: auth
  href: https://artifacts.apis.io/inncollectiongroup/security/inncollectiongroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inncollectiongroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inncollectiongroup.com
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.inncollectiongroup.com/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: The Inn Collection Group is a leading pub and rooms company operating in the Lake District, the North East, North Yorkshire, Lancashire and North Wales, offering a portfolio of historic inns and boutique hotels. It provides direct booking services, showcasing each property’s unique heritage and amenities, and aims to deliver the best price through its own booking platform.
image: https://www.inncollectiongroup.com/wp-content/uploads/2024/10/Kings-720x720.jpg
layout: provider
modified: '2026-12-13'
name: The Inn Collection Group
nav: Providers
network: true
overview: 'The Inn Collection Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Inns, United Kingdom, and Booking.


  The Inn Collection Group''s developer surface includes pricing, documentation, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Inn Collection Group Domain Security
  slug: inncollectiongroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inncollectiongroup
tags:
- Hospitality
- Hotels
- Inns
- United Kingdom
- Booking
website: https://inncollectiongroup.com
---
