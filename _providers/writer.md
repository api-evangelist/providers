---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Writer Agentic Access
  operation_count: 30
  slug: writer-agentic-access
  summary_line: 30 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The File API API from Writer — 4 operation(s) for file api.
  name: Writer File API
  slug: writer-file-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Generation API API from Writer — 5 operation(s) for generation api.
  name: Writer Generation API
  slug: writer-generation-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The KG API API from Writer — 5 operation(s) for kg api.
  name: Writer KG API
  slug: writer-kg-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The template API from Writer — 4 operation(s) for template.
  name: Writer Template API
  slug: writer-template-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Tools API API from Writer — 2 operation(s) for tools api.
  name: Writer Tools API
  slug: writer-tools-api-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Translation API from Writer — 1 operation(s) for translation.
  name: Writer Translation API
  slug: writer-translation-api
- baseURL: https://api.writer.com/v1
  baseurl_source: declared
  description: The Vision API from Writer — 1 operation(s) for vision.
  name: Writer Vision API
  slug: writer-vision-api
- description: Remote Model Context Protocol server that lets MCP clients such as Claude, Cursor and ChatGPT run an organization's published WRITER playbooks, download deliverables, read WRITER Meet transcripts, and
  name: WRITER MCP
  slug: writer-mcp
- baseURL: https://api.writer.com
  baseurl_source: declared
  description: The Consumption API API from Writer, for consumption api.
  name: Writer Consumption API
  slug: writer-consumption-api-api
- baseURL: https://api.writer.com
  baseurl_source: declared
  description: The Logs Export API API from Writer, for logs export api.
  name: Writer Logs Export API
  slug: writer-logs-export-api-api
artifact_total: 61
collections:
- collection_type: open
  name: File API API
  slug: open-writer-file-api-api
- collection_type: open
  name: File API Generation API API
  slug: open-writer-generation-api-api
- collection_type: open
  name: File API KG API API
  slug: open-writer-kg-api-api
- collection_type: open
  name: File API template API
  slug: open-writer-template-api
- collection_type: open
  name: File API Tools API API
  slug: open-writer-tools-api-api
- collection_type: open
  name: File API Translation API
  slug: open-writer-translation-api
- collection_type: open
  name: File API Vision API
  slug: open-writer-vision-api
- collection_type: open
  name: API
  slug: open-writer
common:
- group: design
  href: https://artifacts.apis.io/writer/rules/writer-cerebro-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/writer-cerebro-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/writer/json-ld/writer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/writer-context.jsonld
- group: design
  href: https://artifacts.apis.io/writer/vocabulary/writer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/writer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/writer/data-model/writer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/writer-data-model.yml
- group: operate
  href: https://artifacts.apis.io/writer/changelog/writer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/writer-changelog.yml
- group: design
  href: https://artifacts.apis.io/writer/conventions/writer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/writer-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dev.writer.com/home/changelog
- group: design
  href: https://artifacts.apis.io/writer/lifecycle/writer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/writer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/writer/errors/writer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/writer-error-codes.yml
- group: design
  href: https://artifacts.apis.io/writer/errors/writer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/writer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/writer/conformance/writer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/writer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/writer/llms/writer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/writer-llms.txt
- group: other
  href: https://artifacts.apis.io/writer/a2a/writer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/writer-a2a.yml
- group: build
  href: https://artifacts.apis.io/writer/mcp/writer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/writer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/writer/mcp/writer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/writer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/writer/well-known/writer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/writer-well-known.yml
- group: other
  href: https://artifacts.apis.io/writer/hosts/writer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/writer-hosts.yml
- group: build
  href: https://artifacts.apis.io/writer/integrations/writer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/writer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/writer/vendors/writer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/writer-vendors.yml
- group: build
  href: https://artifacts.apis.io/writer/packages/writer-packages.yml
  title: ''
  type: SDKs
  url: packages/writer-packages.yml
- group: build
  href: https://artifacts.apis.io/writer/packages/writer-packages.yml
  title: ''
  type: Packages
  url: packages/writer-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://writer.com/trust/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.writer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://writer.com/plans/
- group: agent
  href: https://artifacts.apis.io/writer/agentic-access/writer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/writer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/writer/security/writer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/writer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/writer/authentication/writer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/writer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/writer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getwriter
- group: company
  title: ''
  type: Website
  url: https://writer.com/
- group: other
  title: ''
  type: Subprocessors
  url: https://writer.com/legal/subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://writer.com/legal/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://writer.com/legal/data-processing/
- group: other
  title: ''
  type: AITransparency
  url: https://writer.com/legal/global-ai-regulation/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.writer.com/
- group: commercial
  href: https://artifacts.apis.io/writer/plans/writer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/writer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/writer/rate-limits/writer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/writer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/writer/finops/writer-finops.yml
  title: ''
  type: FinOps
  url: finops/writer-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://writer.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://dev.writer.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://writer.com/blog/feed/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/writer/cerebro/blob/9dd6c92664bc6d15430a821b97995b4a53294a6d/.spectral.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/writer/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/writer/aperio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.writer.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.writer.com/api-reference/api-keys
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.writer.com/home/quickstart
- group: company
  title: ''
  type: Blog
  url: https://writer.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.writer.com/home/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.writer.com/register
