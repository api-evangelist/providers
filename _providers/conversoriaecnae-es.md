---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Conversor IAE CNAE Agentic Access
  operation_count: 23
  slug: conversoriaecnae-es-agentic-access
  summary_line: 23 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.conversoriaecnae.es/api/v1
  baseurl_source: declared
  description: Búsqueda híbrida (léxica + semántica) sobre los catálogos IAE y CNAE.
  name: Conversor IAE CNAE Búsqueda API
  slug: conversoriaecnae-es-b-squeda-api
- baseURL: https://www.conversoriaecnae.es/api/v1
  baseurl_source: declared
  description: Endpoints de enriquecimiento para bancos (KYB) y SaaS de facturación / onboarding. Requieren plan Empresa o superior.
  name: Conversor IAE CNAE B2B API
  slug: conversoriaecnae-es-b2b-api
- baseURL: https://www.conversoriaecnae.es/api/v1
  baseurl_source: declared
  description: Detalle de códigos IAE, CNAE 2025 y CNAE 2009, y lookup masivo.
  name: Conversor IAE CNAE Códigos API
  slug: conversoriaecnae-es-c-digos-api
- baseURL: https://www.conversoriaecnae.es/api/v1
  baseurl_source: declared
  description: Alta de clave, suscripción a planes de pago y consulta de uso.
  name: Conversor IAE CNAE Cuenta API
  slug: conversoriaecnae-es-cuenta-api
- baseURL: https://www.conversoriaecnae.es/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Régimen de módulos, obligaciones (modelos AEAT) y calendario de plazos.
  name: Conversor IAE CNAE Fiscal API
  slug: conversoriaecnae-es-fiscal-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/conversoriaecnae-es/agentic-access/conversoriaecnae-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conversoriaecnae-es-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/conversoriaecnae-es/rate-limits/conversoriaecnae-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conversoriaecnae-es-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conversoriaecnae-es/plans/conversoriaecnae-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conversoriaecnae-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/rules/conversoriaecnae-es-rules.yml
  title: ''
  type: Spectral
  url: rules/conversoriaecnae-es-rules.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/json-ld/conversoriaecnae-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conversoriaecnae-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/vocabulary/conversoriaecnae-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conversoriaecnae-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/conversoriaecnae-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/data-model/conversoriaecnae-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conversoriaecnae-es-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conversoriaecnae-es/changelog/conversoriaecnae-es-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conversoriaecnae-es-changelog.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/conventions/conversoriaecnae-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conversoriaecnae-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/lifecycle/conversoriaecnae-es-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conversoriaecnae-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/errors/conversoriaecnae-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conversoriaecnae-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conversoriaecnae-es/conformance/conversoriaecnae-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conversoriaecnae-es-conformance.yml
- group: other
  href: https://artifacts.apis.io/conversoriaecnae-es/overlays/conversoriaecnae-es-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conversoriaecnae-es-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/conversoriaecnae-es/llms/conversoriaecnae-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conversoriaecnae-es-llms.txt
- group: build
  href: https://artifacts.apis.io/conversoriaecnae-es/mcp/conversoriaecnae-es-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/conversoriaecnae-es-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/conversoriaecnae-es/well-known/conversoriaecnae-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conversoriaecnae-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/conversoriaecnae-es/hosts/conversoriaecnae-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conversoriaecnae-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/conversoriaecnae-es/vendors/conversoriaecnae-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conversoriaecnae-es-vendors.yml
- group: auth
  href: https://artifacts.apis.io/conversoriaecnae-es/authentication/conversoriaecnae-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conversoriaecnae-es-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conversoriaecnae-es/security/conversoriaecnae-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conversoriaecnae-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conversoriaecnae.es/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.conversoriaecnae.es/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.conversoriaecnae.es/api/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.conversoriaecnae.es/precios
- group: company
  title: ''
  type: Blog
  url: https://www.conversoriaecnae.es/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conversoriaecnae.es/terminos-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conversoriaecnae.es/politica-privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conversoriaecnae
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.conversoriaecnae.es/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://www.conversoriaecnae.es/mcp
- group: operate
  title: ''
  type: Support
  url: mailto:brian@conversoriaecnae.es
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/106352994
- group: other
  title: ''
  type: X
  url: https://x.com/conversoriaecna
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@conversoriaecnae-es
- group: other
  href: https://artifacts.apis.io/conversoriaecnae-es/privacy/conversoriaecnae-es-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conversoriaecnae-es-privacy-policy.yml
