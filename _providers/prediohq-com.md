---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Predio Agentic Access
  operation_count: 7
  slug: prediohq-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.prediohq.com
  baseurl_source: declared
  description: Consulta de inmuebles por referencia catastral, por coordenadas o por dirección.
  name: Predio Inmueble API
  slug: prediohq-com-inmueble-api
- baseURL: https://api.prediohq.com
  baseurl_source: declared
  description: Salud y descubrimiento.
  name: Predio Operación API
  slug: prediohq-com-operaci-n-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/prediohq-com/capabilities/prediohq-com-capability-edges.yml
  title: Predio Business Capability Map
  type: CapabilityMap
  url: capabilities/prediohq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prediohq-com/agentic-access/prediohq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prediohq-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prediohq-com/plans/prediohq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prediohq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prediohq-com/rules/prediohq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prediohq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prediohq-com/json-ld/prediohq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prediohq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prediohq-com/vocabulary/prediohq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prediohq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prediohq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prediohq-com/data-model/prediohq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prediohq-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/prediohq-com/security/prediohq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prediohq-com-domain-security.yml
- group: design
  href: https://artifacts.apis.io/prediohq-com/errors/prediohq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prediohq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prediohq-com/conformance/prediohq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prediohq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prediohq-com/llms/prediohq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prediohq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prediohq-com/hosts/prediohq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prediohq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prediohq-com/vendors/prediohq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prediohq-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://prediohq.com/login
- group: auth
  href: https://artifacts.apis.io/prediohq-com/authentication/prediohq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prediohq-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://prediohq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://prediohq.com/openapi.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://prediohq.com/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://prediohq.com/pricing
- group: agent
  title: ''
  type: llms
  url: https://prediohq.com/llms.txt
created: '2026-11-21'
description: Predio provides clean, structured JSON data from the Spanish Cadastre, offering REST and MCP endpoints to retrieve property information by cadastral reference, coordinates, or address. It serves proptech, real‑estate, and AI agents with up to 250 free credits per month, detailed pricing, and early‑access features like ParcelGuard. The service caches official data, handles errors predictably, and operates under a public‑data license from the Dirección General del Catastro.
image: https://prediohq.com/og.svg
json_schemas:
- name: Lat
  property_count: 0
  slug: prediohq-com-lat
- name: Lon
  property_count: 0
  slug: prediohq-com-lon
- name: Province
  property_count: 0
  slug: prediohq-com-province
- name: Referencia
  property_count: 0
  slug: prediohq-com-referencia
- name: Srs
  property_count: 0
  slug: prediohq-com-srs
- name: StreetType
  property_count: 0
  slug: prediohq-com-street-type
jsonld:
- class_count: 11
  name: Prediohq Com Context
  property_count: 39
  slug: prediohq-com-context
layout: provider
modified: '2026-11-21'
name: Predio
nav: Providers
network: true
overview: 'Predio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inmueble API and Operación API. Tagged areas include PropTech, Real Estate, Data API, Spanish Cadastre, and MCP.


  The Predio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Predio''s developer surface includes authentication, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: Predio Plans Pricing
  plan_count: 5
  slug: prediohq-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Predio API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 5
    warn: 1
  slug: prediohq-com-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Predio Authentication
  slug: prediohq-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Predio Domain Security
  slug: prediohq-com-domain-security
  summary_line: TLSv1.3
slug: prediohq-com
tags:
- PropTech
- Real Estate
- Data API
- Spanish Cadastre
- MCP
website: https://prediohq.com/
---
