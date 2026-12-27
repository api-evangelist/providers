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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Indian Vedic calendar data such as Panchang, Tithi, Nakshatra, Rahu Kalam, festivals and timing information.
  name: Daily Calendar API
  slug: daily-calendar-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dailycalendar-in/hosts/dailycalendar-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dailycalendar-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/dailycalendar-in/vendors/dailycalendar-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dailycalendar-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dailycalendar.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dailycalendar.in/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dailycalendar.in/guides
- group: auth
  href: https://artifacts.apis.io/dailycalendar-in/security/dailycalendar-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailycalendar-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dailycalendar.in/
coverage:
  checked: '2026-11-05'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dailycalendar.in/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Daily Calendar (dailycalendar.in) is an Indian platform providing daily Panchang, Tithi, Nakshatra, Rahu Kalam, festivals and timing information. It offers accurate Vedic calendar utilities, including today’s Panchang, city‑specific calendars, Muhurat calculators, and festival listings, serving users seeking traditional astrological timing for events and daily planning.
image: https://dailycalendar.in/og/today.png
layout: provider
modified: '2026-11-04'
name: Daily Calendar
nav: Providers
network: true
overview: 'Daily Calendar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, Panchang, Indian, and Vedic.


  Daily Calendar''s developer surface includes documentation and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 8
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Daily Calendar Domain Security
  slug: dailycalendar-in-domain-security
  summary_line: TLSv1.3
slug: dailycalendar-in
tags:
- Company
- Calendar
- Panchang
- Indian
- Vedic
website: https://dailycalendar.in/
---
