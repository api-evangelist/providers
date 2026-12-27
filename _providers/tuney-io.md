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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tuney API provides endpoints for music generation and management.
  name: Tuney API
  slug: tuney-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tuney-io/vendors/tuney-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tuney-io-vendors.yml
- group: design
  href: https://artifacts.apis.io/tuney-io/conformance/tuney-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuney-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/tuney-io/hosts/tuney-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuney-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuney.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuney.io/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tuney.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://tuney.io/articles/getting-started-with-tuney-producer
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tuney.io/
- group: auth
  href: https://artifacts.apis.io/tuney-io/security/tuney-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuney-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuney.io/
coverage:
  checked: '2026-11-27'
  detail: The developer portal at https://tuney.io/developers is a Framer‑generated site with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://tuney.io/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Tuney is an AI‑powered music production platform that helps creators, artists and businesses generate, edit and export music with real creative control. Founded by Grammy‑nominated composer Filip Mitrovic and a team of data scientists, Tuney offers adaptive music, sonic branding and mash‑up tools, headquartered in Los Angeles with offices in Warsaw.
image: https://framerusercontent.com/assets/63tDxyGlM9G9nbDmsp7OAs5VyxM.png
layout: provider
modified: '2026-11-27'
name: Tuney
nav: Providers
network: true
overview: 'Tuney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Production, Creative, and Platform.


  Tuney''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.35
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tuney Domain Security
  slug: tuney-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tuney-io
tags:
- Music
- Artificial Intelligence
- Production
- Creative
- Platform
- Startups
website: https://tuney.io/
---
