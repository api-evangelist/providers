---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Digi's (Digiventures) digital onboarding back office. It authenticates with an application ID and secret to get a 24-hour authorization token, passed as an "authorization" query parameter
  name: Digi Onboarding API (Legajos)
  slug: digi-onboarding-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/digi/conventions/digi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digi-conventions.yml
- group: start
  href: https://artifacts.apis.io/digi/sandbox/digi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/digi-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/digi/authentication/digi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digi-authentication.yml
- group: design
  href: https://artifacts.apis.io/digi/lifecycle/digi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digi/errors/digi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/digi-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/digi/well-known/digi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digi-well-known.yml
- group: other
  href: https://artifacts.apis.io/digi/hosts/digi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digi-hosts.yml
- group: build
  href: https://artifacts.apis.io/digi/integrations/digi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/digi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/digi/vendors/digi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digi-vendors.yml
- group: build
  href: https://artifacts.apis.io/digi/packages/digi-packages.yml
  title: ''
  type: SDKs
  url: packages/digi-packages.yml
- group: build
  href: https://artifacts.apis.io/digi/packages/digi-packages.yml
  title: ''
  type: Packages
  url: packages/digi-packages.yml
- group: auth
  href: https://artifacts.apis.io/digi/security/digi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digitech.la/
- group: operate
  title: ''
  type: Support
  url: https://portal.digitech.la/
- group: start
  title: ''
  type: Login
  url: https://admin.digiventures.la/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digitech.la/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digitech.la/politica-de-privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digitechla
coverage:
  checked: '2026-12-15'
  detail: Digi documents its Legajos REST API only as prose HubSpot knowledge-base pages on portal.digitech.la, with malformed endpoint strings such as "https://api..digiventures.la/ :applicationVersion /legajo". No OpenAPI, AsyncAPI or GraphQL is served on api.production.digiventures.la or api.qa.digiventures.la, and the only machine-readable artifact is a six-request public Postman collection linked from the auth page.
  evidence:
  - status: 200
    url: https://portal.digitech.la/knowledge/api-servicios
  - status: 200
    url: https://portal.digitech.la/knowledge/apis-autenticacion
  - status: 404
    url: https://api.production.digiventures.la/openapi.json
  - status: 404
    url: https://api.qa.digiventures.la/swagger.json
  - status: 200
    url: https://www.postman.com/collections/23247703-e58ccc9b-ed40-40f7-8b11-7c40bbf19c33
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Digi (digitech.la, YC W22) is a Latin American fintech technology company offering a white-label digital onboarding and lifecycle/engagement platform for banks, fintechs, financial companies and retailers. Its products cover individual and business onboarding (KYC, FaceTec facial biometrics, electronic signature), real-time online credit scoring with ML and alternative data, Open Finance APIs, fraud prevention, AI agents for back-office operations (AgenticOps), a benefits and offers marketplace, and a merchant portal.
image: https://cdn.prod.website-files.com/69c5ac4fe8bb9dc6b7e509c7/69c81e65cd1c72f2c9fba695_Webclip.png
layout: provider
modified: '2026-12-15'
name: Digi
nav: Providers
network: true
overview: 'Digi publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Onboarding API (Legajos). Tagged areas include Company, Fintech, Digital Onboarding, KYC, and Identity Verification.


  Digi''s developer surface includes sandbox, authentication, support, and 15 more developer resources.'
plans:
- name: Digi Plans Pricing
  plan_count: 0
  slug: digi-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Digi Rate Limits
  slug: digi-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 20.4
      score: 13.9
      weight: 0.15
    base: 21.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Digi Authentication
  slug: digi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Digi Domain Security
  slug: digi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digi
tags:
- Company
- Fintech
- Digital Onboarding
- KYC
- Identity Verification
- Open Banking
- Credit Scoring
- Fraud Prevention
- Latin America
website: https://digitech.la/
---
