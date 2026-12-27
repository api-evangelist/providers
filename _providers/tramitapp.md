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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: TramitApp Agentic Access
  operation_count: 37
  slug: tramitapp-agentic-access
  summary_line: 37 operations · 23 acting
api_count: 1
apis:
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Documentos API from TramitApp — 1 operation(s) for documentos.
  name: TramitApp Documentos API
  slug: tramitapp-documentos-api
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Empleados API from TramitApp — 6 operation(s) for empleados.
  name: TramitApp Empleados API
  slug: tramitapp-empleados-api
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Saldo de Vacaciones API from TramitApp — 1 operation(s) for saldo de vacaciones.
  name: TramitApp Saldo de Vacaciones API
  slug: tramitapp-saldo-de-vacaciones-api
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Sociedades API from TramitApp — 10 operation(s) for sociedades.
  name: TramitApp Sociedades API
  slug: tramitapp-sociedades-api
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Trámites API from TramitApp — 10 operation(s) for trámites.
  name: TramitApp Trámites API
  slug: tramitapp-tr-mites-api
- baseURL: https://rrhh.tramitapp.com/tramitapi
  baseurl_source: declared
  description: The Turnos y horarios API from TramitApp — 3 operation(s) for turnos y horarios.
  name: TramitApp Turnos y horarios API
  slug: tramitapp-turnos-y-horarios-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/tramitapp/capabilities/tramitapp-capability-edges.yml
  title: TramitApp Business Capability Map
  type: CapabilityMap
  url: capabilities/tramitapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tramitapp/agentic-access/tramitapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tramitapp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tramitapp/rules/tramitapp-rules.yml
  title: ''
  type: Spectral
  url: rules/tramitapp-rules.yml
- group: design
  href: https://artifacts.apis.io/tramitapp/json-ld/tramitapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tramitapp-context.jsonld
- group: design
  href: https://artifacts.apis.io/tramitapp/vocabulary/tramitapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tramitapp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tramitapp/data-model/tramitapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tramitapp-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tramitapp.com/seguridad-informacion/
- group: design
  href: https://artifacts.apis.io/tramitapp/errors/tramitapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tramitapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tramitapp/conformance/tramitapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tramitapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tramitapp/llms/tramitapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tramitapp-llms.txt
- group: auth
  href: https://artifacts.apis.io/tramitapp/well-known/tramitapp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tramitapp-security.txt
- group: agent
  href: https://artifacts.apis.io/tramitapp/well-known/tramitapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tramitapp-well-known.yml
- group: other
  href: https://artifacts.apis.io/tramitapp/hosts/tramitapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tramitapp-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tramitapp.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tramitapp
- group: auth
  href: https://artifacts.apis.io/tramitapp/security/tramitapp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tramitapp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tramitapp/security/tramitapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tramitapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tramitapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rrhh.tramitapp.com/doc
- group: docs
  title: ''
  type: APIReference
  url: https://www.tramitapp.com/api-software-recursos-humanos/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tramitapp.com/precios-software-de-recursos-humanos/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tramitapp.com/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tramitapp.com/politica-de-privacidad/
created: '2026-11-24'
description: TramitApp provides cloud‑based human resources management software for Spanish‑language businesses. Its platform includes time‑tracking, shift planning, payroll integration, expense control, performance evaluation, electronic signatures, document management, employee portal, certified communications, whistle‑blowing channel, and AI‑assisted automation. Over 3,000 companies use TramitApp, paying from €3 per employee per month, with a free trial and demo available. The service offers a public REST API and webhooks for integration with ERP, payroll, and third‑party tools like Zapier and SSO.
image: https://www.tramitapp.com/img/og-home.jpg
json_schemas:
- name: clocking_request
  property_count: 13
  slug: tramitapp-clocking-request
- name: company
  property_count: 9
  slug: tramitapp-company
- name: employee
  property_count: 42
  slug: tramitapp-employee
- name: new_employee
  property_count: 39
  slug: tramitapp-new-employee
- name: quadrant
  property_count: 8
  slug: tramitapp-quadrant
- name: shift
  property_count: 3
  slug: tramitapp-shift
jsonld:
- class_count: 35
  name: Tramitapp Context
  property_count: 127
  slug: tramitapp-context
layout: provider
modified: '2026-11-24'
name: TramitApp
nav: Providers
network: true
overview: 'TramitApp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Documentos API, Empleados API, Saldo de Vacaciones API, and 3 more. Tagged areas include Human Resources, Software-as-a-Service, Payroll, Time Tracking, and Spanish.


  The TramitApp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TramitApp''s developer surface includes engineering blog, documentation, API reference, pricing, and 19 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: TramitApp API Rules
  rule_count: 52
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 11
  slug: tramitapp-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.8
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: domain-security
  name: TramitApp Domain Security
  slug: tramitapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TramitApp Vulnerability Disclosure
  slug: tramitapp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tramitapp
tags:
- Human Resources
- Software-as-a-Service
- Payroll
- Time Tracking
- Spanish
website: https://www.tramitapp.com/
---
