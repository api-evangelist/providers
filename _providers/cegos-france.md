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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to the Cegos training catalog, e.g. the tree of training topics (GET /v1/CatalogsTopics). Requires an OAuth 2.0 client-credentials token from https://api.cegos.fr/connect/token wit
  name: Cegos Catalog API
  slug: cegos-catalog-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cegos-france/authentication/cegos-france-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cegos-france-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cegos-france/well-known/cegos-france-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cegos-france-well-known.yml
- group: other
  href: https://artifacts.apis.io/cegos-france/hosts/cegos-france-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cegos-france-hosts.yml
- group: other
  href: https://artifacts.apis.io/cegos-france/vendors/cegos-france-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cegos-france-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.cegos.fr/ressources/mag/management
- group: auth
  href: https://artifacts.apis.io/cegos-france/security/cegos-france-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cegos-france-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cegos.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cegos.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://api.cegos.fr/Documentations
- group: start
  title: ''
  type: SignUp
  url: https://api.cegos.fr/Accounts/Register
- group: start
  title: ''
  type: Login
  url: https://api.cegos.fr/Accounts/Login
- group: operate
  title: ''
  type: Support
  url: https://api.cegos.fr/Contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cegos.fr/mentions-legales
- group: company
  title: ''
  type: Blog
  url: https://www.cegos.fr/ressources/news
- group: other
  title: ''
  type: OpenIDConfiguration
  url: https://api.cegos.fr/.well-known/openid-configuration
coverage:
  checked: '2026-11-24'
  detail: api.cegos.fr documents an OAuth2 client-credentials Catalog API (example GET https://catalog.api.cegos.fr/v1/CatalogsTopics) only in prose; no OpenAPI is served on catalog.api.cegos.fr or api.cegos.fr and credentials require Cegos-validated registration.
  evidence:
  - status: 200
    url: https://api.cegos.fr/Documentations/MakeFirstCall
  - status: 404
    url: https://catalog.api.cegos.fr/swagger/v1/swagger.json
  - status: 404
    url: https://catalog.api.cegos.fr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Cegos France (cegos.fr) is the French arm of the Cegos Group, a professional training and skills-development company. Through its developer portal at api.cegos.fr it offers programmatic access to its full training catalog, secured with OAuth 2.0 / OpenID Connect client credentials issued after an application is registered and validated by Cegos (up to 48 hours).
layout: provider
modified: '2026-11-24'
name: Cegos France
nav: Providers
network: true
overview: 'Cegos France is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Training, Education, Learning, and Course Catalog.


  Cegos France''s developer surface includes authentication, documentation, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cegos France Authentication
  slug: cegos-france-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cegos France Domain Security
  slug: cegos-france-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cegos-france
tags:
- Company
- Training
- Education
- Learning
- Course Catalog
- OAuth
- France
website: https://cegos.fr/
---
