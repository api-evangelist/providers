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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Lochless Agentic Access
  operation_count: 17
  slug: lochless-io-agentic-access
  summary_line: 17 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Ask API from Lochless — 1 operation(s) for ask.
  name: Lochless Ask API
  slug: lochless-io-ask-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Context API from Lochless — 1 operation(s) for context.
  name: Lochless Context API
  slug: lochless-io-context-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Dashboards API from Lochless — 4 operation(s) for dashboards.
  name: Lochless Dashboards API
  slug: lochless-io-dashboards-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Docs API from Lochless — 1 operation(s) for docs.
  name: Lochless Docs API
  slug: lochless-io-docs-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Ingest API from Lochless — 1 operation(s) for ingest.
  name: Lochless Ingest API
  slug: lochless-io-ingest-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Recorder API from Lochless — 2 operation(s) for recorder.
  name: Lochless Recorder API
  slug: lochless-io-recorder-api
- baseURL: https://api.lochless.io/v1
  baseurl_source: declared
  description: The Widgets API from Lochless — 1 operation(s) for widgets.
  name: Lochless Widgets API
  slug: lochless-io-widgets-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/lochless-io/capabilities/lochless-io-capability-edges.yml
  title: Lochless Business Capability Map
  type: CapabilityMap
  url: capabilities/lochless-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lochless-io/agentic-access/lochless-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lochless-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/rules/lochless-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lochless-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/json-ld/lochless-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lochless-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lochless-io/vocabulary/lochless-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lochless-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/data-model/lochless-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lochless-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/conventions/lochless-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lochless-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/conventions/lochless-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lochless-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lochless-io/authentication/lochless-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lochless-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/errors/lochless-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lochless-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lochless-io/conformance/lochless-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lochless-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lochless-io/llms/lochless-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lochless-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lochless-io/mcp/lochless-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lochless-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lochless-io/well-known/lochless-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lochless-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lochless-io/hosts/lochless-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lochless-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lochless-io/vendors/lochless-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lochless-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://console.lochless.io/login
- group: auth
  href: https://artifacts.apis.io/lochless-io/security/lochless-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lochless-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lochless.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lochless.io/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.lochless.io/v1/
- group: start
  title: ''
  type: GettingStarted
  url: https://lochless.io/docs.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lochless.io/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lochless.io/terms.html
created: '2026-11-17'
description: Lochless provides a Retrieval-Augmented Generation (RAG) platform that ingests documents, indexes them, and enables LLMs to answer queries with citations from the original texts. Users can upload various data types such as tickets, transcripts, and logs, and then run three simple API calls – ingest, context, and ask – to retrieve relevant information and get concise answers. The service offers a free $5 credit, pay‑per‑use pricing, and no need for a vector database, making it accessible for teams to quickly add AI‑powered search to their workflows without managing infrastructure.
image: https://lochless.io/og.png
json_schemas:
- name: Dashboard
  property_count: 3
  slug: lochless-io-dashboard
- name: IngestDocument
  property_count: 4
  slug: lochless-io-ingest-document
- name: Widget
  property_count: 5
  slug: lochless-io-widget
jsonld:
- class_count: 4
  name: Lochless Io Context
  property_count: 13
  slug: lochless-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lochless.io.
  name: Lochless MCP Server
  slug: lochless-io-mcp-yml
modified: '2026-11-17'
name: Lochless
nav: Providers
network: true
overview: 'Lochless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ask API, Context API, Dashboards API, and 4 more. Tagged areas include Company, RAG, Artificial Intelligence, Search, and Documentation.


  The Lochless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lochless'' developer surface includes authentication, documentation, API reference, getting-started guide, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Lochless API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 2
  slug: lochless-io-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 65.8
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lochless-io/lochless-io-2026-12-08T225133.png
security:
- kind: authentication
  name: Lochless Authentication
  slug: lochless-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lochless Domain Security
  slug: lochless-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lochless-io
tags:
- Company
- RAG
- Artificial Intelligence
- Search
- Documentation
website: https://lochless.io/
---
