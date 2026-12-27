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
  band: agent-aware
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: ivive.app Agentic Access
  operation_count: 36
  slug: ivive-app-agentic-access
  summary_line: 36 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The auth API from ivive.app — 5 operation(s) for auth.
  name: ivive.app Auth API
  slug: ivive-app-auth-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The correction-equations API from ivive.app — 3 operation(s) for correction-equations.
  name: ivive.app Correction Equations API
  slug: ivive-app-correction-equations-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The health API from ivive.app — 1 operation(s) for health.
  name: ivive.app Health API
  slug: ivive-app-health-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The ivivc API from ivive.app — 6 operation(s) for ivivc.
  name: ivive.app Ivivc API
  slug: ivive-app-ivivc-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The ivive API from ivive.app — 4 operation(s) for ivive.
  name: ivive.app Ivive API
  slug: ivive-app-ivive-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The library API from ivive.app — 2 operation(s) for library.
  name: ivive.app Library API
  slug: ivive-app-library-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The molecule API from ivive.app — 2 operation(s) for molecule.
  name: ivive.app Molecule API
  slug: ivive-app-molecule-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The pk API from ivive.app — 1 operation(s) for pk.
  name: ivive.app Pk API
  slug: ivive-app-pk-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The prediction API from ivive.app — 5 operation(s) for prediction.
  name: ivive.app Prediction API
  slug: ivive-app-prediction-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The reference-compounds API from ivive.app — 1 operation(s) for reference-compounds.
  name: ivive.app Reference Compounds API
  slug: ivive-app-reference-compounds-api
- baseURL: https://api.ivive.app
  baseurl_source: declared
  description: The scaling API from ivive.app — 1 operation(s) for scaling.
  name: ivive.app Scaling API
  slug: ivive-app-scaling-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/ivive-app/capabilities/ivive-app-capability-edges.yml
  title: ivive.app Business Capability Map
  type: CapabilityMap
  url: capabilities/ivive-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ivive-app/agentic-access/ivive-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ivive-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ivive-app/rules/ivive-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ivive-app-rules.yml
- group: design
  href: https://artifacts.apis.io/ivive-app/json-ld/ivive-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ivive-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/ivive-app/vocabulary/ivive-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ivive-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ivive-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ivive-app/data-model/ivive-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ivive-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ivive-app/authentication/ivive-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ivive-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/ivive-app/errors/ivive-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ivive-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ivive-app/conformance/ivive-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ivive-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ivive-app/llms/ivive-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ivive-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ivive-app/mcp/ivive-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ivive-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/ivive-app/hosts/ivive-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ivive-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ivive-app/security/ivive-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivive-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ivive.app/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ivive.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ivive.app/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ivive.app/#how
- group: operate
  title: ''
  type: Support
  url: mailto:hello@ivive.app?subject=ivive%20feedback
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ivive.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ivive.app/privacy
created: '2026-11-12'
description: IVIVE.app provides a free in‑vitro to hepatic clearance calculator for drug discovery, offering batch calculations, species scaling, structure‑based predictions, and an MCP server for LLM integration. It features a web UI, REST API, and open‑source tools for scientists to predict clearance without an account.
image: https://ivive.app/og.png
json_schemas:
- name: CLhepRequest
  property_count: 9
  slug: ivive-app-clhep-request
- name: CLhepResponse
  property_count: 14
  slug: ivive-app-clhep-response
- name: FitResponse
  property_count: 22
  slug: ivive-app-fit-response
- name: ModelDetail
  property_count: 22
  slug: ivive-app-model-detail
- name: PredictionResponse
  property_count: 8
  slug: ivive-app-prediction-response
- name: SensitivityRequest
  property_count: 12
  slug: ivive-app-sensitivity-request
jsonld:
- class_count: 92
  name: Ivive App Context
  property_count: 204
  slug: ivive-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ivive.app.
  name: ivive.app MCP Server
  slug: ivive-app-mcp-yml
modified: '2026-11-12'
name: ivive.app
nav: Providers
network: true
overview: 'ivive.app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Correction Equations API, Health API, and 8 more. Tagged areas include Company, IVIVE, Drug Discovery, Hepatic Clearance, and Open Source.


  The ivive.app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ivive.app''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ivive.app API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 6
  slug: ivive-app-rules
scopes:
- name: ivive.app Scopes
  scope_count: 0
  slug: ivive-app-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 40.1
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ivive-app/ivive-app-2026-12-08T221449.png
security:
- kind: authentication
  name: ivive.app Authentication
  slug: ivive-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ivive.app Domain Security
  slug: ivive-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: ivive-app-ivivc-fit-and-predict
  slug: ivive-app-ivivc-fit-and-predict
  url: https://artifacts.apis.io/ivive-app/skills/ivive-app-ivivc-fit-and-predict.md
- name: ivive-app-library-prepare-and-analogues
  slug: ivive-app-library-prepare-and-analogues
  url: https://artifacts.apis.io/ivive-app/skills/ivive-app-library-prepare-and-analogues.md
slug: ivive-app
tags:
- Company
- IVIVE
- Drug Discovery
- Hepatic Clearance
- Open Source
website: https://ivive.app/
---
