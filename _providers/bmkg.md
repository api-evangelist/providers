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
  href: https://artifacts.apis.io/bmkg/hosts/bmkg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bmkg-hosts.yml
- group: other
  href: https://artifacts.apis.io/bmkg/vendors/bmkg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bmkg-vendors.yml
- group: build
  href: https://artifacts.apis.io/bmkg/packages/bmkg-packages.yml
  title: ''
  type: SDKs
  url: packages/bmkg-packages.yml
- group: build
  href: https://artifacts.apis.io/bmkg/packages/bmkg-packages.yml
  title: ''
  type: Packages
  url: packages/bmkg-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.bmkg.go.id
- group: auth
  href: https://artifacts.apis.io/bmkg/security/bmkg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmkg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bmkg.go.id/
coverage:
  checked: '2026-10-28'
  detail: The BMKG website is a JavaScript‑rendered single‑page app with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.bmkg.go.id/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: The Meteorology, Climatology, and Geophysical Agency (BMKG) is the Indonesian government agency responsible for weather forecasting, climate monitoring, and geophysical observations. It provides public information on meteorological conditions, climate data, earthquake and tsunami alerts, and other geoscience services across Indonesia.
image: https://www.bmkg.go.id/images/og/default.png
layout: provider
modified: '2026-10-28'
name: BMKG
nav: Providers
network: true
overview: BMKG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Climate, Geophysics, and Indonesia.
random_paper: 17
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bmkg/bmkg-2026-11-03T122100.png
security:
- kind: domain-security
  name: BMKG Domain Security
  slug: bmkg-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: bmkg
tags:
- Company
- Weather
- Climate
- Geophysics
- Indonesia
website: https://bmkg.go.id/
---
