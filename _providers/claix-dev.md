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
    agent_card: conformant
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Claix Agentic Access
  operation_count: 42
  slug: claix-dev-agentic-access
  summary_line: 42 operations · 38 acting
api_count: 1
apis:
- description: Hosted, remote Model Context Protocol server at https://www.claix.dev/mcp exposing Claix Guard (claix.guard.check) and Claix Retrieve (claix.retrieve.ask) plus claix.routes.* and claix.agents.* manage
  name: Claix MCP Server
  slug: claix-mcp-server
- description: Native Agent-to-Agent JSON-RPC agent at https://www.claix.dev/a2a exposing Claix Guard SQL checks and Claix Retrieve answers, with a public agent card on the provider domain; same API key as REST.
  name: Claix A2A Agent
  slug: claix-a2a-agent
- baseURL: https://www.claix.dev
  baseurl_source: declared
  description: Create, edit and pause Retrieve agents (response mode, call limits, scope).
  name: Claix Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create a Retrieve agent
    question: How do I build a Retrieve agent that answers questions over my routes?
  - id: editAgent
    intent: Update a Retrieve agent
    question: Can I change the prompt or routes of an existing Retrieve agent?
  - id: pauseAgent
    intent: Pause or reactivate a Retrieve agent
    question: How do I pause a Retrieve agent so it stops answering questions?
  phrasing_ops: 3
  slug: claix-dev-agents-api
- baseURL: https://www.claix.dev
  baseurl_source: declared
  description: 'Claix Guard, the SQL firewall for AI agents: check a proposed SQL write with POST https://www.claix.dev/check-sql and receive allowed, needs_approval and verdict (allow | deny | needs_approval) with r'
  name: Claix Guards API
  phrasing_intents:
  - id: checkSql
    intent: Check a SQL write against guard permissions
    question: Is a proposed SQL write allowed by my active guards?
  phrasing_ops: 1
  slug: claix-dev-guards-api
- baseURL: https://www.claix.dev
  baseurl_source: declared
  description: 'Ask a Claix Retrieve agent. URL: POST /retrieve/{agent_name}.'
  name: Claix Retrieve API
  phrasing_intents:
  - id: retrieveAgent
    intent: Ask a Retrieve agent by slug
    question: How do I ask a Retrieve agent its questions?
  phrasing_ops: 1
  slug: claix-dev-retrieve-api
- baseURL: https://www.claix.dev
  baseurl_source: declared
  description: CRUD for Retrieve routes (tables/columns + rules, or fixed SELECT).
  name: Claix Routes API
  phrasing_intents:
  - id: createRoute
    intent: Create a Retrieve route
    question: How do I add a new Retrieve route that generates SQL from natural-language rules?
  - id: editRoute
    intent: Update a Retrieve route
    question: How do I change the SQL rules or description of an existing Retrieve route?
  - id: deleteRoute
    intent: Delete a Retrieve route
    question: How do I remove a Retrieve route I no longer need?
  phrasing_ops: 3
  slug: claix-dev-routes-api
artifact_total: 66
asyncapis:
- description: ''
  name: Claix Dev Webhooks
  slug: claix-dev-webhooks
common:
- group: design
  href: https://artifacts.apis.io/claix-dev/data-model/claix-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/claix-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/conventions/claix-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/claix-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/claix-dev/authentication/claix-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/claix-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/errors/claix-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/claix-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/claix-dev/agentic-access/claix-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/claix-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/finops/claix-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/claix-dev-finops.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/rules/claix-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/claix-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/json-ld/claix-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/claix-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/claix-dev/vocabulary/claix-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/claix-dev-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/hosts/claix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/claix-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/integrations/claix-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/claix-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/vendors/claix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/claix-dev-vendors.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/capabilities/claix-dev-capability-edges.yml
  title: Claix Business Capability Map
  type: CapabilityMap
  url: capabilities/claix-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/plans/claix-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/claix-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/claix-dev/rate-limits/claix-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/claix-dev-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/overlays/claix-dev-servers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/claix-dev-servers-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/claix-dev/security/claix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.claix.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.claix.dev/documentation/check-sql
- group: docs
  title: ''
  type: APIReference
  url: https://www.claix.dev/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.claix.dev/documentation/sdks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.claix.dev/dashboard
- group: start
  title: ''
  type: SignUp
  url: https://www.claix.dev/register
- group: start
  title: ''
  type: Login
  url: https://www.claix.dev/login
- group: company
  title: ''
  type: Blog
  url: https://www.claix.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.claix.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.claix.dev/privacy
