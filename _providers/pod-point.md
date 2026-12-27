---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Pod''s Open Charge Point Interface (OCPI) 2.2.1 service in the Charge Point Operator role, used for e-mobility roaming and as the technical vehicle named by the UK Public Charge Point Regulations 2023 '
  name: Pod OCPI 2.2.1 CPO API
  slug: pod-point-ocpi-cpo-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/pod-point/security/pod-point-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pod-point-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pod-point/security/pod-point-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pod-point-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://podenergy.com/news
- group: operate
  title: ''
  type: Support
  url: https://help.pod-point.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pod-Point
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podpoint
- group: company
  title: ''
  type: Careers
  url: https://careers.pod-point.com/
- group: auth
  title: ''
  type: Security
  url: https://podenergy.com/security
- group: auth
  href: https://artifacts.apis.io/pod-point/well-known/pod-point-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pod-point-security.txt
- group: agent
  href: https://artifacts.apis.io/pod-point/well-known/pod-point-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pod-point-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pod-point/authentication/pod-point-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pod-point-authentication.yml
- group: design
  href: https://artifacts.apis.io/pod-point/conformance/pod-point-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pod-point-conformance.yml
- group: design
  href: https://artifacts.apis.io/pod-point/conventions/pod-point-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pod-point-conventions.yml
- group: design
  href: https://artifacts.apis.io/pod-point/errors/pod-point-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pod-point-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pod-point/lifecycle/pod-point-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pod-point-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pod-point/data-model/pod-point-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pod-point-data-model.yml
- group: build
  href: https://artifacts.apis.io/pod-point/examples/pod-point-examples.yml
  title: ''
  type: Examples
  url: examples/pod-point-examples.yml
- group: build
  href: https://artifacts.apis.io/pod-point/packages/pod-point-packages.yml
  title: ''
  type: Packages
  url: packages/pod-point-packages.yml
- group: build
  href: https://artifacts.apis.io/pod-point/packages/pod-point-packages.yml
  title: ''
  type: SDKs
  url: packages/pod-point-packages.yml
- group: design
  href: https://artifacts.apis.io/pod-point/components/pod-point-components.yml
  title: ''
  type: Components
  url: components/pod-point-components.yml
- group: agent
  href: https://artifacts.apis.io/pod-point/llms/pod-point-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pod-point-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podenergy.com/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podenergy.com/legal/privacy-notice
- group: other
  href: https://artifacts.apis.io/pod-point/privacy/pod-point-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pod-point-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pod-point/eligibility/pod-point-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pod-point-eligibility.yml
created: '2026-07-27'
description: 'Pod Point — trading as Pod since its February 2026 rebrand, with pod-point.com now 301-redirecting to podenergy.com — is a British electric vehicle charging company founded in London in 2009 and wholly owned by EDF since its delisting from the London Stock Exchange in August 2025. It sells and installs home, workplace and fleet chargers, operates the third-largest public charging network in the United Kingdom across Tesco and Lidl car parks, and acquired depot-charging specialist EO Charging in May 2026. It sits on the demand side of the UK electricity value chain, between the driver and the electricity supplier, as a Charge Point Operator rather than a metering, network or settlement body. Its API posture is narrow but real and honestly split: there is no developer portal, no OpenAPI, no Swagger and no consumer data API, yet a live OCPI 2.2.1 Charge Point Operator service runs at ocpi.podenergy.com whose version negotiation answers anonymously and enumerates a full module
  set, while every data module — locations, tariffs, sessions, CDRs — returns 401 Unauthorized without a bilaterally exchanged OCPI credentials token. Britain''s Public Charge Point Regulations 2023 name OCPI 2.2.1 as the vehicle for open charge point data; the plumbing that regulation names is verifiably in place at Pod, but the open part of it is not obtainable anonymously from outside, and the company publishes no open data page, no OCPI token policy and no developer onboarding of any kind.'
examples:
- key_count: 4
  name: Pod Point Ocpi Health
  slug: pod-point-ocpi-health
- key_count: 3
  name: Pod Point Ocpi Unauthorized
  slug: pod-point-ocpi-unauthorized
- key_count: 4
  name: Pod Point Ocpi Version Detail
  slug: pod-point-ocpi-version-detail
- key_count: 4
  name: Pod Point Ocpi Versions
  slug: pod-point-ocpi-versions
image: https://podenergy.com/themes/custom/podpoint/images/favicon-96x96.png
layout: provider
modified: '2026-07-27'
name: Pod Point
nav: Providers
network: true
overview: 'Pod Point is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United Kingdom, EV Charging, Electric Vehicles, and Utilities.


  Pod Point''s developer surface includes engineering blog, support, authentication, code examples, and 22 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 38.4
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pod-point/pod-point-2026-09-02T151606.png
security:
- kind: authentication
  name: Pod Point Authentication
  slug: pod-point-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Pod Point Domain Security
  slug: pod-point-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pod Point Vulnerability Disclosure
  slug: pod-point-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: pod-point
tags:
- Energy
- United Kingdom
- EV Charging
- Electric Vehicles
- Utilities
- Electricity
- OCPI
- Charge Point Operator
- Smart Charging
- Grid
website: https://podenergy.com/
---
