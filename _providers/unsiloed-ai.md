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
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Unsiloed AI Agentic Access
  operation_count: 24
  slug: unsiloed-ai-agentic-access
  summary_line: 24 operations · 12 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: 'Hosted remote MCP server at https://mcp.unsiloed.ai/mcp that gives Claude, Cursor and other MCP clients document parsing, classification and structured extraction tools, authorized with OAuth (scopes '
  name: Unsiloed AI MCP Server
  slug: unsiloed-ai-mcp-server
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: API key management endpoints
  name: Unsiloed AI Authentication API
  slug: unsiloed-ai-authentication-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Batch API from Unsiloed AI, for batch.
  name: Unsiloed AI Batch API
  slug: unsiloed-ai-batch-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Classify API from Unsiloed AI, for classify.
  name: Unsiloed AI Classify API
  slug: unsiloed-ai-classify-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Extract API from Unsiloed AI, for extract.
  name: Unsiloed AI Extract API
  slug: unsiloed-ai-extract-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: Endpoint for checking the health of the service.
  name: Unsiloed AI Health API
  slug: unsiloed-ai-health-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Jobs API from Unsiloed AI, for jobs.
  name: Unsiloed AI Jobs API
  slug: unsiloed-ai-jobs-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Org API from Unsiloed AI, for org.
  name: Unsiloed AI Org API
  slug: unsiloed-ai-org-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Parse API from Unsiloed AI, for parse.
  name: Unsiloed AI Parse API
  slug: unsiloed-ai-parse-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: Direct upload — no server buffering
  name: Unsiloed AI Parse v2 (Presigned Upload) API
  slug: unsiloed-ai-parse-v2-presigned-upload-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: Vision-API compatible endpoints for parsing - accepts multipart form data with Vision-API parameter names
  name: Unsiloed AI Parse (Vision-API Compatible) API
  slug: unsiloed-ai-parse-vision-api-compatible-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Pdf Editor API from Unsiloed AI, for pdf editor.
  name: Unsiloed AI Pdf Editor API
  slug: unsiloed-ai-pdf-editor-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Splitter API from Unsiloed AI, for splitter.
  name: Unsiloed AI Splitter API
  slug: unsiloed-ai-splitter-api
- baseURL: https://prod.visionapi.unsiloed.ai
  baseurl_source: declared
  description: The Suggest Schema API from Unsiloed AI, for suggest schema.
  name: Unsiloed AI Suggest Schema API
  slug: unsiloed-ai-suggest-schema-api
artifact_total: 34
asyncapis:
- description: ''
  name: Unsiloed Ai Webhooks
  slug: unsiloed-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/unsiloed-ai/agentic-access/unsiloed-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unsiloed-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/unsiloed-ai/rate-limits/unsiloed-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unsiloed-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unsiloed-ai/plans/unsiloed-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unsiloed-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/rules/unsiloed-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/unsiloed-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/json-ld/unsiloed-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unsiloed-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/vocabulary/unsiloed-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unsiloed-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unsiloed-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/asyncapi/unsiloed-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unsiloed-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/data-model/unsiloed-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unsiloed-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/conventions/unsiloed-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unsiloed-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unsiloed-ai/scopes/unsiloed-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unsiloed-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/lifecycle/unsiloed-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unsiloed-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/errors/unsiloed-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unsiloed-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unsiloed-ai/conformance/unsiloed-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unsiloed-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/unsiloed-ai/overlays/unsiloed-ai-document-processing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unsiloed-ai-document-processing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unsiloed-ai/llms/unsiloed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unsiloed-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/unsiloed-ai/a2a/unsiloed-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/unsiloed-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/unsiloed-ai/mcp/unsiloed-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/unsiloed-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unsiloed-ai/mcp/unsiloed-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unsiloed-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unsiloed-ai/well-known/unsiloed-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unsiloed-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unsiloed-ai/hosts/unsiloed-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unsiloed-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/unsiloed-ai/integrations/unsiloed-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unsiloed-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unsiloed-ai/vendors/unsiloed-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unsiloed-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/unsiloed-ai/packages/unsiloed-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/unsiloed-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/unsiloed-ai/packages/unsiloed-ai-packages.yml
  title: ''
  type: Packages
  url: packages/unsiloed-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/unsiloed-ai/authentication/unsiloed-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unsiloed-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unsiloed-ai/security/unsiloed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unsiloed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unsiloed.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.unsiloed.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.unsiloed.ai/docs/api-reference/parser/parse-document
