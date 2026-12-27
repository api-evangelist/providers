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
api_count: 1
apis:
- description: Web service giving access to the information and search options of the CBE public search, for integration in applications; access requires a CBE Open Data account (login at kbopub.economie.fgov.be/kbo
  name: CBE Public Search Web Service
  slug: cbe-public-search-web-service
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/kbopub-economie-fgov-be/security/kbopub-economie-fgov-be-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kbopub-economie-fgov-be-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/kbopub-economie-fgov-be/hosts/kbopub-economie-fgov-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kbopub-economie-fgov-be-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kbopub-economie-fgov-be/security/kbopub-economie-fgov-be-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kbopub-economie-fgov-be-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kbopub-economie-fgov-be/security/kbopub-economie-fgov-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kbopub-economie-fgov-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kbopub.economie.fgov.be
- group: docs
  title: ''
  type: Documentation
  url: https://economie.fgov.be/en/themes/enterprises/crossroads-bank-enterprises/services-everyone/public-data-available-reuse/cbe-open-data
- group: start
  title: ''
  type: Login
  url: https://kbopub.economie.fgov.be/kbo-open-data/
- group: start
  title: ''
  type: SignUp
  url: https://kbopub.economie.fgov.be/kbo-open-data/signup?form
coverage:
  checked: '2026-11-11'
  detail: The CBE Public Search Web Service and Open Data files are reached only through the username/password login of the kbo-open-data application (account by signup), and the economie.fgov.be documentation pages answer automated clients with an F5 CAPTCHA, so no WSDL or OpenAPI contract could be retrieved.
  evidence:
  - status: 200
    url: https://kbopub.economie.fgov.be/kbo-open-data/
  - status: 200
    url: https://economie.fgov.be/en/themes/enterprises/crossroads-bank-enterprises/services-everyone/public-data-available-reuse/cbe-public-search-web-service
  reason: partner-login
  state: gated
created: '2026-11-11'
description: The Crossroads Bank for Enterprises (Kruispuntbank van Ondernemingen / Banque-Carrefour des Entreprises) is the Belgian federal register of enterprises run by the FPS Economy. Its CBE Open Data application offers free downloadable files of all active registered entities and the paid CBE Public Search Web Service for integrating register search into applications; both sit behind a username/password account created via the kbo-open-data signup form.
layout: provider
modified: '2026-11-11'
name: Crossroads Bank for Enterprises (CBE / KBO / BCE)
nav: Providers
network: true
overview: 'Crossroads Bank for Enterprises (CBE / KBO / BCE) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Belgium, Business Registry, and Open Data.


  Crossroads Bank for Enterprises (CBE / KBO / BCE)''s developer surface includes documentation, signup flow, and 6 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 13.3
      score: 15.3
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kbopub-economie-fgov-be/kbopub-economie-fgov-be-2026-12-08T222535.png
security:
- kind: domain-security
  name: Crossroads Bank for Enterprises (CBE / KBO / BCE) Domain Security
  slug: kbopub-economie-fgov-be-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crossroads Bank for Enterprises (CBE / KBO / BCE) Vulnerability Disclosure
  slug: kbopub-economie-fgov-be-vulnerability-disclosure
  summary_line: no policy recorded
slug: kbopub-economie-fgov-be
tags:
- Company
- Government
- Belgium
- Business Registry
- Open Data
- Company Data
website: https://kbopub.economie.fgov.be
---
