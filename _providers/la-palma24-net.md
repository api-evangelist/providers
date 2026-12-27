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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: La Palma 24 Agentic Access
  operation_count: 6
  slug: la-palma24-net-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://admin.la-palma24.net
  baseurl_source: declared
  description: Cálculo de precios
  name: La Palma 24 Precios API
  slug: la-palma24-net-precios-api
- baseURL: https://admin.la-palma24.net
  baseurl_source: declared
  description: Búsqueda y consulta de propiedades
  name: La Palma 24 Propiedades API
  slug: la-palma24-net-propiedades-api
- baseURL: https://admin.la-palma24.net
  baseurl_source: declared
  description: Municipios y barrios
  name: La Palma 24 Ubicaciones API
  slug: la-palma24-net-ubicaciones-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/la-palma24-net/capabilities/la-palma24-net-capability-edges.yml
  title: La Palma 24 Business Capability Map
  type: CapabilityMap
  url: capabilities/la-palma24-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/la-palma24-net/agentic-access/la-palma24-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/la-palma24-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/la-palma24-net/rules/la-palma24-net-rules.yml
  title: ''
  type: Spectral
  url: rules/la-palma24-net-rules.yml
- group: design
  href: https://artifacts.apis.io/la-palma24-net/json-ld/la-palma24-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/la-palma24-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/la-palma24-net/vocabulary/la-palma24-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/la-palma24-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/la-palma24-net/data-model/la-palma24-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/la-palma24-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/la-palma24-net/errors/la-palma24-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/la-palma24-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/la-palma24-net/conformance/la-palma24-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-palma24-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/la-palma24-net/llms/la-palma24-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-palma24-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/la-palma24-net/well-known/la-palma24-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/la-palma24-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/la-palma24-net/hosts/la-palma24-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/la-palma24-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/la-palma24-net/authentication/la-palma24-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/la-palma24-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/la-palma24-net/security/la-palma24-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-palma24-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://la-palma24.net/
created: '2026-11-14'
description: La Palma 24 operates a vacation rental platform offering a wide range of holiday homes, villas, apartments and finca properties on the island of La Palma, Spain. The site provides multilingual support (German, English, Spanish, Dutch) and allows users to search, book, and contact property owners directly. It emphasizes personal service, local knowledge, and a variety of accommodation types including pools, beachfront, and pet‑friendly options.
image: https://www.la-palma24.net/assets/images/metas/lapalma.jpg
jsonld:
- class_count: 13
  name: La Palma24 Net Context
  property_count: 25
  slug: la-palma24-net-context
layout: provider
modified: '2026-11-14'
name: La Palma 24
nav: Providers
network: true
overview: 'La Palma 24 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Precios API, Propiedades API, and Ubicaciones API. Tagged areas include Vacation Rentals, Travel, Spain, La Palma, and Hospitality.


  The La Palma 24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  La Palma 24''s developer surface includes authentication and 13 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: La Palma 24 API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: la-palma24-net-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 28.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/la-palma24-net/la-palma24-net-2026-12-08T223744.png
security:
- kind: authentication
  name: La Palma 24 Authentication
  slug: la-palma24-net-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: La Palma 24 Domain Security
  slug: la-palma24-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: la-palma24-net
tags:
- Vacation Rentals
- Travel
- Spain
- La Palma
- Hospitality
website: https://la-palma24.net/
---
