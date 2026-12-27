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
api_count: 1
apis:
- description: Latido provides a wedding planning platform with interactive venue maps and tools for couples and vendors.
  name: Latido API
  slug: latido-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/latido-wedding/hosts/latido-wedding-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latido-wedding-hosts.yml
- group: other
  href: https://artifacts.apis.io/latido-wedding/vendors/latido-wedding-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latido-wedding-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://latido.wedding/login
- group: auth
  href: https://artifacts.apis.io/latido-wedding/security/latido-wedding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latido-wedding-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latido.wedding/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latido.wedding/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latido.wedding/en/terms
- group: company
  title: ''
  type: Blog
  url: https://latido.wedding/en/blog
coverage:
  checked: '2026-11-15'
  detail: The website is a JavaScript‑rendered single‑page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://latido.wedding/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Latido is a Hungarian wedding planning platform that provides an interactive map of wedding venues across Hungary. Couples can browse venues such as castles, barns, wineries, and lakeside terraces, filter by guest count and preferences, and save favorites to a free wedding plan. Vendors can also log in to manage their listings. The service offers tools like budgeting, seating charts, checklists, and a wedding website, aiming to simplify the planning process from the first idea to the big day.
image: https://latido.wedding/og-default.jpg
layout: provider
modified: '2026-11-14'
name: Latido
nav: Providers
network: true
overview: 'Latido is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wedding, Planning, Hungary, and Venue.


  Latido''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/latido-wedding/latido-wedding-2026-12-08T224006.png
security:
- kind: domain-security
  name: Latido Domain Security
  slug: latido-wedding-domain-security
  summary_line: TLSv1.3 · DMARC
slug: latido-wedding
tags:
- Company
- Wedding
- Planning
- Hungary
- Venue
website: https://latido.wedding/
---
