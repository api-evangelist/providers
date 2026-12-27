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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: Fracttal Agentic Access
  operation_count: 139
  slug: fracttal-agentic-access
  summary_line: 139 operations · 77 acting
api_count: 123
apis:
- description: Fracttal provides a CMMS API documented on their website, but no public machine‑readable contract could be retrieved.
  name: Fracttal API
  slug: fracttal-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Activos API from Fracttal, for activos.
  name: Fracttal Activos API
  slug: fracttal-activos-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Almacenes API from Fracttal, for almacenes.
  name: Fracttal Almacenes API
  slug: fracttal-almacenes-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Compañía API from Fracttal, for compañía.
  name: Fracttal Compañía API
  slug: fracttal-compania-api
- baseURL_template: https://one.fracttal.com/hub/api/v1/dags/{dag_id}/stats
  baseurl_source: spec_template
  description: The Estadistica De Ejecucion De Un Dag API from Fracttal, for estadistica de ejecucion de un dag.
  name: Fracttal Estadistica De Ejecucion De Un Dag API
  slug: fracttal-estadistica-de-ejecucion-de-un-dag-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Medidores API from Fracttal, for medidores.
  name: Fracttal Medidores API
  slug: fracttal-medidores-api
- baseURL_template: https://one.fracttal.com/hub/api/v1/dags/{dag_id}/runs/{date}/{run_id}/phases/{phase}/data
  baseurl_source: spec_template
  description: The New Endpoint 1 API from Fracttal, for new endpoint 1.
  name: Fracttal New Endpoint 1 API
  slug: fracttal-new-endpoint-1-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Órdenes de trabajo API from Fracttal, for órdenes de trabajo.
  name: Fracttal Órdenes de trabajo API
  slug: fracttal-ordenes-de-trabajo-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Presupuesto API from Fracttal, for presupuesto.
  name: Fracttal Presupuesto API
  slug: fracttal-presupuesto-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Recursos humanos API from Fracttal, for recursos humanos.
  name: Fracttal Recursos humanos API
  slug: fracttal-recursos-humanos-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Solicitudes de material API from Fracttal, for solicitudes de material.
  name: Fracttal Solicitudes de material API
  slug: fracttal-solicitudes-de-material-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Solicitudes de trabajo API from Fracttal, for solicitudes de trabajo.
  name: Fracttal Solicitudes de trabajo API
  slug: fracttal-solicitudes-de-trabajo-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Tareas API from Fracttal, for tareas.
  name: Fracttal Tareas API
  slug: fracttal-tareas-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Terceros API from Fracttal, for terceros.
  name: Fracttal Terceros API
  slug: fracttal-terceros-api
- baseURL: https://app.fracttal.com/api
  baseurl_source: declared
  description: The Transversal API from Fracttal, for transversal.
  name: Fracttal Transversal API
  slug: fracttal-transversal-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/fracttal/capabilities/fracttal-capability-edges.yml
  title: Fracttal Business Capability Map
  type: CapabilityMap
  url: capabilities/fracttal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fracttal/agentic-access/fracttal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fracttal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fracttal/rules/fracttal-rules.yml
  title: ''
  type: Spectral
  url: rules/fracttal-rules.yml
- group: design
  href: https://artifacts.apis.io/fracttal/vocabulary/fracttal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fracttal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fracttal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fracttal/authentication/fracttal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fracttal-authentication.yml
- group: design
  href: https://artifacts.apis.io/fracttal/errors/fracttal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fracttal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fracttal/conformance/fracttal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fracttal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fracttal/llms/fracttal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fracttal-llms.txt
- group: agent
  href: https://artifacts.apis.io/fracttal/well-known/fracttal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fracttal-well-known.yml
- group: other
  href: https://artifacts.apis.io/fracttal/hosts/fracttal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fracttal-hosts.yml
- group: other
  href: https://artifacts.apis.io/fracttal/vendors/fracttal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fracttal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fracttal.com/es/aviso-legal
- group: operate
  title: ''
  type: Support
  url: https://help.fracttal.com/hc/es-es
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fracttal.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fracttal.com/en/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.fracttal.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.fracttal.com/fr/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.fracttal.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://dev.fracttal.com/
- group: auth
  href: https://artifacts.apis.io/fracttal/security/fracttal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fracttal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fracttal.com
coverage:
  checked: '2026-12-02'
  detail: Provider documentation pages exist but no public OpenAPI/AsyncAPI/GraphQL contract could be retrieved.
  evidence:
  - status: 302
    url: https://api.fracttal.com/openapi/fracttal-actualizar-anotaciones-de-una-ot-api-openapi.yml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Fracttal provides an AI‑powered Computerized Maintenance Management System (CMMS) that helps organizations automate, monitor, and optimize asset maintenance. The platform integrates IoT sensors, predictive analytics, and workflow automation to reduce downtime, improve asset availability, and ensure regulatory compliance across industries such as manufacturing, food & beverage, energy, and healthcare. It offers modules for work order management, inventory control, preventive maintenance scheduling, and real‑time dashboards, serving thousands of companies in over 60 countries.
image: https://www.fracttal.com/hubfs/assets/media/images/global/featured/featured.webp
layout: provider
modified: '2026-12-02'
name: Fracttal
nav: Providers
network: true
overview: 'Fracttal publishes 123 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Activos API, Almacenes API, Compañía API, and 12 more. Tagged areas include Company, Maintenance, Artificial Intelligence, IoT, and Asset Management.


  The Fracttal catalog on APIs.io includes 1 Spectral governance ruleset.


  Fracttal''s developer surface includes authentication, support, changelog, engineering blog, API reference, documentation, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Fracttal API Rules
  rule_count: 51
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 18
  slug: fracttal-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.9
    developer_ergonomics: 23.8
    discoverability: 69.6
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fracttal/fracttal-2026-12-08T210645.png
security:
- kind: authentication
  name: Fracttal Authentication
  slug: fracttal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fracttal Domain Security
  slug: fracttal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: fracttal-create-tercero-with-contact-and-service
  slug: fracttal-create-tercero-with-contact-and-service
  url: https://artifacts.apis.io/fracttal/skills/fracttal-create-tercero-with-contact-and-service.md
- name: fracttal-solicitudes-create-and-attach
  slug: fracttal-solicitudes-create-and-attach
  url: https://artifacts.apis.io/fracttal/skills/fracttal-solicitudes-create-and-attach.md
- name: fracttal-update-work-order
  slug: fracttal-update-work-order
  url: https://artifacts.apis.io/fracttal/skills/fracttal-update-work-order.md
slug: fracttal
tags:
- Company
- Maintenance
- Artificial Intelligence
- IoT
- Asset Management
website: https://www.fracttal.com
---
