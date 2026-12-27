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
- group: company
  title: ''
  type: Website
  url: https://upciti.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upciti.com/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upciti
- group: start
  title: ''
  type: Login
  url: https://app.upciti.com/login/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upciti.com/
- group: design
  href: https://artifacts.apis.io/upciti/lifecycle/upciti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upciti-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/upciti/packages/upciti-packages.yml
  title: ''
  type: Packages
  url: packages/upciti-packages.yml
- group: agent
  href: https://artifacts.apis.io/upciti/well-known/upciti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upciti-well-known.yml
- group: agent
  href: https://artifacts.apis.io/upciti/llms/upciti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upciti-llms.txt
- group: design
  href: https://artifacts.apis.io/upciti/conformance/upciti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upciti-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://upciti.com/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/upciti/security/upciti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upciti-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upciti/
- group: other
  href: https://artifacts.apis.io/upciti/privacy/upciti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upciti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upciti/compliance/upciti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upciti-compliance.yml
created: '2026-07-17'
description: Upciti is a French smart-city company that equips cities with intelligent computer-vision sensors and the Upciti OS platform, turning streets into clear, anonymous data for informed municipal decisions across parking, mobility, energy, water, gas, lighting, temperature, weather, air quality, pollen, illegal dumping, and noise. Sensors process video 100% locally with no image storage (GDPR-native, DTPR-supporting), and the platform advertises an open API for connecting GIS, BI, and business tools with no proprietary lock-in. Product documentation is customer-gated.
image: https://upciti.com/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Upciti
nav: Providers
network: true
overview: Upciti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Cities, IoT, Sensors, and Urban Data.
random_paper: 14
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upciti/upciti-2026-09-02T165011.png
security:
- kind: domain-security
  name: Upciti Domain Security
  slug: upciti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upciti
tags:
- Company
- Smart Cities
- IoT
- Sensors
- Urban Data
- Computer Vision
- Environmental Monitoring
- Parking
- Mobility
- Air Quality
website: https://upciti.com/en
---
