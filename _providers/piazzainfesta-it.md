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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Piazza in Festa Agentic Access
  operation_count: 6
  slug: piazzainfesta-it-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.piazzainfesta.it
  baseurl_source: declared
  description: The Categorie API from Piazza in Festa — 1 operation(s) for categorie.
  name: Piazza in Festa Categorie API
  slug: piazzainfesta-it-categorie-api
- baseURL: https://api.piazzainfesta.it
  baseurl_source: declared
  description: The Comuni API from Piazza in Festa — 1 operation(s) for comuni.
  name: Piazza in Festa Comuni API
  slug: piazzainfesta-it-comuni-api
- baseURL: https://api.piazzainfesta.it
  baseurl_source: declared
  description: The Eventi API from Piazza in Festa — 3 operation(s) for eventi.
  name: Piazza in Festa Eventi API
  slug: piazzainfesta-it-eventi-api
- baseURL: https://api.piazzainfesta.it
  baseurl_source: declared
  description: The Regioni API from Piazza in Festa — 1 operation(s) for regioni.
  name: Piazza in Festa Regioni API
  slug: piazzainfesta-it-regioni-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/piazzainfesta-it/agentic-access/piazzainfesta-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piazzainfesta-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/rules/piazzainfesta-it-rules.yml
  title: ''
  type: Spectral
  url: rules/piazzainfesta-it-rules.yml
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/json-ld/piazzainfesta-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/piazzainfesta-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/vocabulary/piazzainfesta-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/piazzainfesta-it-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/data-model/piazzainfesta-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/piazzainfesta-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/errors/piazzainfesta-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piazzainfesta-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piazzainfesta-it/conformance/piazzainfesta-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piazzainfesta-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/piazzainfesta-it/llms/piazzainfesta-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piazzainfesta-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/piazzainfesta-it/mcp/piazzainfesta-it-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/piazzainfesta-it-mcp.yml
- group: other
  href: https://artifacts.apis.io/piazzainfesta-it/hosts/piazzainfesta-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/piazzainfesta-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/piazzainfesta-it/vendors/piazzainfesta-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/piazzainfesta-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/piazzainfesta-it/authentication/piazzainfesta-it-authentication.yml
  title: ''
  type: Authentication
  url: authentication/piazzainfesta-it-authentication.yml
- group: auth
  href: https://artifacts.apis.io/piazzainfesta-it/security/piazzainfesta-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piazzainfesta-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piazzainfesta.it/
- group: docs
  title: ''
  type: APIReference
  url: https://api.piazzainfesta.it/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://piazzainfesta.it/chi-siamo
- group: operate
  title: ''
  type: Support
  url: https://piazzainfesta.it/contatti
- group: company
  title: ''
  type: Blog
  url: https://piazzainfesta.it/articoli
- group: commercial
  title: ''
  type: Pricing
  url: https://piazzainfesta.it/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://piazzainfesta.it/termini-e-condizioni
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piazzainfesta.it/privacy-policy
created: '2026-11-20'
description: Piazza in Festa is an Italian platform that aggregates local festivals, fairs, concerts, and community events from municipal records across all regions of Italy. It collects official acts, ordinances, and public notices, cleans and geolocates the data, and presents it on an interactive map for free public use. The service aims to make cultural events discoverable without requiring accounts or apps, supporting citizens, tourists, and organizers.
json_schemas:
- name: Comune
  property_count: 7
  slug: piazzainfesta-it-comune
- name: Evento
  property_count: 30
  slug: piazzainfesta-it-evento
jsonld:
- class_count: 2
  name: Piazzainfesta It Context
  property_count: 31
  slug: piazzainfesta-it-context
layout: provider
mcp_servers:
- description: Remote MCP server at piazzainfesta.it.
  name: Piazza in Festa MCP Server
  slug: piazzainfesta-it-mcp-yml
modified: '2026-11-20'
name: Piazza in Festa
nav: Providers
network: true
overview: 'Piazza in Festa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Categorie API, Comuni API, Eventi API, and 1 more. Tagged areas include Italian, Event, Mapping, Open Data, and Community.


  The Piazza in Festa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Piazza in Festa''s developer surface includes authentication, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Piazza in Festa API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: piazzainfesta-it-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 39.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 37.2
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Piazza in Festa Authentication
  slug: piazzainfesta-it-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Piazza in Festa Domain Security
  slug: piazzainfesta-it-domain-security
  summary_line: TLSv1.3 · DMARC
slug: piazzainfesta-it
tags:
- Italian
- Event
- Mapping
- Open Data
- Community
website: https://piazzainfesta.it/
---
