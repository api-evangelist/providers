---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OceanSphere Agentic Access
  operation_count: 4
  slug: oceansphere-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with no authentication exposing the same functions as the Agent Interface REST API -- service catalogue, equipment library search and details, and a two-step quotatio
  name: OceanSphere Agent MCP Server
  slug: agent-mcp
- description: 'Read-only remote MCP server over the OceanSphere Engines library of marine equipment models (engine room, deck, electrical, navigation, safety, cargo, HVAC): search models, fetch one model with values'
  name: OceanSphere Engines Equipment Library MCP Server
  slug: engines-mcp
- description: 'Read-only remote MCP server over the SpecCodex part register: resolve a manufacturer part number to its part name and source document, search parts by name, fetch one part with its source, licence and'
  name: OceanSphere Parts Part-Number Look-up MCP Server
  slug: parts-mcp
- description: Open machine-readable company cards and trade, service and country lists from the OceanSphere Network maritime company directory, published as JSON or markdown per company and per list, with a registe
  name: OceanSphere Network Directory Data
  slug: network-data
- baseURL: https://oceansphere.io/api/agent/v1
  baseurl_source: declared
  description: The Equipment API from OceanSphere, for equipment.
  name: OceanSphere Equipment API
  slug: oceansphere-io-equipment-api
- baseURL: https://oceansphere.io/api/agent/v1
  baseurl_source: declared
  description: The Quote Requests API from OceanSphere, for quote requests.
  name: OceanSphere Quote Requests API
  slug: oceansphere-io-quote-requests-api
- baseURL: https://oceansphere.io/api/agent/v1
  baseurl_source: declared
  description: The Services API from OceanSphere, for services.
  name: OceanSphere Services API
  slug: oceansphere-io-services-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/agentic-access/oceansphere-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oceansphere-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oceansphere-io/rate-limits/oceansphere-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oceansphere-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oceansphere-io/plans/oceansphere-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oceansphere-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/rules/oceansphere-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oceansphere-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/json-ld/oceansphere-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oceansphere-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/oceansphere-io/vocabulary/oceansphere-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oceansphere-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/data-model/oceansphere-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oceansphere-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/conventions/oceansphere-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oceansphere-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/errors/oceansphere-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oceansphere-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oceansphere-io/conformance/oceansphere-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oceansphere-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/llms/oceansphere-io-parts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceansphere-io-parts-llms.txt
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/llms/oceansphere-io-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceansphere-io-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/llms/oceansphere-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceansphere-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/llms/oceansphere-io-engines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceansphere-io-engines-llms.txt
- group: build
  href: https://artifacts.apis.io/oceansphere-io/mcp/oceansphere-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oceansphere-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oceansphere-io/well-known/oceansphere-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oceansphere-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oceansphere-io/hosts/oceansphere-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oceansphere-io-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://oceansphere.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/oceansphere-io/security/oceansphere-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oceansphere-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oceansphere.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://oceansphere.io/billing/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oceansphere.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oceansphere.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://api.oceansphere.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://api.oceansphere.io/konto/anmelden?weiter=/auth/login
- group: company
  title: ''
  type: Newsroom
  url: https://network.oceansphere.io/news
- group: company
  title: ''
  type: About
  url: https://oceansphere.io/about
- group: other
  title: ''
  type: X-Imprint
  url: https://oceansphere.io/imprint
- group: other
  title: ''
  type: X-AIAgentManifest
  url: https://oceansphere.io/.well-known/ai-agent.json
- group: operate
  title: ''
  type: Contact
  url: https://oceansphere.io/service#request
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oceansphere.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://oceansphere.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://oceansphere.io/privacy
created: '2026-12-25'
description: 'OceanSphere (OceanSphere Service Sp. z o.o., Warsaw, Poland) organises technical solutions for shipping and industry with partner companies -- spare parts sourcing, steel repair and welding, thermal spraying, machining, engine overhauls, machinery service and technical surveys -- and builds its own maritime software and data products: the OceanSphere Engines marine equipment library, the OceanSphere Parts part-number register, the OceanSphere Network maritime company directory, and the Field and Work service tools. It publishes an anonymous agent interface: a REST API described by OpenAPI 3.1 and three remote Streamable HTTP MCP servers for services, equipment-library and part-number look-up, plus open machine-readable directory data.'
image: https://oceansphere.io/static/img/og-oceansphere-3.png
json_schemas:
- name: EquipmentDetails
  property_count: 10
  slug: oceansphere-io-equipment-details
- name: QuoteRequest
  property_count: 15
  slug: oceansphere-io-quote-request
- name: QuoteResponse
  property_count: 5
  slug: oceansphere-io-quote-response
- name: SearchResult
  property_count: 6
  slug: oceansphere-io-search-result
- name: ServiceList
  property_count: 7
  slug: oceansphere-io-service-list
jsonld:
- class_count: 6
  name: Oceansphere Io Context
  property_count: 39
  slug: oceansphere-io-context
layout: provider
mcp_servers:
- description: ''
  name: OceanSphere MCP Server
  slug: mcp
- description: ''
  name: OceanSphere MCP Server
  slug: mcp-2
- description: ''
  name: OceanSphere MCP Server
  slug: mcp-3
modified: '2026-12-25'
name: OceanSphere
nav: Providers
network: true
overview: 'OceanSphere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Equipment API, Quote Requests API, Services API, and 4 more. Tagged areas include Company, Maritime, Shipping, Spare Parts, and Marine Equipment.


  The OceanSphere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OceanSphere''s developer surface includes API reference, pricing, signup flow, and 31 more developer resources.'
plans:
- name: OceanSphere Plans Pricing
  plan_count: 6
  slug: oceansphere-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: OceanSphere Rate Limits
  slug: oceansphere-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: OceanSphere API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: oceansphere-io-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 18.0
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OceanSphere Domain Security
  slug: oceansphere-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: look-up-marine-equipment
  slug: oceansphere-io-look-up-marine-equipment
  url: https://artifacts.apis.io/oceansphere-io/skills/oceansphere-io-look-up-marine-equipment.md
- name: request-a-quote
  slug: oceansphere-io-request-a-quote
  url: https://artifacts.apis.io/oceansphere-io/skills/oceansphere-io-request-a-quote.md
slug: oceansphere-io
tags:
- Company
- Maritime
- Shipping
- Spare Parts
- Marine Equipment
- MCP
- Open Data
website: https://oceansphere.io/
---
