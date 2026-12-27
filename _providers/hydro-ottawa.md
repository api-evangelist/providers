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
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Application Information endpoints
  name: Hydro Ottawa Application Information API
  slug: hydro-ottawa-applicationinformation-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Authorization endpoints
  name: Hydro Ottawa Authorization API
  slug: hydro-ottawa-authorization-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Batch data transfer endpoints
  name: Hydro Ottawa Batch API
  slug: hydro-ottawa-batch-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: spec
  description: Usage Point endpoints
  name: Hydro Ottawa Usage Point API
  slug: hydro-ottawa-usagepoint-api
artifact_total: 11
collections:
- collection_type: open
  name: Green Button API Documentation
  slug: open-hydro-ottawa-green-button-espi
common:
- group: other
  href: https://artifacts.apis.io/hydro-ottawa/overlays/hydro-ottawa-green-button-espi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hydro-ottawa-green-button-espi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hydro-ottawa/security/hydro-ottawa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydro-ottawa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hydro-ottawa/scopes/hydro-ottawa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hydro-ottawa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hydro-ottawa/authentication/hydro-ottawa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydro-ottawa-authentication.yml
- group: build
  href: https://artifacts.apis.io/hydro-ottawa/packages/hydro-ottawa-packages.yml
  title: ''
  type: Packages
  url: packages/hydro-ottawa-packages.yml
- group: agent
  href: https://artifacts.apis.io/hydro-ottawa/well-known/hydro-ottawa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydro-ottawa-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hydro-ottawa/llms/hydro-ottawa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydro-ottawa-llms.txt
- group: design
  href: https://artifacts.apis.io/hydro-ottawa/conformance/hydro-ottawa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydro-ottawa-conformance.yml
- group: design
  href: https://artifacts.apis.io/hydro-ottawa/errors/hydro-ottawa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydro-ottawa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hydro-ottawa/lifecycle/hydro-ottawa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydro-ottawa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hydro-ottawa/conventions/hydro-ottawa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydro-ottawa-conventions.yml
- group: design
  href: https://artifacts.apis.io/hydro-ottawa/data-model/hydro-ottawa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hydro-ottawa-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hydro-ottawa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://hydroottawa.com/
- group: company
  title: ''
  type: Website
  url: https://hydroottawagroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ottawaonboarding.savagedata.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://hydroottawa.com/en/accounts-services/services/green-button/green-button-and-third-party-registration
- group: start
  title: ''
  type: SignUp
  url: https://ottawaonboarding.savagedata.com/
- group: company
  title: ''
  type: Blog
  url: https://hydroottawa.com/en/about-us/blogs-articles
- group: company
  title: ''
  type: BlogRSS
  url: https://hydroottawa.com/en/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydroottawa.com/en/about-us/policies-and-terms/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydroottawa.com/en/about-us/policies-and-terms/privacy-notice
- group: docs
  title: ''
  type: Documentation
  url: https://hydroottawa.com/en/residential/rates-billing/track-your-usage/green-button
- group: other
  title: ''
  type: Registration
  url: https://ottawaonboarding.savagedata.com/
- group: operate
  title: ''
  type: Support
  url: https://hydroottawa.com/en/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://outages.hydroottawa.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hydroottawa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hydro-ottawa
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/hydroottawa.bsky.social
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/hydroottawalimited/
- group: commercial
  href: https://artifacts.apis.io/hydro-ottawa/terms/hydro-ottawa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydro-ottawa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydro-ottawa/privacy/hydro-ottawa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydro-ottawa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hydro-ottawa/eligibility/hydro-ottawa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hydro-ottawa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hydro-ottawa/data-license/hydro-ottawa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydro-ottawa-data-license.yml
