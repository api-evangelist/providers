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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    pagination_ratio: false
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
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ojo de Fuego Agentic Access
  operation_count: 5
  slug: ojodefuego-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://ojodefuego.com
  baseurl_source: declared
  description: Cifras del banco de preguntas.
  name: Ojo de Fuego Estudio API
  slug: ojodefuego-estudio-api
- baseURL: https://ojodefuego.com
  baseurl_source: declared
  description: Convocatorias y documentos oficiales.
  name: Ojo de Fuego Radar API
  slug: ojodefuego-radar-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/ojodefuego/agentic-access/ojodefuego-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ojodefuego-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ojodefuego/rules/ojodefuego-rules.yml
  title: ''
  type: Spectral
  url: rules/ojodefuego-rules.yml
- group: design
  href: https://artifacts.apis.io/ojodefuego/json-ld/ojodefuego-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ojodefuego-context.jsonld
- group: design
  href: https://artifacts.apis.io/ojodefuego/vocabulary/ojodefuego-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ojodefuego-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ojodefuego/data-model/ojodefuego-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ojodefuego-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ojodefuego/security/ojodefuego-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ojodefuego-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ojodefuego/errors/ojodefuego-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ojodefuego-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ojodefuego/conformance/ojodefuego-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ojodefuego-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ojodefuego/llms/ojodefuego-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ojodefuego-llms.txt
- group: auth
  href: https://artifacts.apis.io/ojodefuego/well-known/ojodefuego-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ojodefuego-security.txt
- group: agent
  href: https://artifacts.apis.io/ojodefuego/well-known/ojodefuego-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ojodefuego-well-known.yml
- group: other
  href: https://artifacts.apis.io/ojodefuego/hosts/ojodefuego-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ojodefuego-hosts.yml
- group: other
  href: https://artifacts.apis.io/ojodefuego/vendors/ojodefuego-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ojodefuego-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://ojodefuego.com/api/auth/social/google/login
- group: docs
  title: ''
  type: APIReference
  url: https://ojodefuego.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ojodefuego/security/ojodefuego-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ojodefuego-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ojodefuego/security/ojodefuego-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ojodefuego-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ojodefuego.com
- group: docs
  title: ''
  type: Documentation
  url: https://ojodefuego.com/api/publico/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ojodefuego.com/legal/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ojodefuego.com/legal/terminos
- group: other
  title: ''
  type: CookiePolicy
  url: https://ojodefuego.com/legal/cookies
created: '2026-12-05'
description: Ojo de Fuego provides a platform for Spanish firefighter recruitment, aggregating official bulletins, exam questions, and a free radar of upcoming calls with deadlines and available positions. The service offers spaced‑repetition study tools, manual reviews, and up‑to‑date convocations, helping candidates prepare efficiently for public service exams.
image: https://ojodefuego.com/static/og-card.png
json_schemas:
- name: Administracion
  property_count: 10
  slug: ojodefuego-administracion
- name: Cifras
  property_count: 4
  slug: ojodefuego-cifras
- name: Documento
  property_count: 9
  slug: ojodefuego-documento
- name: ProcesoDetalle
  property_count: 3
  slug: ojodefuego-proceso-detalle
- name: Proceso
  property_count: 15
  slug: ojodefuego-proceso
jsonld:
- class_count: 6
  name: Ojodefuego Context
  property_count: 38
  slug: ojodefuego-context
layout: provider
modified: '2026-12-05'
name: Ojo de Fuego
nav: Providers
network: true
overview: 'Ojo de Fuego publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Estudio API and Radar API. Tagged areas include Company, Education, Recruiting, Firefighter, and Spain.


  The Ojo de Fuego catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ojo de Fuego''s developer surface includes API reference, documentation, and 20 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ojo de Fuego API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 1
  slug: ojodefuego-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.4
      score: 28.7
      weight: 0.15
    base: 38.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Ojo de Fuego Domain Security
  slug: ojodefuego-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ojo de Fuego Vulnerability Disclosure
  slug: ojodefuego-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ojodefuego
tags:
- Company
- Education
- Recruiting
- Firefighter
- Spain
website: https://ojodefuego.com
---
