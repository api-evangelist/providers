---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Jemena Electricity Networks' CSIP-AUS compliant control server — an IEEE 2030.5 (Smart Energy Profile 2.0) implementation of the Common Smart Inverter Profile Australia (SA TS 5573) — used to discover
  name: Jemena CSIP-AUS Utility Server (IEEE 2030.5)
  slug: jemena-csip-aus-utility-server
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jemena/security/jemena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jemena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jemena.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jemena.com.au/electricity/solar-connections/victoria-emergency-backstop-mechanism/emergency-backstop-mechanism-documents/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jemena
- group: start
  title: ''
  type: SignUp
  url: https://myportal.jemena.com.au/
- group: start
  title: My Services — connection applications for customers and trades (NOT a developer portal)
  type: CustomerPortal
  url: https://myservices.jemena.com.au/edp/login/auth
- group: operate
  title: ''
  type: StatusPage
  url: https://poweroutages.jemena.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.jemena.com.au/help-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jemena.com.au/about-us/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jemena.com.au/about-us/terms-of-use/
- group: company
  title: Jemena news and media
  type: Blog
  url: https://www.jemena.com.au/about-us/news-media/
- group: auth
  href: https://artifacts.apis.io/jemena/authentication/jemena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jemena-authentication.yml
- group: design
  href: https://artifacts.apis.io/jemena/conventions/jemena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jemena-conventions.yml
- group: design
  href: https://artifacts.apis.io/jemena/errors/jemena-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jemena-error-codes.yml
- group: start
  href: https://artifacts.apis.io/jemena/sandbox/jemena-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jemena-sandbox.yml
- group: design
  href: https://artifacts.apis.io/jemena/data-model/jemena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jemena-data-model.yml
- group: design
  href: https://artifacts.apis.io/jemena/conformance/jemena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jemena-conformance.yml
- group: design
  href: https://artifacts.apis.io/jemena/lifecycle/jemena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jemena-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/jemena/llms/jemena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jemena-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jemena/terms/jemena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jemena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jemena/privacy/jemena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jemena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jemena/eligibility/jemena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jemena-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jemena/data-license/jemena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jemena-data-license.yml
created: '2026-07-27'
description: 'Jemena is an Australian energy infrastructure owner-operator, headquartered in Melbourne and owned by SGSP (Australia) Assets — 60% State Grid Corporation of China, 40% Singapore Power. It sits on the poles-and-pipes side of the value chain, not the retail side: it runs the Jemena Electricity Network distributing power to north and north-west Melbourne, the Jemena Gas Network distributing gas across New South Wales, the Eastern, Queensland and Northern Gas Pipelines, the Colongra storage facility, and holds 50% of ActewAGL''s ACT distribution networks. Its API posture is the inverse of what the Australian Consumer Data Right story would predict. Jemena is NOT a designated CDR energy data holder — the CDR energy designation covers retailers as primary data holders and AEMO as secondary data holder, and the live CDR Register energy brand list contains 84 brands, all of them retailers and none of them a distribution network. There is consequently no Jemena consumer usage or billing
  API, and the Electricity Outlook customer smart-meter portal no longer resolves in DNS. Jemena also publishes no open market or network data API; its outage map is CloudFront geo-restricted and its Daily Gas Data product is a paid annual email subscription. What Jemena does run is a real, live, standards-conformant machine-to-machine API for grid control: the JEN CSIP-AUS Utility Server, an IEEE 2030.5 / SEP2 implementation of the CSIP-AUS (SA TS 5573) profile, stood up to satisfy the Victorian Government''s emergency backstop mandate for remotely curtailable rooftop solar. It is fully documented in public PDF handbooks, has published staging and production base URIs, and is gated behind Jemena-issued mTLS PKI certificates, IP whitelisting and an OEM conformance-testing programme.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jemena.png
layout: provider
modified: '2026-07-27'
name: Jemena
nav: Providers
network: true
overview: 'Jemena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  Jemena''s developer surface includes documentation, signup flow, support, engineering blog, authentication, sandbox, and 17 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 27.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 28.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jemena/jemena-2026-08-07T170956.png
security:
- kind: authentication
  name: Jemena Authentication
  slug: jemena-authentication
  summary_line: mutualTLS · 2 schemes
- kind: domain-security
  name: Jemena Domain Security
  slug: jemena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jemena
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Grid
- Network Distributor
- DER
- Solar
- Smart Metering
- Demand Response
- IEEE 2030.5
website: https://www.jemena.com.au/
---
