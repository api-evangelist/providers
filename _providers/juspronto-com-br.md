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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JusPronto Agentic Access
  operation_count: 1
  slug: juspronto-com-br-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://juspronto.com.br
  baseurl_source: declared
  description: Transporte Streamable HTTP do conector (autenticado).
  name: JusPronto MCP API
  slug: juspronto-com-br-mcp-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/juspronto-com-br/capabilities/juspronto-com-br-capability-edges.yml
  title: JusPronto Business Capability Map
  type: CapabilityMap
  url: capabilities/juspronto-com-br-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/juspronto-com-br/data-model/juspronto-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/juspronto-com-br-data-model.yml
- group: agent
  href: https://artifacts.apis.io/juspronto-com-br/agentic-access/juspronto-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juspronto-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/juspronto-com-br/rules/juspronto-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/juspronto-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/juspronto-com-br/vocabulary/juspronto-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/juspronto-com-br-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/juspronto-com-br/security/juspronto-com-br-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/juspronto-com-br-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/juspronto-com-br/conformance/juspronto-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juspronto-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/juspronto-com-br/llms/juspronto-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juspronto-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/juspronto-com-br/mcp/juspronto-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/juspronto-com-br-mcp.yml
- group: auth
  href: https://artifacts.apis.io/juspronto-com-br/well-known/juspronto-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/juspronto-com-br-security.txt
- group: agent
  href: https://artifacts.apis.io/juspronto-com-br/well-known/juspronto-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juspronto-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/juspronto-com-br/hosts/juspronto-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juspronto-com-br-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://juspronto.com.br/login
- group: auth
  href: https://artifacts.apis.io/juspronto-com-br/security/juspronto-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/juspronto-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/juspronto-com-br/security/juspronto-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juspronto-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juspronto.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://juspronto.com.br/developers
- group: docs
  title: ''
  type: Documentation
  url: https://juspronto.com.br/developers
- group: docs
  title: ''
  type: APIReference
  url: https://juspronto.com.br/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://juspronto.com.br/blog
created: '2026-11-13'
description: 'Software de gestão jurídica para escritórios de advocacia: todo o escritório num só sistema, conectado ao Claude e ao ChatGPT do advogado por um conector MCP, com as permissões que ele escolhe. Processos, prazos, agenda de audiências e reuniões, clientes, financeiro, documentos, equipe, portal do cliente e secretária no WhatsApp. Lê as publicações do DJEN e calcula o prazo para o advogado confirmar, e responde sobre os autos com a folha citada.'
image: https://juspronto.com.br/opengraph-image?3aed5b536b6d0270
json_schemas:
- name: RequisicaoJsonRpc
  property_count: 0
  slug: juspronto-com-br-requisicao-json-rpc
layout: provider
mcp_servers:
- description: Remote MCP server at api.juspronto.com.br requiring OAuth.
  name: JusPronto MCP Server
  slug: juspronto-com-br-mcp-yml
modified: '2026-11-13'
name: JusPronto
nav: Providers
network: true
overview: 'JusPronto publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Legal Tech, Artificial Intelligence, Software, Brazil, and Software-as-a-Service.


  The JusPronto catalog on APIs.io includes 1 Spectral governance ruleset.


  JusPronto''s developer surface includes documentation, API reference, engineering blog, and 17 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: JusPronto API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: juspronto-com-br-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/juspronto-com-br/juspronto-com-br-2026-12-08T222155.png
security:
- kind: domain-security
  name: JusPronto Domain Security
  slug: juspronto-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JusPronto Vulnerability Disclosure
  slug: juspronto-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: juspronto-com-br
tags:
- Legal Tech
- Artificial Intelligence
- Software
- Brazil
- Software-as-a-Service
website: https://juspronto.com.br/
---
