---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Public EV charging site data API, free and keyless.
  name: ChargeAlong API
  slug: chargealong-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/chargealong/conformance/chargealong-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargealong-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chargealong/llms/chargealong-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargealong-llms.txt
- group: other
  href: https://artifacts.apis.io/chargealong/hosts/chargealong-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargealong-hosts.yml
- group: other
  href: https://artifacts.apis.io/chargealong/vendors/chargealong-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chargealong-vendors.yml
- group: build
  href: https://artifacts.apis.io/chargealong/packages/chargealong-packages.yml
  title: ''
  type: SDKs
  url: packages/chargealong-packages.yml
- group: build
  href: https://artifacts.apis.io/chargealong/packages/chargealong-packages.yml
  title: ''
  type: Packages
  url: packages/chargealong-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chargealong.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chargealong.io/en/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.chargealong.io</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chargealong
- group: auth
  href: https://artifacts.apis.io/chargealong/security/chargealong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargealong-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chargealong.io
- group: docs
  title: ''
  type: Documentation
  url: https://chargealong.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.chargealong.io/v1/openapi.json
- group: commercial
  href: https://artifacts.apis.io/chargealong/terms/chargealong-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargealong-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargealong/privacy/chargealong-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargealong-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargealong/eligibility/chargealong-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargealong-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chargealong/data-license/chargealong-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chargealong-data-license.yml
created: '2026-10-02'
description: ChargeAlong provides free, keyless public EV charging site data across Australia and other countries. Users can query chargers by location, plug type, power, price and network without an API key, accessing up‑to‑date open data curated from official sources and driver contributions.
image: https://chargealong.io/og.png
layout: provider
modified: '2026-10-02'
name: Chargealong.io
nav: Providers
network: true
overview: 'Chargealong.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Charging, Data, and Public APIs.


  Chargealong.io''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 80.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 20.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/chargealong/chargealong-2026-10-11T102846.png
security:
- kind: domain-security
  name: Chargealong.io Domain Security
  slug: chargealong-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chargealong
tags:
- Company
- Electric Vehicles
- Charging
- Data
- Public APIs
- Australia
website: https://chargealong.io
---
