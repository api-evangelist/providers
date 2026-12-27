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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 0
  name: Pulse Agentic Access
  operation_count: 125
  slug: runpulse-com-agentic-access
  summary_line: 125 operations · 74 acting
api_count: 4
apis:
- description: Pulse's official MCP server exposing parse, extract, split, tables, charts, batch, pipeline, job and eval tools to AI agents, hosted as a Streamable HTTP endpoint authenticated with an API key and als
  name: Pulse MCP Server
  slug: pulse-mcp
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Parse many documents with one config.
  name: Pulse Batch parse API
  slug: runpulse-com-batch-parse-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Score parse and extract output against ground truth.
  name: Pulse Eval API
  slug: runpulse-com-eval-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The documents an eval grades, each with its ground truth.
  name: Pulse Eval datasets API
  slug: runpulse-com-eval-datasets-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Run an eval with a config and read its scores.
  name: Pulse Eval runs API
  slug: runpulse-com-eval-runs-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Form API from Pulse, for form.
  name: Pulse Form API
  slug: runpulse-com-form-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Jobs API from Pulse, for jobs.
  name: Pulse Jobs API
  slug: runpulse-com-jobs-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Read and change your organization's name, address and default API version.
  name: Pulse Organization settings API
  slug: runpulse-com-organization-settings-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Parse a document's text, tables and figures.
  name: Pulse Parse API
  slug: runpulse-com-parse-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Run a parse and its follow-on steps as one job.
  name: Pulse Pipeline API
  slug: runpulse-com-pipeline-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Results API from Pulse, for results.
  name: Pulse Results API
  slug: runpulse-com-results-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Schema API from Pulse, for schema.
  name: Pulse Schema API
  slug: runpulse-com-schema-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: Get notified when your organization's jobs change status.
  name: Pulse Webhook API
  slug: runpulse-com-webhook-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Webhooks API from Pulse, for webhooks.
  name: Pulse Webhooks API
  slug: runpulse-com-webhooks-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Charts API from Pulse, for charts.
  name: Pulse Charts API
  slug: runpulse-com-charts-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Classify API from Pulse, for classify.
  name: Pulse Classify API
  slug: runpulse-com-classify-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Extract API from Pulse, for extract.
  name: Pulse Extract API
  slug: runpulse-com-extract-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Split API from Pulse, for split.
  name: Pulse Split API
  slug: runpulse-com-split-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Tables API from Pulse, for tables.
  name: Pulse Tables API
  slug: runpulse-com-tables-api
- baseURL: https://api.runpulse.com
  baseurl_source: declared
  description: The Usage API from Pulse, for usage.
  name: Pulse Usage API
  slug: runpulse-com-usage-api
artifact_total: 45
asyncapis:
- description: ''
  name: Runpulse Com Webhooks
  slug: runpulse-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/runpulse-com/agentic-access/runpulse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runpulse-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/runpulse-com/rate-limits/runpulse-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runpulse-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runpulse-com/plans/runpulse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runpulse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/rules/runpulse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runpulse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/json-ld/runpulse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runpulse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runpulse-com/vocabulary/runpulse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runpulse-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runpulse-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/asyncapi/runpulse-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/runpulse-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/data-model/runpulse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runpulse-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/runpulse-com/cli/runpulse-com-cli.yml
  title: ''
  type: CLI
  url: cli/runpulse-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/runpulse-com/changelog/runpulse-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runpulse-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/conventions/runpulse-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runpulse-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runpulse.com/
- group: design
  href: https://artifacts.apis.io/runpulse-com/lifecycle/runpulse-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runpulse-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/errors/runpulse-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/runpulse-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/errors/runpulse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runpulse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runpulse-com/conformance/runpulse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runpulse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runpulse-com/llms/runpulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runpulse-com-llms.txt
- group: other
  href: https://artifacts.apis.io/runpulse-com/a2a/runpulse-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/runpulse-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/runpulse-com/mcp/runpulse-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/runpulse-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/runpulse-com/well-known/runpulse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runpulse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runpulse-com/hosts/runpulse-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runpulse-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/runpulse-com/integrations/runpulse-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runpulse-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runpulse-com/vendors/runpulse-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runpulse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/runpulse-com/packages/runpulse-com-packages.yml
  title: ''
  type: Packages
  url: packages/runpulse-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.runpulse.com/security