- group: start
  title: ''
  type: GettingStarted
  url: https://www.unsiloed.ai/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unsiloed-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unsiloed.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unsiloed.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unsiloed.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.unsiloed.ai/login?tab=signup
- group: other
  title: ''
  type: Playground
  url: https://www.unsiloed.ai/playground
- group: company
  title: ''
  type: Blog
  url: https://www.unsiloed.ai/blog
- group: start
  title: ''
  type: Console
  url: https://app.unsiloed.ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.unsiloed.ai/privacy
created: '2026-12-24'
description: Unsiloed AI builds document-processing APIs that ingest multimodal unstructured data such as PDFs, PPT, DOCX, spreadsheets, tables, charts and images and convert it into structured Markdown and JSON for downstream LLMs and AI agents. Its asynchronous REST API at prod.visionapi.unsiloed.ai parses documents into ordered Markdown chunks with layout segments and bounding boxes, extracts typed fields against a JSON Schema with confidence scores and citations, classifies and splits mixed PDF packets, and delivers job status by Svix-signed webhooks. It also runs a hosted OAuth-protected MCP server. Backed by Y Combinator.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: CreateApiKeyRequest
  property_count: 3
  slug: unsiloed-ai-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 5
  slug: unsiloed-ai-create-api-key-response
- name: ExcelParseCreateRequest
  property_count: 12
  slug: unsiloed-ai-excel-parse-create-request
- name: ParseCreateRequest
  property_count: 20
  slug: unsiloed-ai-parse-create-request
- name: ParseCreateResponse
  property_count: 8
  slug: unsiloed-ai-parse-create-response
- name: ParseGetResponse
  property_count: 17
  slug: unsiloed-ai-parse-get-response
jsonld:
- class_count: 33
  name: Unsiloed Ai Context
  property_count: 122
  slug: unsiloed-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.unsiloed.ai requiring OAuth; 6 tools listed.
  name: Unsiloed AI MCP Server
  slug: unsiloed-ai-mcp-server
modified: '2026-12-24'
name: Unsiloed AI
nav: Providers
network: true
overview: 'Unsiloed AI publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Batch API, Classify API, and 11 more. Tagged areas include Company, Document Processing, Document AI, OCR, and PDF Parsing.


  The Unsiloed AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Unsiloed AI''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Unsiloed AI Plans Pricing
  plan_count: 3
  slug: unsiloed-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Unsiloed AI Rate Limits
  slug: unsiloed-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Unsiloed AI API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 7
  slug: unsiloed-ai-rules
scopes:
- name: Unsiloed AI Scopes
  scope_count: 4
  slug: unsiloed-ai-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 15.1
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 35.4
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Unsiloed AI Authentication
  slug: unsiloed-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Unsiloed AI Domain Security
  slug: unsiloed-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: unsiloed-ai-extract-fields
  slug: unsiloed-ai-extract-fields
  url: https://artifacts.apis.io/unsiloed-ai/skills/unsiloed-ai-extract-fields.md
- name: unsiloed-ai-parse-document
  slug: unsiloed-ai-parse-document
  url: https://artifacts.apis.io/unsiloed-ai/skills/unsiloed-ai-parse-document.md
- name: unsiloed-ai-split-packet
  slug: unsiloed-ai-split-packet
  url: https://artifacts.apis.io/unsiloed-ai/skills/unsiloed-ai-split-packet.md
- name: unsiloed
  slug: unsiloed-ai-unsiloed
  url: https://artifacts.apis.io/unsiloed-ai/skills/unsiloed-ai-unsiloed.md
slug: unsiloed-ai
tags:
- Company
- Document Processing
- Document AI
- OCR
- PDF Parsing
- Data Extraction
- Artificial Intelligence
- RAG
- MCP
website: https://www.unsiloed.ai/
---
