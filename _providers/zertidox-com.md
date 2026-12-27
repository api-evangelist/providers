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
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zertidox Agentic Access
  operation_count: 7
  slug: zertidox-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://zertidox.com/api/v1
  baseurl_source: declared
  description: The account behind the API key.
  name: Zertidox Account API
  slug: zertidox-com-account-api
- baseURL: https://zertidox.com/api/v1
  baseurl_source: declared
  description: Request types and their fields.
  name: Zertidox Catalog API
  slug: zertidox-com-catalog-api
- baseURL: https://zertidox.com/api/v1
  baseurl_source: declared
  description: Create and follow requests.
  name: Zertidox Requests API
  slug: zertidox-com-requests-api
- baseURL: https://zertidox.com/api/v1
  baseurl_source: declared
  description: Get notified when a request changes status.
  name: Zertidox Webhooks API
  slug: zertidox-com-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Zertidox Com Webhooks
  slug: zertidox-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/zertidox-com/agentic-access/zertidox-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zertidox-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/rules/zertidox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zertidox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/json-ld/zertidox-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zertidox-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zertidox-com/vocabulary/zertidox-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zertidox-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zertidox-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/asyncapi/zertidox-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zertidox-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/data-model/zertidox-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zertidox-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/conventions/zertidox-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zertidox-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/conventions/zertidox-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zertidox-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zertidox-com/security/zertidox-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zertidox-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/errors/zertidox-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zertidox-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zertidox-com/conformance/zertidox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zertidox-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zertidox-com/llms/zertidox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zertidox-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zertidox-com/mcp/zertidox-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zertidox-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zertidox-com/well-known/zertidox-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zertidox-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zertidox-com/well-known/zertidox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zertidox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zertidox-com/hosts/zertidox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zertidox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zertidox-com/vendors/zertidox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zertidox-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zertidox.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zertidox.com/privacidad
- group: start
  title: ''
  type: Login
  url: https://zertidox.com/auth/login
- group: docs
  title: ''
  type: APIReference
  url: https://zertidox.com/developers/api
- group: auth
  href: https://artifacts.apis.io/zertidox-com/authentication/zertidox-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zertidox-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zertidox-com/security/zertidox-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zertidox-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zertidox-com/security/zertidox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zertidox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zertidox.com/
created: '2026-11-29'
description: Zertidox is a Spanish platform that digitizes and automates the issuance of civil certificates and legal documents, offering services such as birth, marriage, and death certificates, property valuation, rental contracts, and tax calculations. Founded by lawyer Victor Heredia, it aims to eliminate queues and streamline bureaucratic procedures for individuals and businesses through AI‑enhanced tools.
image: https://zertidox.com/opengraph-image?v=2026-10-19
json_schemas:
- name: Catalogo
  property_count: 1
  slug: zertidox-com-catalogo
- name: Cuenta
  property_count: 2
  slug: zertidox-com-cuenta
- name: ListaSolicitudes
  property_count: 4
  slug: zertidox-com-lista-solicitudes
- name: SolicitudDetalle
  property_count: 11
  slug: zertidox-com-solicitud-detalle
- name: SolicitudResumen
  property_count: 8
  slug: zertidox-com-solicitud-resumen
- name: Webhook
  property_count: 6
  slug: zertidox-com-webhook
jsonld:
- class_count: 8
  name: Zertidox Com Context
  property_count: 24
  slug: zertidox-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at zertidox.com.
  name: Zertidox MCP Server
  slug: zertidox-com-mcp-yml
modified: '2026-11-29'
name: Zertidox
nav: Providers
network: true
overview: 'Zertidox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Catalog API, Requests API, and 1 more. Tagged areas include Company, Certificates, Legal Tech, Spain, and Artificial Intelligence.


  The Zertidox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zertidox''s developer surface includes API reference, authentication, and 24 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Zertidox API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 5
    warn: 1
  slug: zertidox-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 24.9
    discoverability: 85.0
    operational_transparency: 16.7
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
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zertidox Authentication
  slug: zertidox-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zertidox Domain Security
  slug: zertidox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zertidox Vulnerability Disclosure
  slug: zertidox-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: zertidox-com-main
  slug: zertidox-com-main
  url: https://artifacts.apis.io/zertidox-com/skills/zertidox-com-main.md
slug: zertidox-com
tags:
- Company
- Certificates
- Legal Tech
- Spain
- Artificial Intelligence
website: https://zertidox.com/
---
