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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Verithic Agentic Access
  operation_count: 4
  slug: verithic-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://verithic.com
  baseurl_source: declared
  description: The Data API from Verithic, for data.
  name: Verithic Data API
  slug: verithic-com-data-api
- baseURL: https://verithic.com
  baseurl_source: declared
  description: The Public API from Verithic, for public.
  name: Verithic Public API
  slug: verithic-com-public-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/verithic-com/capabilities/verithic-com-capability-edges.yml
  title: Verithic Business Capability Map
  type: CapabilityMap
  url: capabilities/verithic-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verithic-com/agentic-access/verithic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verithic-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verithic-com/rules/verithic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verithic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/verithic-com/json-ld/verithic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verithic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/verithic-com/vocabulary/verithic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verithic-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verithic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verithic-com/data-model/verithic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verithic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/verithic-com/errors/verithic-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verithic-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verithic-com/conformance/verithic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verithic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verithic-com/llms/verithic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verithic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/verithic-com/mcp/verithic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verithic-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/verithic-com/hosts/verithic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verithic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verithic-com/vendors/verithic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verithic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/verithic-com/security/verithic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verithic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verithic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://verithic.com/guides/moving-to-spain-checklist
- group: company
  title: ''
  type: Newsroom
  url: https://verithic.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verithic.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://verithic.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verithic.com/terms
created: '2026-11-27'
description: Verithic provides data-driven insights to help individuals and families decide where to live in Spain. Their platform aggregates open government data on housing costs, commuting times, tax relief, and quality‑of‑life metrics, presenting personalized town rankings, cost‑of‑moving calculators, and property‑tax (IBI) relief information. The service is free to use, does not sell property, and offers tools such as a tourist‑rental licence checker and rent‑cap forecasts.
image: https://verithic.com/og-banner.jpg
json_schemas:
- name: FichaMunicipio
  property_count: 6
  slug: verithic-com-ficha-municipio
- name: JsonRpc
  property_count: 4
  slug: verithic-com-json-rpc
- name: ListaMunicipios
  property_count: 6
  slug: verithic-com-lista-municipios
jsonld:
- class_count: 7
  name: Verithic Com Context
  property_count: 43
  slug: verithic-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at verithic.com.
  name: Verithic MCP Server
  slug: verithic-com-mcp-yml
modified: '2026-11-27'
name: Verithic
nav: Providers
network: true
overview: 'Verithic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Data API and Public API. Tagged areas include Company, Real Estate, Data Analytics, Spain, and Relocation.


  The Verithic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verithic''s developer surface includes documentation and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Verithic API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: verithic-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 11.0
    discoverability: 76.7
    operational_transparency: 14.3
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
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Verithic Domain Security
  slug: verithic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-municipios
  slug: verithic-com-list-municipios
  url: https://artifacts.apis.io/verithic-com/skills/verithic-com-list-municipios.md
slug: verithic-com
tags:
- Company
- Real Estate
- Data Analytics
- Spain
- Relocation
website: https://verithic.com/
---
