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
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (registry name it.cup24/availability, streamable-http) published by Cup24.it to search private healthcare appointment availability across Cup24.it services, doctors and clinics. Adve
  name: Cup24.it Availability MCP Server
  slug: cup24-it-availability-mcp
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/cup24-it/hosts/cup24-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cup24-it-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://cup24.it/
- group: auth
  href: https://artifacts.apis.io/cup24-it/security/cup24-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cup24-it-domain-security.yml
- group: company
  title: ''
  type: AboutUs
  url: https://cup24.it/chi-siamo.html
- group: company
  title: ''
  type: Blog
  url: https://cup24.it/salute-benessere-news.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cup24.it/termini-e-condizioni
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cup24.it/informativa-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cup24it/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cup24
- group: company
  title: ''
  type: About
  url: https://cup24.it/chi-siamo.html
- group: start
  title: ''
  type: GettingStarted
  url: https://cup24.it/chisiamo-come-funziona.html
- group: company
  title: ''
  type: Blog
  url: https://cup24.it/salute-benessere-news.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cup24.it/termini-e-condizioni
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cup24.it/informativa-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cup24it/
- group: commercial
  href: https://artifacts.apis.io/cup24-it/terms/cup24-it-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cup24-it-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cup24-it/privacy/cup24-it-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cup24-it-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cup24-it/eligibility/cup24-it-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cup24-it-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cup24-it/data-license/cup24-it-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cup24-it-data-license.yml
created: '2026-11-04'
description: Cup24.it (formerly Cup Solidale, operated by CupSolidale srl, Florence, Italy) is an Italian online healthcare booking marketplace that lets patients search, compare and book private medical exams, diagnostic tests and specialist visits across roughly 6,600 private clinics and 114,000 doctors in Italy, comparing availability, prices and distance in real time with immediate confirmation. It also offers a network for clinics, health professionals and pharmacies, and publishes a remote MCP server (it.cup24/availability) for searching appointment availability.
image: https://cdn01.cup24.it/cupsolidale/assets/images/logo_cup24_color.svg
layout: provider
modified: '2026-11-04'
name: Cup24.it
nav: Providers
network: true
overview: 'Cup24.it is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Appointments, Booking, Marketplace, and Clinics.


  Cup24.it''s developer surface includes engineering blog, YouTube channel, getting-started guide, and 16 more developer resources.'
plans:
- name: Cup24.it Plans Pricing
  plan_count: 0
  slug: cup24-it-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Cup24.it Rate Limits
  slug: cup24-it-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cup24.it Domain Security
  slug: cup24-it-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: cup24-it
tags:
- Healthcare
- Medical Appointments
- Booking
- Marketplace
- Clinics
- Italy
- MCP
website: https://cup24.it/
---
