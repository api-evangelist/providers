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
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/flyscout-lu/changelog/flyscout-lu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flyscout-lu-changelog.yml
- group: design
  href: https://artifacts.apis.io/flyscout-lu/conformance/flyscout-lu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyscout-lu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyscout-lu/llms/flyscout-lu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyscout-lu-llms.txt
- group: other
  href: https://artifacts.apis.io/flyscout-lu/hosts/flyscout-lu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyscout-lu-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyscout-lu/vendors/flyscout-lu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyscout-lu-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyscout.lu/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flyscout.lu/changelog/
- group: auth
  href: https://artifacts.apis.io/flyscout-lu/security/flyscout-lu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyscout-lu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyscout.lu/
coverage:
  checked: '2026-11-08'
  detail: FlyScout provides a travel deals website but no public developer API or documentation.
  evidence:
  - status: 200
    url: https://flyscout.lu/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: FlyScout is a Luxembourg‑based travel service that aggregates cheap flight deals from multiple airports in and around Luxembourg, including LUX, Hahn, Charleroi, Brussels, Saarbrücken, Frankfurt and Cologne. It provides daily updated listings of low‑cost flights, a newsletter subscription for price alerts, and a simple booking interface for travelers seeking affordable options across Europe. The platform focuses on transparent pricing, user‑friendly search, and curated deals to help customers find the best fares without hidden fees.
image: https://flyscout.lu/content/images/2026/05/Social_featured_image.png
layout: provider
modified: '2026-11-08'
name: FlyScout
nav: Providers
network: true
overview: 'FlyScout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Flights, Booking, Europe, and Luxembourg.


  FlyScout''s developer surface includes changelog and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 10.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyscout-lu/flyscout-lu-2026-12-08T210238.png
security:
- kind: domain-security
  name: FlyScout Domain Security
  slug: flyscout-lu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flyscout-lu
tags:
- Travel
- Flights
- Booking
- Europe
- Luxembourg
- Company
website: https://flyscout.lu/
---
