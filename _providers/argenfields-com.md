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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ArgenFields Agentic Access
  operation_count: 11
  slug: argenfields-com-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Emergencias API from ArgenFields, for emergencias.
  name: ArgenFields Emergencias API
  slug: argenfields-com-emergencias-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Eudr API from ArgenFields, for eudr.
  name: ArgenFields Eudr API
  slug: argenfields-com-eudr-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Eventos API from ArgenFields, for eventos.
  name: ArgenFields Eventos API
  slug: argenfields-com-eventos-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Historia API from ArgenFields, for historia.
  name: ArgenFields Historia API
  slug: argenfields-com-historia-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Normas API from ArgenFields, for normas.
  name: ArgenFields Normas API
  slug: argenfields-com-normas-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Noticias API from ArgenFields, for noticias.
  name: ArgenFields Noticias API
  slug: argenfields-com-noticias-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Precios API from ArgenFields, for precios.
  name: ArgenFields Precios API
  slug: argenfields-com-precios-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Suelo API from ArgenFields, for suelo.
  name: ArgenFields Suelo API
  slug: argenfields-com-suelo-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Tierra API from ArgenFields, for tierra.
  name: ArgenFields Tierra API
  slug: argenfields-com-tierra-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Valor API from ArgenFields, for valor.
  name: ArgenFields Valor API
  slug: argenfields-com-valor-api
- baseURL: https://www.argenfields.com/api/v1
  baseurl_source: declared
  description: The Zona API from ArgenFields, for zona.
  name: ArgenFields Zona API
  slug: argenfields-com-zona-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/argenfields-com/agentic-access/argenfields-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argenfields-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/argenfields-com/rate-limits/argenfields-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argenfields-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argenfields-com/plans/argenfields-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argenfields-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/rules/argenfields-com-rules.yml
  title: ''
  type: Spectral
  url: rules/argenfields-com-rules.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/json-ld/argenfields-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/argenfields-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/argenfields-com/vocabulary/argenfields-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/argenfields-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/argenfields-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/data-model/argenfields-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/argenfields-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/components/argenfields-com-components.yml
  title: ''
  type: Components
  url: components/argenfields-com-components.yml
- group: operate
  href: https://artifacts.apis.io/argenfields-com/changelog/argenfields-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/argenfields-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/conventions/argenfields-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/argenfields-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/lifecycle/argenfields-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/argenfields-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/errors/argenfields-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/argenfields-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/argenfields-com/conformance/argenfields-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/argenfields-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/argenfields-com/overlays/argenfields-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/argenfields-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/argenfields-com/llms/argenfields-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argenfields-com-llms.txt
- group: build
  href: https://artifacts.apis.io/argenfields-com/mcp/argenfields-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/argenfields-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/argenfields-com/mcp/argenfields-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/argenfields-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/argenfields-com/well-known/argenfields-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/argenfields-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/argenfields-com/hosts/argenfields-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/argenfields-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/argenfields-com/integrations/argenfields-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/argenfields-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/argenfields-com/vendors/argenfields-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/argenfields-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/argenfields-com/authentication/argenfields-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argenfields-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/argenfields-com/security/argenfields-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argenfields-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.argenfields.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.argenfields.com/en/desarrolladores
- group: docs
  title: ''
  type: Documentation
  url: https://www.argenfields.com/en/desarrolladores/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.argenfields.com/en/planes
- group: operate
  title: ''
  type: Support
  url: https://www.argenfields.com/en/ayuda
- group: company
  title: ''
  type: About
  url: https://www.argenfields.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.argenfields.com/en/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.argenfields.com/en/legal/privacidad
- group: other
  title: ''
  type: Email
  url: mailto:contact@argenfields.com
created: '2026-12-24'
description: ArgenFields is a farmland information site and data API covering Argentina, Brazil, Uruguay and the contiguous United States. For any parcel polygon or point it computes a technical report from official public sources (soil maps, terrain, climate, water, crop history by satellite, estimated land value and rent, legal restrictions), alongside farmland listings for sale and rent and per-country tools. Its developer API returns soil, estimated land value, crop history and EU Deforestation Regulation (EUDR) evidence for a plot, plus grain prices, land prices and district profiles, with Paraguay and Bolivia covered for soil, crop history and EUDR; access is included in the paid Plus and Pro plans, and a remote MCP server is documented.
image: https://www.argenfields.com/apple-icon
json_schemas:
- name: Cupo
  property_count: 2
  slug: argenfields-com-cupo
- name: Fuente
  property_count: 4
  slug: argenfields-com-fuente
- name: Pedido
  property_count: 0
  slug: argenfields-com-pedido
jsonld:
- class_count: 3
  name: Argenfields Com Context
  property_count: 7
  slug: argenfields-com-context
layout: provider
mcp_servers:
- description: 'Hosted remote MCP server run by ArgenFields. It exposes soil, land value, crop history and EUDR lookups for a field (point or polygon), plus grain prices, land prices, district profiles, agricultural '
  name: ArgenFields MCP server
  slug: argenfields-mcp-server
modified: '2026-12-24'
name: ArgenFields
nav: Providers
network: true
overview: 'ArgenFields publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Emergencias API, Eudr API, Eventos API, and 8 more. Tagged areas include Company, Agriculture, Farmland, Geospatial, and Soil Data.


  The ArgenFields catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArgenFields'' developer surface includes changelog, authentication, documentation, pricing, support, and 28 more developer resources.'
plans:
- name: ArgenFields Plans Pricing
  plan_count: 4
  slug: argenfields-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: ArgenFields Rate Limits
  slug: argenfields-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ArgenFields API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: argenfields-com-rules
score:
  band: developing
  composite: 51.2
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
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ArgenFields Authentication
  slug: argenfields-com-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: ArgenFields Domain Security
  slug: argenfields-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: argenfields-com-create-crop-record
  slug: argenfields-com-create-crop-record
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-create-crop-record.md
- name: district-profile
  slug: argenfields-com-district-profile
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-district-profile.md
- name: eudr-evidence
  slug: argenfields-com-eudr-evidence
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-eudr-evidence.md
- name: evaluate-field
  slug: argenfields-com-evaluate-field
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-evaluate-field.md
- name: farm-news-and-rules
  slug: argenfields-com-farm-news-and-rules
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-farm-news-and-rules.md
- name: market-snapshot
  slug: argenfields-com-market-snapshot
  url: https://artifacts.apis.io/argenfields-com/skills/argenfields-com-market-snapshot.md
slug: argenfields-com
tags:
- Company
- Agriculture
- Farmland
- Geospatial
- Soil Data
- Land Valuation
- EUDR
- Commodity Prices
- Latin America
- MCP
website: https://www.argenfields.com/en
---