- group: auth
  href: https://artifacts.apis.io/runpulse-com/authentication/runpulse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runpulse-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runpulse-com/security/runpulse-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runpulse-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runpulse-com/security/runpulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runpulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runpulse.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runpulse.com/v2/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runpulse.com/v2/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runpulse.com/v2/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.runpulse.com/blog
- group: start
  title: ''
  type: Login
  url: https://platform.runpulse.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runpulse.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runpulse.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runpulse.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://docs.runpulse.com/v2/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pulse-Software-Corp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pulse-ai-corp
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runpulse.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.runpulse.com/privacy-policy
created: '2026-12-23'
description: 'Pulse (Pulse Software, Corp.), backed by Y Combinator, builds agentic document infrastructure for the enterprise. Its API turns complex documents such as PDFs, scans, spreadsheets and Office files into AI-ready data: Markdown and positioned elements from Parse, schema-driven structured JSON with citations from Extract, topic page ranges from Split, merged tables, reconstructed chart data, document classification, multi-step pipelines and batches, plus evals to score configurations against ground truth. It ships Python and TypeScript SDKs, a CLI, a hosted and local MCP server, and Standard Webhooks job events.'
image: https://cdn.prod.website-files.com/68ff46c99346a36ccb102ad6/6b0ceb99ffa2f63b6871d695_pulse-og-trust-and-scale.png
json_schemas:
- name: ExtractConfig { page_range, prompt, input_schema, 3 more }
  property_count: 6
  slug: runpulse-com-extract-config
- name: ExtractResponse
  property_count: 20
  slug: runpulse-com-extract-response
- name: FormClearMultipartInput
  property_count: 7
  slug: runpulse-com-form-clear-multipart-input
- name: FormResult
  property_count: 8
  slug: runpulse-com-form-result
- name: ParseResult
  property_count: 12
  slug: runpulse-com-parse-result
- name: ParseWeights { words, layout, tables, 6 more }
  property_count: 9
  slug: runpulse-com-parse-weights
- name: PipelineResult
  property_count: 7
  slug: runpulse-com-pipeline-result
- name: SchemaInput
  property_count: 7
  slug: runpulse-com-schema-input
- name: SplitSchemaResponse
  property_count: 7
  slug: runpulse-com-split-schema-response
- name: TablesResponse
  property_count: 3
  slug: runpulse-com-tables-response
- name: WebhookPostResponse
  property_count: 10
  slug: runpulse-com-webhook-post-response
- name: WebhookResponseBase
  property_count: 9
  slug: runpulse-com-webhook-response-base
jsonld:
- class_count: 120
  name: Runpulse Com Context
  property_count: 228
  slug: runpulse-com-context
layout: provider
mcp_servers:
- description: Pulse's official MCP server exposes its document parsing, extraction, pipelines and evals as tools. Offered as a hosted Streamable HTTP endpoint and as a local stdio package (uvx pulse-mcp).
  name: Pulse MCP server
  slug: pulse-mcp-server
modified: '2026-12-23'
name: Pulse
nav: Providers
network: true
overview: 'Pulse publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Batch parse API, Eval API, Eval datasets API, and 17 more. Tagged areas include Company, Document Processing, Document AI, OCR, and Data Extraction.


  The Pulse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pulse''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Pulse Plans Pricing
  plan_count: 2
  slug: runpulse-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Pulse Rate Limits
  slug: runpulse-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Pulse API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 12
  slug: runpulse-com-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.4
  coverage:
    artifact_dirs: 29
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 39.2
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 78.9
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pulse Authentication
  slug: runpulse-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pulse Domain Security
  slug: runpulse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pulse Trust Center
  slug: runpulse-com-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: extract-structured-data
  slug: runpulse-com-extract-structured-data
  url: https://artifacts.apis.io/runpulse-com/skills/runpulse-com-extract-structured-data.md
- name: job-webhooks
  slug: runpulse-com-job-webhooks
  url: https://artifacts.apis.io/runpulse-com/skills/runpulse-com-job-webhooks.md
- name: parse-document
  slug: runpulse-com-parse-document
  url: https://artifacts.apis.io/runpulse-com/skills/runpulse-com-parse-document.md
slug: runpulse-com
tags:
- Company
- Document Processing
- Document AI
- OCR
- Data Extraction
- Artificial Intelligence
- Unstructured Data
- Y Combinator
website: https://www.runpulse.com/
---
