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
  url: https://ubitricity.com/en
- group: company
  title: ''
  type: Blog
  url: https://ubitricity.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://ubitricity.com/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ubitricity.com/en/gtc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ubitricity.com/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubitricity
- group: start
  title: ''
  type: Login
  url: https://account.ubitricity.com/
- group: auth
  title: ''
  type: Compliance
  url: https://ubitricity.com/en/conformity/
- group: design
  href: https://artifacts.apis.io/ubitricity/conformance/ubitricity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubitricity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ubitricity/well-known/ubitricity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubitricity-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ubitricity/llms/ubitricity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubitricity-llms.txt
- group: auth
  href: https://artifacts.apis.io/ubitricity/security/ubitricity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubitricity-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ubitricity/privacy/ubitricity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubitricity-privacy-policy.yml
created: '2026-07-17'
description: Ubitricity is a Berlin-based electric vehicle charging company and wholly-owned subsidiary of Shell, best known for integrating EV charge points into existing street infrastructure such as lampposts and bollards. It operates the UK's largest public on-street charging network, with further networks in Germany and France, providing charge point hardware (Simple Socket lamppost units, AC and DC chargers), a managed charging platform built on the Open Charge Point Protocol (OCPP), and Pay-As-You-Go driver charging. The company does not currently publish a public developer API or developer portal.
image: https://ubitricity.com/wp-content/uploads/cropped-ubitricity-favicon-720-192x192.png
layout: provider
modified: '2026-07-21'
name: Ubitricity
nav: Providers
network: true
overview: 'Ubitricity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, EV Charging, Electric Vehicles, and Charging Infrastructure.


  Ubitricity''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubitricity/ubitricity-2026-09-02T164723.png
security:
- kind: domain-security
  name: Ubitricity Domain Security
  slug: ubitricity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ubitricity
tags:
- Company
- Energy
- EV Charging
- Electric Vehicles
- Charging Infrastructure
- Lamppost Charging
- Smart Charging
- Mobility
- OCPP
website: https://ubitricity.com/en
---