created: '2026-11-04'
description: Conversor IAE CNAE (conversoriaecnae.es) is a Spanish tax-reference service, operated by Brian Mena Gómez, that maps IAE activity codes (AEAT) to CNAE 2025 codes (INE) and CNAE 2009 to CNAE 2025, covering about 2,876 codes. Beyond the free web converter, calculators and fiscal calendar for autónomos and gestorías, it offers a REST API (OpenAPI 3.0.3, API keys with a free 250 requests/day tier and paid Profesional and Empresa plans), a remote Streamable HTTP MCP server, and an open CC-BY-4.0 IAE/CNAE dataset.
image: https://www.conversoriaecnae.es/opengraph-image?65fd5d40df7b9af2
json_schemas:
- name: CnaeDetail
  property_count: 12
  slug: conversoriaecnae-es-cnae-detail
- name: DgtDetailResponse
  property_count: 14
  slug: conversoriaecnae-es-dgt-detail-response
- name: IaeDetail
  property_count: 15
  slug: conversoriaecnae-es-iae-detail
- name: KeysRequest
  property_count: 1
  slug: conversoriaecnae-es-keys-request
- name: KeysResponse
  property_count: 3
  slug: conversoriaecnae-es-keys-response
- name: KybEnrichResponse
  property_count: 12
  slug: conversoriaecnae-es-kyb-enrich-response
- name: OnboardingActivityResponse
  property_count: 9
  slug: conversoriaecnae-es-onboarding-activity-response
- name: SearchResponse
  property_count: 5
  slug: conversoriaecnae-es-search-response
- name: SignupRequest
  property_count: 3
  slug: conversoriaecnae-es-signup-request
- name: SignupResponse
  property_count: 2
  slug: conversoriaecnae-es-signup-response
- name: SubscribeRequest
  property_count: 6
  slug: conversoriaecnae-es-subscribe-request
- name: TarifaAtEpDetail
  property_count: 12
  slug: conversoriaecnae-es-tarifa-at-ep-detail
- name: UsageResponse
  property_count: 2
  slug: conversoriaecnae-es-usage-response
jsonld:
- class_count: 56
  name: Conversoriaecnae Es Context
  property_count: 193
  slug: conversoriaecnae-es-context
layout: provider
mcp_servers:
- description: ''
  name: Conversor IAE CNAE MCP Server
  slug: mcp
modified: '2026-11-04'
name: Conversor IAE CNAE
nav: Providers
network: true
overview: 'Conversor IAE CNAE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Búsqueda API, B2B API, Códigos API, and 2 more. Tagged areas include Company, Tax, Spain, Business Classification, and CNAE.


  The Conversor IAE CNAE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conversor IAE CNAE''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, support, YouTube channel, and 29 more developer resources.'
plans:
- name: Conversor IAE CNAE Plans Pricing
  plan_count: 5
  slug: conversoriaecnae-es-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 11
  name: Conversor IAE CNAE Rate Limits
  slug: conversoriaecnae-es-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Conversor IAE CNAE API Rules
  rule_count: 74
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 8
  slug: conversoriaecnae-es-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 47.6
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
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Conversor IAE CNAE Authentication
  slug: conversoriaecnae-es-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Conversor IAE CNAE Domain Security
  slug: conversoriaecnae-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bulk-enrichment
  slug: conversoriaecnae-es-bulk-enrichment
  url: https://artifacts.apis.io/conversoriaecnae-es/skills/conversoriaecnae-es-bulk-enrichment.md
- name: classify-activity
  slug: conversoriaecnae-es-classify-activity
  url: https://artifacts.apis.io/conversoriaecnae-es/skills/conversoriaecnae-es-classify-activity.md
- name: fiscal-obligations
  slug: conversoriaecnae-es-fiscal-obligations
  url: https://artifacts.apis.io/conversoriaecnae-es/skills/conversoriaecnae-es-fiscal-obligations.md
slug: conversoriaecnae-es
tags:
- Company
- Tax
- Spain
- Business Classification
- CNAE
- IAE
- Open Data
- MCP
website: https://www.conversoriaecnae.es/
---
