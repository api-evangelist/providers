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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Propecto Agentic Access
  operation_count: 23
  slug: propecto-eu-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Aides API from Propecto — 1 operation(s) for aides.
  name: Propecto Aides API
  slug: propecto-eu-aides-api
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Documents API from Propecto — 4 operation(s) for documents.
  name: Propecto Documents API
  slug: propecto-eu-documents-api
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Marchés publics API from Propecto — 3 operation(s) for marchés publics.
  name: Propecto Marchés publics API
  slug: propecto-eu-march-s-publics-api
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Marques API from Propecto — 1 operation(s) for marques.
  name: Propecto Marques API
  slug: propecto-eu-marques-api
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Service API from Propecto — 5 operation(s) for service.
  name: Propecto Service API
  slug: propecto-eu-service-api
- baseURL: https://api.propecto.eu/v1
  baseurl_source: declared
  description: The Sociétés API from Propecto — 10 operation(s) for sociétés.
  name: Propecto Sociétés API
  slug: propecto-eu-soci-t-s-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/propecto-eu/capabilities/propecto-eu-capability-edges.yml
  title: Propecto Business Capability Map
  type: CapabilityMap
  url: capabilities/propecto-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propecto-eu/agentic-access/propecto-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propecto-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/propecto-eu/rules/propecto-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/propecto-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/propecto-eu/json-ld/propecto-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propecto-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/propecto-eu/vocabulary/propecto-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propecto-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propecto-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propecto-eu/data-model/propecto-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propecto-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/propecto-eu/errors/propecto-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propecto-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propecto-eu/conformance/propecto-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propecto-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propecto-eu/llms/propecto-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propecto-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/propecto-eu/mcp/propecto-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propecto-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/propecto-eu/hosts/propecto-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propecto-eu-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propecto.eu/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propecto.eu/confidentialite
- group: company
  title: ''
  type: Blog
  url: https://www.propecto.eu/blog
- group: auth
  href: https://artifacts.apis.io/propecto-eu/authentication/propecto-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propecto-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propecto-eu/security/propecto-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propecto-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.propecto.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://api.propecto.eu/v1
created: '2026-11-21'
description: Propecto is a French B2B and B2C business intelligence platform offering a comprehensive directory of companies, public market data, grants, certifications, and analytics. It provides tools for market analysis, barometer comparisons, trend tracking, and premium subscription plans for detailed company profiles, financial insights, and export data. The service aggregates public records, legal notices, trademarks, and subsidies, delivering a 360° view of enterprises across sectors in France.
image: https://www.propecto.eu/og-propecto.png
json_schemas:
- name: AnalyseSociete
  property_count: 10
  slug: propecto-eu-analyse-societe
- name: BadgesSociete
  property_count: 10
  slug: propecto-eu-badges-societe
- name: Dirigeant
  property_count: 9
  slug: propecto-eu-dirigeant
- name: DocumentDetail
  property_count: 25
  slug: propecto-eu-document-detail
- name: Lot
  property_count: 2
  slug: propecto-eu-lot
- name: SocieteResume
  property_count: 21
  slug: propecto-eu-societe-resume
jsonld:
- class_count: 31
  name: Propecto Eu Context
  property_count: 135
  slug: propecto-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.propecto.eu.
  name: Propecto MCP Server
  slug: propecto-eu-mcp-yml
modified: '2026-11-21'
name: Propecto
nav: Providers
network: true
overview: 'Propecto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Aides API, Documents API, Marchés publics API, and 3 more. Tagged areas include Business Intelligence, Directory, Market Data, French, and B2B.


  The Propecto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Propecto''s developer surface includes engineering blog, authentication, API reference, and 16 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Propecto API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: propecto-eu-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Propecto Authentication
  slug: propecto-eu-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Propecto Domain Security
  slug: propecto-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: propecto-eu-get-societe-details
  slug: propecto-eu-get-societe-details
  url: https://artifacts.apis.io/propecto-eu/skills/propecto-eu-get-societe-details.md
slug: propecto-eu
tags:
- Business Intelligence
- Directory
- Market Data
- French
- B2B
website: https://www.propecto.eu/
---