created: '2026-07-27'
description: 'Hydro Ottawa Holding Inc. is a private corporation 100 percent owned by the City of Ottawa, and the parent of Hydro Ottawa Limited — the regulated local distribution company (LDC) that delivers electricity to roughly 372,000 customers in Ottawa and Casselman, Ontario — alongside Portage Power (Ontario''s largest municipally-owned renewable generator, with run-of-river hydroelectric plants at Chaudière Falls and elsewhere in Ontario, Quebec and New York plus solar installations across Ottawa), Envari (energy solutions) and Hiboo Networks (fibre). It sits at the wires-and-meter end of the Canadian value chain: it does not run the market — that is IESO — and it is not a competitive retailer, it is the monopoly distributor that owns the smart meter, the interval data and the billing relationship. Its API posture exists because Ontario legislated it. Ontario Regulation 633/21 (Energy Data) under the Electricity Act, 1998 compels roughly sixty electricity and natural gas utilities
  in the province to implement Green Button Download My Data and Green Button Connect My Data to the NAESB REQ.21 ESPI v3.3 standard and to have those implementations certified by the Green Button Alliance — a province-level, standard-specific consumer data mandate with no Canadian national equivalent. Hydro Ottawa states on its own site that it offers both services free of charge and that third parties must complete its onboarding process and certify with the GBA. Two live surfaces back that up: a customer Green Button authorization portal at https://hydroottawa.savagedata.com/Connect/Authorize (HTTP 200) and an anonymously reachable third-party developer registration application at https://ottawaonboarding.savagedata.com/ (HTTP 200), both operated by the North Bay vendor Savage Data Systems. What could NOT be verified is the thing the mandate actually requires: no ESPI base URI is published anywhere, the vendor host is a catch-all Blazor SPA that returns HTTP 200 with identical HTML for
  every path including invented ones, no OpenID Connect discovery document is served anonymously, and no public Green Button Alliance certificate register listing Hydro Ottawa by name could be found. The mandate is recorded here as claimed-and-plausibly- operating, not as verified. Everything else is closed: hydroottawa.com returns 404 for /developers, /api, /docs, /data, /openapi.json and /swagger.json; developers.hydroottawa.com does not resolve and developersdev.hydroottawa.com answers HTTP 530 through Cloudflare; api.hydroottawa.com exists but returns 403 at root and 404 on every path; the github.com/hydroottawa organization has existed since 2015 with zero public repositories; and the City of Ottawa open data portal carries 682 datasets, none of them Hydro Ottawa''s. The one genuinely open, anonymous, machine-readable feed carrying Hydro Ottawa data — live outage counts under the KUBRA StormCenter instance behind outages.hydroottawa.com — is undocumented vendor infrastructure that Hydro
  Ottawa does not publish as a product, and it is deliberately not listed as an API here. Hydro Ottawa is therefore a utility with a mandated consumer data API it does not document, and no open market data at all.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-27'
name: Hydro Ottawa
nav: Providers
network: true
overview: 'Hydro Ottawa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Application Information API, Authorization API, Batch API, and 1 more. Tagged areas include Energy, Canada, Ontario, Utilities, and Electricity.


  The Hydro Ottawa catalog on APIs.io includes 1 Spectral governance ruleset.


  Hydro Ottawa''s developer surface includes authentication, getting-started guide, signup flow, engineering blog, documentation, support, YouTube channel, and 27 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Hydro Ottawa API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: hydro-ottawa-rules
scopes:
- name: Hydro Ottawa Scopes
  scope_count: 0
  slug: hydro-ottawa-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.72
      facet: regulatory
      mean: 13.2
      score: 38.0
      weight: 0.15
    base: 25.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 27
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 13.0
    developer_ergonomics: 29.7
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.2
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
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hydro-ottawa/hydro-ottawa-2026-08-07T170509.png
security:
- kind: authentication
  name: Hydro Ottawa Authentication
  slug: hydro-ottawa-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Hydro Ottawa Domain Security
  slug: hydro-ottawa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Onboard as a Hydro Ottawa Green Button third party
  slug: hydro-ottawa-green-button-onboarding
  url: https://artifacts.apis.io/hydro-ottawa/skills/hydro-ottawa-green-button-onboarding.md
- name: Retrieve a customer's Green Button usage data from Hydro Ottawa
  slug: hydro-ottawa-green-button-retrieve-usage
  url: https://artifacts.apis.io/hydro-ottawa/skills/hydro-ottawa-green-button-retrieve-usage.md
slug: hydro-ottawa
tags:
- Energy
- Canada
- Ontario
- Utilities
- Electricity
- Electricity Distribution
- Smart Metering
- Green Button
- ESPI
- Municipal Utility
- Renewables
- Hydroelectric
- Solar
- Demand Response
- Grid
website: https://hydroottawa.com/
---