- group: start
  title: ''
  type: Login
  url: https://app.writer.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://writer.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://writer.com/legal/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.writer.com/
- group: company
  title: ''
  type: Newsroom
  url: https://writer.com/newsroom/
created: '2026-05-08'
description: Writer is a generative AI platform purpose-built for the enterprise. The Writer AI Studio Platform API exposes the proprietary Palmyra family of LLMs, knowledge-graph retrieval, no-code Application invocation, tool calling, vision, translation, and content guardrails for enterprise content, summarization, and process-automation workflows.
finops:
- has_sources: true
  method: generated
  name: Writer Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: writer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/writer.png
json_schemas:
- name: agent_feedback_page
  property_count: 2
  slug: writer-agent-feedback-page
- name: application_graph_ids_request
  property_count: 1
  slug: writer-application-graph-ids-request
- name: application_graphs_response
  property_count: 1
  slug: writer-application-graphs-response
- name: application_with_inputs
  property_count: 8
  slug: writer-application-with-inputs
- name: chat_completion_chunk
  property_count: 8
  slug: writer-chat-completion-chunk
- name: chat_request
  property_count: 13
  slug: writer-chat-request
- name: chat_response
  property_count: 8
  slug: writer-chat-response
- name: completions_request
  property_count: 9
  slug: writer-completions-request
- name: consumption_breakdown_page
  property_count: 4
  slug: writer-consumption-breakdown-page
- name: consumption_daily_series
  property_count: 3
  slug: writer-consumption-daily-series
- name: delete_file_response
  property_count: 2
  slug: writer-delete-file-response
- name: file_response
  property_count: 5
  slug: writer-file-response
- name: files_response
  property_count: 4
  slug: writer-files-response
- name: generate_application_async_request
  property_count: 1
  slug: writer-generate-application-async-request
- name: generate_application_async_response
  property_count: 3
  slug: writer-generate-application-async-response
- name: get_applications_response
  property_count: 4
  slug: writer-get-applications-response
- name: get_async_application_job_response
  property_count: 8
  slug: writer-get-async-application-job-response
- name: get_async_application_jobs_response
  property_count: 3
  slug: writer-get-async-application-jobs-response
- name: graph_response
  property_count: 5
  slug: writer-graph-response
- name: graph
  property_count: 7
  slug: writer-graph
- name: graphs_response
  property_count: 4
  slug: writer-graphs-response
- name: native_logs_page
  property_count: 2
  slug: writer-native-logs-page
- name: parse_pdf_request
  property_count: 1
  slug: writer-parse-pdf-request
- name: parse_pdf_response
  property_count: 1
  slug: writer-parse-pdf-response
- name: question_request
  property_count: 5
  slug: writer-question-request
- name: retry_files_request
  property_count: 1
  slug: writer-retry-files-request
- name: retry_files_response
  property_count: 1
  slug: writer-retry-files-response
- name: Translation Request
  property_count: 7
  slug: writer-translation-request
- name: Translation Response
  property_count: 1
  slug: writer-translation-response
- name: update_graph_request
  property_count: 3
  slug: writer-update-graph-request
- name: Vision Request
  property_count: 3
  slug: writer-vision-request
- name: Vision Response
  property_count: 1
  slug: writer-vision-response
- name: web_search_request
  property_count: 13
  slug: writer-web-search-request
- name: web_search_response
  property_count: 3
  slug: writer-web-search-response
jsonld:
- class_count: 117
  name: Writer Context
  property_count: 181
  slug: writer-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.writer.com requiring OAuth; 24 tools listed.
  name: WRITER MCP
  slug: writer-mcp
modified: '2026-09-16'
name: Writer
nav: Providers
network: true
overview: 'Writer publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including File API, Generation API, KG API, and 7 more. Tagged areas include Artificial Intelligence, LLM, Enterprise, Content Generation, and Palmyra.


  The Writer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Writer''s developer surface includes changelog, pricing, authentication, documentation, engineering blog, API reference, getting-started guide, and 48 more developer resources.'
plans:
- name: Writer Plans Pricing
  plan_count: 2
  slug: writer-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Writer Rate Limits
  slug: writer-rate-limits
rules:
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Writer — cerebro rules
  rule_count: 2
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: writer-cerebro-spectral-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 17.9
      score: 38.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.43
  coverage:
    artifact_dirs: 33
    catalog_earned: 89.3
    catalog_earned_first_party: 31.0
    catalog_gap: 25.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 53.8
    contract_quality: 69.7
    developer_ergonomics: 69.1
    discoverability: 76.7
    operational_transparency: 59.5
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/writer/writer-2026-06-20T201632.png
security:
- kind: authentication
  name: Writer Authentication
  slug: writer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Writer Domain Security
  slug: writer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: writer
tags:
- Artificial Intelligence
- LLM
- Enterprise
- Content Generation
- Palmyra
- Agents
- Foundation Models
website: https://writer.com/
---
