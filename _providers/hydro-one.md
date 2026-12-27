---
access_model:
  confidence: high
  label: Free · Application and approval required
  onboarding: unknown
  pricing: free
  public: false
  source:
  - documentation
  - terms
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hydro One's Green Button Connect My Data implementation, mandated by Ontario Regulation 633/21. A registered third-party vendor obtains an OAuth 2.0 authorization code after the customer authenticates
  name: Hydro One Green Button Connect My Data (CMD)
  slug: hydro-one-green-button-connect-my-data
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hydro-one/security/hydro-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydro-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hydro-one/authentication/hydro-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydro-one-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hydro-one/scopes/hydro-one-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hydro-one-scopes.yml
- group: design
  href: https://artifacts.apis.io/hydro-one/conventions/hydro-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydro-one-conventions.yml
- group: design
  href: https://artifacts.apis.io/hydro-one/conformance/hydro-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydro-one-conformance.yml
- group: design
  href: https://artifacts.apis.io/hydro-one/lifecycle/hydro-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydro-one-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/hydro-one/sandbox/hydro-one-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hydro-one-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/hydro-one/llms/hydro-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydro-one-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hydroone.com/
- group: company
  title: ''
  type: About
  url: https://www.hydroone.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://www.hydroone.com/saving-money-and-energy/green-button
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hydroone.com/saving-money-and-energy/green-button/third-party-apps
- group: start
  title: ''
  type: SignUp
  url: https://www.hydroone.com/saving-money-and-energy/green-button/third-party-onboarding-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hydroone.com/saving-money-and-energy/green-button/third-party-terms-and-conditions
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.hydroone.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hydroone.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.hydroone.com/contact
- group: company
  title: ''
  type: News
  url: https://www.hydroone.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hydro-one
- group: other
  title: ''
  type: Regulator
  url: https://www.oeb.ca/consumer-information-and-protection/green-button
- group: commercial
  href: https://artifacts.apis.io/hydro-one/terms/hydro-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydro-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydro-one/privacy/hydro-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydro-one-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hydro-one/eligibility/hydro-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hydro-one-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hydro-one/data-license/hydro-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydro-one-data-license.yml
created: '2026-07-27'
description: 'Hydro One Limited (TSX: H) is Canada''s largest electricity transmission and distribution service provider, transmitting and distributing electricity across Ontario — the province the company describes as "home to 38 per cent of Canada''s population." It sits in the regulated wires tier of the value chain: it owns and operates the provincial transmission grid and a rural/regional distribution network serving roughly 1.5 million customers, while the Ontario market itself is operated by the IESO and rates are set by the Ontario Energy Board. Its API posture is defined entirely by regulation, not by product. Ontario Regulation 633/21 (Energy Data, under the Electricity Act, 1998) compels Ontario electricity and natural gas distributors to implement Green Button Download My Data (DMD) and Connect My Data (CMD) and to have those implementations certified by the Green Button Alliance. Hydro One publishes DMD as an authenticated XML export inside My Account, runs a live Green Button
  CMD OAuth 2.0 authorization surface at www.hydroone.com/green-button-cmd-home, and operates a published third-party vendor onboarding form and terms and conditions — but the CMD resource base URI, client credentials, and test accounts are issued privately during onboarding and are not published anywhere. There is no developer subdomain, no OpenAPI or Swagger definition, and no self-serve signup. The split is the finding: consumer energy data is available through a real, standards-based, mandated API that a developer can only reach by application and 90-day connectivity testing, while open grid and market data is entirely absent — Hydro One publishes no open data portal and no documented public system or outage API, leaving Ontario market data to the IESO.'
image: https://www.hydroone.com/Style%20Library/H1/images/logo.svg
layout: provider
modified: '2026-07-27'
name: Hydro One
nav: Providers
network: true
overview: 'Hydro One is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Utilities, Electricity, and Grid.


  Hydro One''s developer surface includes authentication, sandbox, documentation, getting-started guide, signup flow, support, product news, and 17 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 13.2
      score: 31.7
      weight: 0.15
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: espi
    - jurisdiction: US
      standard: green-button
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydro-one/hydro-one-2026-08-07T170505.png
security:
- kind: authentication
  name: Hydro One Authentication
  slug: hydro-one-authentication
  summary_line: oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: Hydro One Domain Security
  slug: hydro-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hydro-one
tags:
- Energy
- Canada
- Utilities
- Electricity
- Grid
- Smart Metering
- Green Button
- Energy Data
- Transmission
- Distribution
website: https://www.hydroone.com/
---