- group: agent
  href: https://artifacts.apis.io/claix-dev/llms/claix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claix-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/claix-dev/well-known/claix-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/claix-dev-well-known.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/packages/claix-dev-packages.yml
  title: ''
  type: Packages
  url: packages/claix-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/claix-dev/packages/claix-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/claix-dev-packages.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/conformance/claix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/claix-dev-conformance.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/lifecycle/claix-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/claix-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/claix-dev/components/claix-dev-components.yml
  title: ''
  type: Components
  url: components/claix-dev-components.yml
- group: agent
  href: https://artifacts.apis.io/claix-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/regulatory/claix-dev-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/claix-dev-regulatory-posture.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.claix.dev/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.claix.dev/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.claix.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/claix-dev/terms/claix-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claix-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/privacy/claix-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claix-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claix-dev/eligibility/claix-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claix-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/claix-dev/ai-preferences/claix-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/claix-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/claix-dev/data-license/claix-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claix-dev-data-license.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.claix.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/claix-dev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/claix-dev/claix-core
created: '2026-09-19'
description: Claix is an open-source SQL firewall and rollback layer for AI agents that sits between a SQL database (PostgreSQL, MySQL, MariaDB, SQL Server, SQLite) and the agents that use it. Claix Guard checks every proposed write before it runs and returns a deterministic allow, deny or needs_approval verdict (REST POST https://www.claix.dev/check-sql, MCP tool claix.guard.check, or A2A) without ever executing the statement; Guard Rollback captures a read-only pre-image and emits a transactional .sql restore script when a write is allowed; Claix Retrieve returns typed answers from allowlisted tables and columns (POST /retrieve/{agent_name}). Every decision is traced. Claix Core is the open-source, self-hosted edition (Apache-2.0, github.com/claix-dev/claix-core); Claix Cloud is the hosted service with Free, Basic, Teams, Scale and Enterprise plans priced in euros. Based in Madrid.
finops:
- has_sources: true
  method: derived
  name: Claix Finops
  primary_unit: ''
  service_category: ''
  slug: claix-dev-finops
  template: true
image: https://www.claix.dev/claix-logo.png
json_schemas:
- name: AddSpaceRequest
  property_count: 2
  slug: claix-dev-add-space-request
- name: AddSpaceSuccessResponse
  property_count: 7
  slug: claix-dev-add-space-success-response
- name: AgentRequest
  property_count: 9
  slug: claix-dev-agent-request
- name: AgentSuccessResponse
  property_count: 2
  slug: claix-dev-agent-success-response
- name: AudioJsonRequest
  property_count: 3
  slug: claix-dev-audio-json-request
- name: AudioJsonSuccessResponse
  property_count: 5
  slug: claix-dev-audio-json-success-response
- name: CheckSqlRequest
  property_count: 3
  slug: claix-dev-check-sql-request
- name: CheckSqlSuccessResponse
  property_count: 13
  slug: claix-dev-check-sql-success-response
- name: CreateSchemaRequest
  property_count: 9
  slug: claix-dev-create-schema-request
- name: CreateSchemaResponse
  property_count: 2
  slug: claix-dev-create-schema-response
- name: CreateSpaceSuccessResponse
  property_count: 2
  slug: claix-dev-create-space-success-response
- name: DeleteSchemaRequest
  property_count: 1
  slug: claix-dev-delete-schema-request
- name: DeleteSchemaResponse
  property_count: 3
  slug: claix-dev-delete-schema-response
- name: DocJsonRequest
  property_count: 3
  slug: claix-dev-doc-json-request
- name: DocJsonSuccessResponse
  property_count: 5
  slug: claix-dev-doc-json-success-response
- name: ExcelJsonRequest
  property_count: 3
  slug: claix-dev-excel-json-request
- name: ExcelJsonSuccessResponse
  property_count: 6
  slug: claix-dev-excel-json-success-response
- name: GetDocumentSuccessResponse
  property_count: 6
  slug: claix-dev-get-document-success-response
- name: ImgJsonRequest
  property_count: 3
  slug: claix-dev-img-json-request
- name: ImgJsonSuccessResponse
  property_count: 5
  slug: claix-dev-img-json-success-response
- name: JsonExcelArrayRequest
  property_count: 0
  slug: claix-dev-json-excel-array-request
- name: JsonExcelEnvelopeRequest
  property_count: 3
  slug: claix-dev-json-excel-envelope-request
- name: JsonExcelMultipartRequest
  property_count: 2
  slug: claix-dev-json-excel-multipart-request
- name: JsonExcelSingleObjectRequest
  property_count: 0
  slug: claix-dev-json-excel-single-object-request
- name: MarkdownContentRequest
  property_count: 2
  slug: claix-dev-markdown-content-request
- name: MarkdownFileRequest
  property_count: 2
  slug: claix-dev-markdown-file-request
- name: MarkdownSuccessResponse
  property_count: 5
  slug: claix-dev-markdown-success-response
- name: MultiDocumentRequest
  property_count: 5
  slug: claix-dev-multi-document-request
- name: MultiDocumentSuccessResponse
  property_count: 4
  slug: claix-dev-multi-document-success-response
- name: PdfJsonRequest
  property_count: 3
  slug: claix-dev-pdf-json-request
- name: PdfJsonSuccessResponse
  property_count: 5
  slug: claix-dev-pdf-json-success-response
- name: RemoveDocumentFromSpaceSuccessResponse
  property_count: 7
  slug: claix-dev-remove-document-from-space-success-response
- name: ReplaceDocumentSuccessResponse
  property_count: 8
  slug: claix-dev-replace-document-success-response
- name: RetrieveRequest
  property_count: 1
  slug: claix-dev-retrieve-request
- name: RetrieveSuccessResponse
  property_count: 3
  slug: claix-dev-retrieve-success-response
- name: RouteRequest
  property_count: 8
  slug: claix-dev-route-request
- name: RouteSuccessResponse
  property_count: 3
  slug: claix-dev-route-success-response
- name: SchemasListResponse
  property_count: 3
  slug: claix-dev-schemas-list-response
- name: SpaceContextRequest
  property_count: 1
  slug: claix-dev-space-context-request
- name: SpaceContextSuccessResponse
  property_count: 3
  slug: claix-dev-space-context-success-response
- name: TxtJsonRequest
  property_count: 3
  slug: claix-dev-txt-json-request
- name: WindowContextRequest
  property_count: 1
  slug: claix-dev-window-context-request
- name: WindowContextSuccessResponse
  property_count: 3
  slug: claix-dev-window-context-success-response
jsonld:
- class_count: 57
  name: Claix Dev Context
  property_count: 90
  slug: claix-dev-context
layout: provider
mcp_servers:
- description: Claix ships a hosted, remote MCP server at https://www.claix.dev/mcp exposing Claix Guard (claix.guard.check, the SQL firewall verdict) and Claix Retrieve (claix.retrieve.ask) plus route and agent man
  name: Claix MCP Server
  slug: claix
modified: '2026-12-16'
name: Claix
nav: Providers
network: true
overview: 'Claix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Guards API, Retrieve API, and 3 more. Tagged areas include SQL, Database Security, AI Agents, Guardrails, and Rollback.


  The Claix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Claix''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Claix Plans Pricing
  plan_count: 5
  slug: claix-dev-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Claix Rate Limits
  slug: claix-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Claix API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: claix-dev-rules
score:
  band: strong
  composite: 64.0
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
    base: 62.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.97
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 59.9
    discoverability: 81.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/claix-dev/claix-dev-2026-10-11T103026.png
security:
- kind: authentication
  name: Claix Authentication
  slug: claix-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Claix Domain Security
  slug: claix-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: Extract with Agent mode reasoning
  slug: claix-dev-agent-mode-extraction
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-agent-mode-extraction.md
- name: persist-a-document-and-ask-it-questions
  slug: claix-dev-ask-a-persisted-document
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-ask-a-persisted-document.md
- name: create-a-schema-and-extract-a-document
  slug: claix-dev-create-schema-and-extract
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-create-schema-and-extract.md
- name: export-json-records-to-an-excel-file
  slug: claix-dev-export-json-to-excel
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-export-json-to-excel.md
- name: claix-dev-guard-check-sql
  slug: claix-dev-guard-check-sql
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-guard-check-sql.md
- name: group-documents-in-a-knowledge-space-and-query-them-together
  slug: claix-dev-knowledge-space-qa
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-knowledge-space-qa.md
- name: claix-dev-retrieve-ask-agent
  slug: claix-dev-retrieve-ask-agent
  url: https://artifacts.apis.io/claix-dev/skills/claix-dev-retrieve-ask-agent.md
slug: claix-dev
tags:
- SQL
- Database Security
- AI Agents
- Guardrails
- Rollback
- Data Retrieval
- MCP
- A2A
- Open Source
- Spain
- Company
website: https://www.claix.dev/
---
