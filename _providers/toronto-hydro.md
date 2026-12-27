---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Toronto Hydro's Green Button Download My Data (DMD) implementation, also required by O. Reg. 633/21 and built to NAESB REQ.21 ESPI v3.3. A Toronto Hydro customer signs in to their own account and down
  name: Toronto Hydro Green Button Download My Data
  slug: toronto-hydro-green-button-download-my-data
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Application Information endpoints
  name: Toronto Hydro Application Information API
  slug: toronto-hydro-applicationinformation-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Authorization endpoints
  name: Toronto Hydro Authorization API
  slug: toronto-hydro-authorization-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Batch data transfer endpoints
  name: Toronto Hydro Batch API
  slug: toronto-hydro-batch-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Usage Point endpoints
  name: Toronto Hydro Usage Point API
  slug: toronto-hydro-usagepoint-api
artifact_total: 12
collections:
- collection_type: open
  name: Green Button API Documentation
  slug: open-toronto-hydro-green-button-espi
common:
- group: other
  href: https://artifacts.apis.io/toronto-hydro/overlays/toronto-hydro-green-button-espi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/toronto-hydro-green-button-espi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/toronto-hydro/security/toronto-hydro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toronto-hydro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toronto-hydro/authentication/toronto-hydro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toronto-hydro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toronto-hydro/scopes/toronto-hydro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toronto-hydro-scopes.yml
- group: design
  href: https://artifacts.apis.io/toronto-hydro/conventions/toronto-hydro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toronto-hydro-conventions.yml
- group: design
  href: https://artifacts.apis.io/toronto-hydro/conformance/toronto-hydro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toronto-hydro-conformance.yml
- group: design
  href: https://artifacts.apis.io/toronto-hydro/errors/toronto-hydro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toronto-hydro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toronto-hydro/lifecycle/toronto-hydro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toronto-hydro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toronto-hydro/data-model/toronto-hydro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toronto-hydro-data-model.yml
- group: build
  href: https://artifacts.apis.io/toronto-hydro/packages/toronto-hydro-packages.yml
  title: ''
  type: Packages
  url: packages/toronto-hydro-packages.yml
- group: agent
  href: https://artifacts.apis.io/toronto-hydro/well-known/toronto-hydro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toronto-hydro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/toronto-hydro/llms/toronto-hydro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toronto-hydro-llms.txt
- group: agent
  href: https://artifacts.apis.io/toronto-hydro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.torontohydro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.torontohydro.com/for-home/green-button
- group: start
  title: ''
  type: DeveloperPortal
  url: https://torontoonboarding.savagedata.com/
- group: other
  title: ''
  type: Registration
  url: https://torontoonboarding.savagedata.com/
- group: start
  title: ''
  type: SignUp
  url: https://torontoonboarding.savagedata.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.torontohydro.com/documents/d/guest/green-button-connect-my-data-customer-guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.torontohydro.com/green-button/third-party-terms
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.torontohydro.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.torontohydro.com/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.torontohydro.com/conditions-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://outagemap.torontohydro.com/
- group: operate
  title: ''
  type: Support
  url: https://www.torontohydro.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.torontohydro.com/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://www.torontohydro.com/newsroom
- group: other
  title: ''
  type: Regulations
  url: https://www.torontohydro.com/regulatory-information
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/toronto-hydro
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/torontohydro
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TorontoHydro/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/torontohydro/
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/user/TorontoHydro
- group: commercial
  href: https://artifacts.apis.io/toronto-hydro/terms/toronto-hydro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toronto-hydro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toronto-hydro/eligibility/toronto-hydro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toronto-hydro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/toronto-hydro/ai-preferences/toronto-hydro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/toronto-hydro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/toronto-hydro/data-license/toronto-hydro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/toronto-hydro-data-license.yml
- group: other
  href: https://artifacts.apis.io/toronto-hydro/privacy/toronto-hydro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toronto-hydro-privacy-policy.yml
created: '2026-07-27'
description: Toronto Hydro is the municipally owned local electricity distribution company (LDC) for the City of Toronto, delivering power to roughly 800,000 residential and business customers across Canada's largest city. It sits in the wires-and-meters layer of Ontario's electricity value chain — it does not generate power and it does not run the wholesale market (that is IESO) — so the only customer-facing data it owns is smart-meter consumption, billing and account data. Its API posture is a clean example of a mandate that produced an implementation but not a developer product — Ontario's O. Reg. 633/21 under the Electricity Act, 1998 compelled rate-regulated electricity and gas utilities to offer Green Button Download My Data and Connect My Data conforming to NAESB REQ.21 ESPI v3.3 by 1 November 2023, and Toronto Hydro runs both — customer-facing Download My Data and Connect My Data pages behind its account login, a published third-party terms-and-conditions document, and a live third-party
  onboarding portal operated by its platform vendor Savage Data Systems. But there is no developer.torontohydro.com, no docs. or api. subdomain, no published base URI, no OpenAPI, and no self-serve keys. Consumer data is available only to companies that apply, pass a connectivity test and sign the third-party terms; market and grid data are not published openly at all. Mandated, implemented, and completely gated.
image: https://www.torontohydro.com/favicon.ico
layout: provider
modified: '2026-07-27'
name: Toronto Hydro
nav: Providers
network: true
overview: 'Toronto Hydro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Application Information API, Authorization API, Batch API, and 2 more. Tagged areas include Energy, Canada, Utilities, Electricity, and Smart Metering.


  The Toronto Hydro catalog on APIs.io includes 1 Spectral governance ruleset.


  Toronto Hydro''s developer surface includes authentication, documentation, signup flow, getting-started guide, legal docs, support, FAQ, and 31 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Toronto Hydro API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: toronto-hydro-rules
scopes:
- name: Toronto Hydro Scopes
  scope_count: 0
  slug: toronto-hydro-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 13.2
      score: 37.0
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 13.0
    developer_ergonomics: 41.3
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: green-button
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/toronto-hydro/toronto-hydro-2026-09-02T163937.png
security:
- kind: authentication
  name: Toronto Hydro Authentication
  slug: toronto-hydro-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Toronto Hydro Domain Security
  slug: toronto-hydro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Onboard as a Toronto Hydro Green Button third party
  slug: toronto-hydro-green-button-onboarding
  url: https://artifacts.apis.io/toronto-hydro/skills/toronto-hydro-green-button-onboarding.md
- name: Retrieve a customer's Green Button usage data from Toronto Hydro
  slug: toronto-hydro-green-button-retrieve-usage
  url: https://artifacts.apis.io/toronto-hydro/skills/toronto-hydro-green-button-retrieve-usage.md
slug: toronto-hydro
tags:
- Energy
- Canada
- Utilities
- Electricity
- Smart Metering
- Green Button
- Grid
- Ontario
- Consumer Data
- Electricity Distribution
website: https://www.torontohydro.com/
---
