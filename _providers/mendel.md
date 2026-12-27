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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Mendel expense management platform
  name: Mendel API
  slug: mendel-api-2
- description: Mendel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Mendel API
  slug: mendel-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/mendel/rules/mendel-rules.yml
  title: ''
  type: Spectral
  url: rules/mendel-rules.yml
- group: design
  href: https://artifacts.apis.io/mendel/json-ld/mendel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mendel-context.jsonld
- group: design
  href: https://artifacts.apis.io/mendel/vocabulary/mendel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mendel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mendel/data-model/mendel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mendel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mendel/changelog/mendel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mendel-changelog.yml
- group: design
  href: https://artifacts.apis.io/mendel/conventions/mendel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mendel-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mendel.com/
- group: auth
  href: https://artifacts.apis.io/mendel/authentication/mendel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mendel-authentication.yml
- group: design
  href: https://artifacts.apis.io/mendel/conformance/mendel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mendel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mendel/llms/mendel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mendel-llms.txt
- group: agent
  href: https://artifacts.apis.io/mendel/well-known/mendel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mendel-well-known.yml
- group: other
  href: https://artifacts.apis.io/mendel/hosts/mendel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mendel-hosts.yml
- group: other
  href: https://artifacts.apis.io/mendel/vendors/mendel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mendel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mendel.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mendel.com/ar/politica-de-privacidad/
- group: docs
  title: ''
  type: Documentation
  url: https://integrations.app.mendel.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://integrations.app.mendel.com/docs/changelog/
- group: company
  title: ''
  type: Blog
  url: https://mendel.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://integrations.app.mendel.com/docs/reference/overview/
- group: auth
  href: https://artifacts.apis.io/mendel/security/mendel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mendel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mendel/security/mendel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mendel.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.mendel.com/api/mcp
  - status: 401
    url: https://mx.stage.app.mendel.com/api/mcp
  - status: 403
    url: https://login.app.mendel.com/api/mcp
  - status: 200
    url: https://mendel.com
  reason: partner-login
  state: gated
created: '2026-12-21'
description: Mendel México es una plataforma líder en Latinoamérica para la gestión y control de gastos empresariales, ofreciendo tarjetas corporativas, inteligencia artificial y automatización para simplificar procesos financieros. La solución permite a las empresas monitorizar, aprobar y reportar gastos en tiempo real, integrándose con sistemas contables y ERP mediante APIs. Con un enfoque en la experiencia del usuario y la seguridad, Mendel ayuda a reducir fraudes y optimizar la eficiencia operativa.
image: https://mendel.com/wp-content/uploads/2026/05/producto2.jpg
json_schemas:
- name: GetApiPublicV1CompaniesResponse
  property_count: 20
  slug: mendel-get-api-public-v1-companies-response
- name: GetApiPublicV1FilesCodeResponse
  property_count: 13
  slug: mendel-get-api-public-v1-files-code-response
- name: GetApiPublicV1PassportsResponse
  property_count: 3
  slug: mendel-get-api-public-v1-passports-response
- name: GetApiPublicV1PeopleResponse
  property_count: 1
  slug: mendel-get-api-public-v1-people-response
- name: GetApiPublicV1ProjectsResponse
  property_count: 3
  slug: mendel-get-api-public-v1-projects-response
- name: GetApiPublicV1StatementsResponse
  property_count: 1
  slug: mendel-get-api-public-v1-statements-response
jsonld:
- class_count: 6
  name: Mendel Context
  property_count: 29
  slug: mendel-context
layout: provider
modified: '2026-12-21'
name: Mendel
nav: Providers
network: true
overview: 'Mendel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Expense Management, Corporate Cards, Automation, and Artificial Intelligence.


  The Mendel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mendel''s developer surface includes changelog, authentication, documentation, engineering blog, API reference, and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Mendel API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: mendel-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 19.5
      score: 21.9
      weight: 0.15
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mendel Authentication
  slug: mendel-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mendel Domain Security
  slug: mendel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mendel Trust Center
  slug: mendel-trust-center
  summary_line: SOC 2
slug: mendel
tags:
- Fintech
- Expense Management
- Corporate Cards
- Automation
- Artificial Intelligence
website: https://mendel.com
---
