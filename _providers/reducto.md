---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Reducto Agentic Access
  operation_count: 17
  slug: reducto-agentic-access
  summary_line: 17 operations · 14 acting
api_count: 3
apis:
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Cancel API from Reducto — 1 operation(s) for cancel.
  name: Reducto Cancel API
  phrasing_intents:
  - id: cancel_job_cancel__job_id__post
    intent: Cancel a job
    question: How do I cancel a job that is still running?
  phrasing_ops: 1
  slug: reducto-cancel-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Classify API from Reducto — 1 operation(s) for classify.
  name: Reducto Classify API
  phrasing_intents:
  - id: classify_classify_post
    intent: Classify a document's content
    question: How do I classify a web page or PDF for sensitive content?
  phrasing_ops: 1
  slug: reducto-classify-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Configure Webhook API from Reducto — 1 operation(s) for configure webhook.
  name: Reducto Configure Webhook API
  phrasing_intents:
  - id: webhook_portal_configure_webhook_post
    intent: Configure a webhook for the Webhook Portal
    question: How do I set up a webhook through the Webhook Portal?
  phrasing_ops: 1
  slug: reducto-configure-webhook-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Edit API from Reducto — 1 operation(s) for edit.
  name: Reducto Edit API
  phrasing_intents:
  - id: edit_edit_post
    intent: Edit a document remotely
    question: How do I edit a document hosted at a URL without downloading it?
  phrasing_ops: 1
  slug: reducto-edit-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Edit Async API from Reducto — 1 operation(s) for edit async.
  name: Reducto Edit Async API
  phrasing_intents:
  - id: edit_async_edit_async_post
    intent: Edit a document asynchronously
    question: How do I edit a document and get the result later?
  phrasing_ops: 1
  slug: reducto-edit-async-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Extract API from Reducto — 1 operation(s) for extract.
  name: Reducto Extract API
  phrasing_intents:
  - id: extract_extract_post
    intent: Extract text from a document
    question: How do I pull text out of a PDF or web page?
  phrasing_ops: 1
  slug: reducto-extract-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Extract Async API from Reducto — 1 operation(s) for extract async.
  name: Reducto Extract Async API
  phrasing_intents:
  - id: extract_async_extract_async_post
    intent: Submit a document for async extraction
    question: How do I send a document to be parsed and extracted asynchronously?
  phrasing_ops: 1
  slug: reducto-extract-async-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Job API from Reducto — 1 operation(s) for job.
  name: Reducto Job API
  phrasing_intents:
  - id: retrieve_parse_job__job_id__get
    intent: Get a parse job
    question: How do I check the status of a parse job?
  - id: delete_parse_job_job__job_id__delete
    intent: Delete a parse job's artifacts
    question: How do I delete the stored artifacts of a parse job?
  phrasing_ops: 2
  slug: reducto-job-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Jobs API from Reducto — 1 operation(s) for jobs.
  name: Reducto Jobs API
  phrasing_intents:
  - id: get_jobs_jobs_get
    intent: List jobs
    question: Which jobs have been run on my account?
  phrasing_ops: 1
  slug: reducto-jobs-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Parse API from Reducto — 1 operation(s) for parse.
  name: Reducto Parse API
  phrasing_intents:
  - id: parse_parse_post
    intent: Parse a document
    question: How do I extract text and tables from a document?
  phrasing_ops: 1
  slug: reducto-parse-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Parse Async API from Reducto — 1 operation(s) for parse async.
  name: Reducto Parse Async API
  phrasing_intents:
  - id: async_parse_parse_async_post
    intent: Parse a document in the background
    question: How do I parse a document without waiting for the result?
  phrasing_ops: 1
  slug: reducto-parse-async-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Pipeline API from Reducto — 1 operation(s) for pipeline.
  name: Reducto Pipeline API
  phrasing_intents:
  - id: pipeline_pipeline_post
    intent: Run a document through a pipeline
    question: How do I extract data from a document using a pipeline?
  phrasing_ops: 1
  slug: reducto-pipeline-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Pipeline Async API from Reducto — 1 operation(s) for pipeline async.
  name: Reducto Pipeline Async API
  phrasing_intents:
  - id: pipeline_async_pipeline_async_post
    intent: Start an async document pipeline
    question: How do I send a document to a pipeline without waiting for results?
  phrasing_ops: 1
  slug: reducto-pipeline-async-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Split API from Reducto — 1 operation(s) for split.
  name: Reducto Split API
  phrasing_intents:
  - id: split_split_post
    intent: Split a document into sections
    question: How do I split a long document into sections for processing?
  phrasing_ops: 1
  slug: reducto-split-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Split Async API from Reducto — 1 operation(s) for split async.
  name: Reducto Split Async API
  phrasing_intents:
  - id: split_async_split_async_post
    intent: Split a document asynchronously
    question: How do I split a long document into chunks in the background?
  phrasing_ops: 1
  slug: reducto-split-async-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Upload API from Reducto — 1 operation(s) for upload.
  name: Reducto Upload API
  phrasing_intents:
  - id: upload_upload_post
    intent: Upload a file
    question: How do I upload a file to Reducto?
  - id: delete_uploaded_file_upload__file_id__delete
    intent: Delete an uploaded file
    question: How do I delete a file I uploaded?
  phrasing_ops: 2
  slug: reducto-upload-api
- baseURL: https://api.reductoai.com
  baseurl_source: declared
  description: The Version API from Reducto — 1 operation(s) for version.
  name: Reducto Version API
  phrasing_intents:
  - id: get_version_version_get
    intent: Get the API version
    question: Which version of the Reducto API is this?
  phrasing_ops: 1
  slug: reducto-version-api
- baseURL: https://platform.reducto.ai
  baseurl_source: declared
  description: The Classify Async API from Reducto, for classify async.
  name: Reducto Classify Async API
  phrasing_intents:
  - id: classify_async_classify_async_post
    intent: Classify a document asynchronously
    question: How do I classify a long document without waiting for the result?
  phrasing_ops: 1
  slug: reducto-classify-async-api
artifact_total: 90
collections:
- collection_type: postman
  name: Reducto Cancel API
  slug: postman-reducto-cancel-api
- collection_type: postman
  name: Reducto Cancel Classify API
  slug: postman-reducto-classify-api
- collection_type: postman
  name: Reducto Cancel Configure Webhook API
  slug: postman-reducto-configure-webhook-api
- collection_type: postman
  name: Reducto Cancel Edit API
  slug: postman-reducto-edit-api
- collection_type: postman
  name: Reducto Cancel Edit Async API
  slug: postman-reducto-edit-async-api
- collection_type: postman
  name: Reducto Cancel Extract API
  slug: postman-reducto-extract-api
- collection_type: postman
  name: Reducto Cancel Extract Async API
  slug: postman-reducto-extract-async-api
- collection_type: postman
  name: Reducto Cancel Job API
  slug: postman-reducto-job-api
- collection_type: postman
  name: Reducto Cancel Jobs API
  slug: postman-reducto-jobs-api
- collection_type: postman
  name: Reducto Cancel Parse API
  slug: postman-reducto-parse-api
- collection_type: postman
  name: Reducto Cancel Parse Async API
  slug: postman-reducto-parse-async-api
- collection_type: postman
  name: Reducto Cancel Pipeline API
  slug: postman-reducto-pipeline-api
- collection_type: postman
  name: Reducto Cancel Pipeline Async API
  slug: postman-reducto-pipeline-async-api
- collection_type: postman
  name: Reducto Cancel Split API
  slug: postman-reducto-split-api
- collection_type: postman
  name: Reducto Cancel Split Async API
  slug: postman-reducto-split-async-api
- collection_type: postman
  name: Reducto Cancel Upload API
  slug: postman-reducto-upload-api
- collection_type: postman
  name: Reducto Cancel Version API
  slug: postman-reducto-version-api
- collection_type: open
  name: Reducto Cancel API
  slug: open-reducto-cancel-api
- collection_type: open
  name: Reducto Cancel Classify API
  slug: open-reducto-classify-api
- collection_type: open
  name: Reducto Cancel Configure Webhook API
  slug: open-reducto-configure-webhook-api
- collection_type: open
  name: Reducto Cancel Edit API
  slug: open-reducto-edit-api
- collection_type: open
  name: Reducto Cancel Edit Async API
  slug: open-reducto-edit-async-api
- collection_type: open
  name: Reducto Cancel Extract API
  slug: open-reducto-extract-api
- collection_type: open
  name: Reducto Cancel Extract Async API
  slug: open-reducto-extract-async-api
- collection_type: open
  name: Reducto Cancel Job API
  slug: open-reducto-job-api
- collection_type: open
  name: Reducto Cancel Jobs API
  slug: open-reducto-jobs-api
- collection_type: open
  name: Reducto Cancel Parse API
  slug: open-reducto-parse-api
- collection_type: open
  name: Reducto Cancel Parse Async API
  slug: open-reducto-parse-async-api
- collection_type: open
  name: Reducto Cancel Pipeline API
  slug: open-reducto-pipeline-api
- collection_type: open
  name: Reducto Cancel Pipeline Async API
  slug: open-reducto-pipeline-async-api
- collection_type: open
  name: Reducto Cancel Split API
  slug: open-reducto-split-api
- collection_type: open
  name: Reducto Cancel Split Async API
  slug: open-reducto-split-async-api
- collection_type: open
  name: Reducto Cancel Upload API
  slug: open-reducto-upload-api
- collection_type: open
  name: Reducto Cancel Version API
  slug: open-reducto-version-api
common:
- group: design
  href: https://artifacts.apis.io/reducto/rules/reducto-rules.yml
  title: ''
  type: Spectral
  url: rules/reducto-rules.yml
- group: design
  href: https://artifacts.apis.io/reducto/rules/reducto-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reducto-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/reducto/json-ld/reducto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reducto-context.jsonld
- group: design
  href: https://artifacts.apis.io/reducto/vocabulary/reducto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reducto-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reducto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reducto/data-model/reducto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reducto-data-model.yml
- group: build
  href: https://artifacts.apis.io/reducto/cli/reducto-cli.yml
  title: ''
  type: CLI
  url: cli/reducto-cli.yml
- group: design
  href: https://artifacts.apis.io/reducto/errors/reducto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reducto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reducto/conformance/reducto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reducto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reducto/llms/reducto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reducto-llms.txt
- group: other
  href: https://artifacts.apis.io/reducto/a2a/reducto-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reducto-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reducto/mcp/reducto-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reducto-mcp.yml
- group: auth
  href: https://artifacts.apis.io/reducto/well-known/reducto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reducto-security.txt
- group: agent
  href: https://artifacts.apis.io/reducto/well-known/reducto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reducto-well-known.yml
- group: other
  href: https://artifacts.apis.io/reducto/hosts/reducto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reducto-hosts.yml
- group: build
  href: https://artifacts.apis.io/reducto/integrations/reducto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reducto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reducto/vendors/reducto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reducto-vendors.yml
- group: build
  href: https://artifacts.apis.io/reducto/packages/reducto-packages.yml
  title: ''
  type: SDKs
  url: packages/reducto-packages.yml
- group: build
  href: https://artifacts.apis.io/reducto/packages/reducto-packages.yml
  title: ''
  type: Packages
  url: packages/reducto-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.reducto.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reducto.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reducto.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reducto.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reducto.ai/quickstart/index
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reducto.ai/api-reference/api/sections/parse/operations/parse
- group: other
  href: https://artifacts.apis.io/reducto/capabilities/reducto-capability-edges.yml
  title: Reducto Business Capability Map
  type: CapabilityMap
  url: capabilities/reducto-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/reductoai/reducto-python-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/reductoai/reducto-python-sdk/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/reductoai/reducto-python-sdk/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/reductoai/reducto-python-sdk/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/reductoai/reducto-python-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/reducto/overview
- group: agent
  href: https://artifacts.apis.io/reducto/agentic-access/reducto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reducto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reducto/security/reducto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reducto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reducto/security/reducto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reducto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reducto/authentication/reducto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reducto-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://reducto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reducto.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reductoai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reducto-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/reductoai
- group: company
  title: ''
  type: Blog
  url: https://reducto.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://reducto.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reducto.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.reducto.ai/onprem/changelog
- group: other
  title: ''
  type: Studio
  url: https://studio.reducto.ai/
- group: commercial
  href: https://artifacts.apis.io/reducto/plans/reducto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reducto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reducto/rate-limits/reducto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reducto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reducto/finops/reducto-finops.yml
  title: ''
  type: FinOps
  url: finops/reducto-finops.yml
- group: commercial
  href: https://artifacts.apis.io/reducto/terms/reducto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reducto-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/reducto/data-license/reducto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reducto-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://reducto.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://reducto.ai/.well-known/skills/index.json
created: '2026-06-12'
description: Reducto is an agentic document platform that provides a REST API for parsing, extracting, splitting, classifying, and editing complex documents such as PDFs, Word files, spreadsheets, presentations, and scanned images. The platform uses layout-aware OCR and vision language models to preserve tables, figures, and complex layouts with high fidelity, delivering structured JSON output optimized for LLM consumption. Reducto has processed over 3 billion pages and serves enterprises across finance, healthcare, legal, and insurance sectors. The platform is SOC 2 and HIPAA compliant and supports 100+ languages and 30+ file formats, with both synchronous and asynchronous processing modes and an MCP server for AI agent integration.
examples:
- key_count: 2
  name: Reducto Classify Request
  slug: reducto-classify-request
- key_count: 2
  name: Reducto Extract Request
  slug: reducto-extract-request
- key_count: 2
  name: Reducto Parse Request
  slug: reducto-parse-request
- key_count: 3
  name: Reducto Parse Response
  slug: reducto-parse-response
- key_count: 2
  name: Reducto Split Request
  slug: reducto-split-request
finops:
- has_sources: true
  method: derived
  name: Reducto Finops
  primary_unit: 1,000 pages
  service_category: ''
  slug: reducto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reducto.png
json_schemas:
- name: AsyncExtractConfig
  property_count: 6
  slug: reducto-async-extract-config
- name: AsyncParseConfig
  property_count: 8
  slug: reducto-async-parse-config
- name: AsyncExtractConfig
  property_count: 5
  slug: reducto-asyncextractconfig
- name: AsyncParseConfig
  property_count: 8
  slug: reducto-asyncparseconfig
- name: ClassifyConfig
  property_count: 10
  slug: reducto-classify-config
- name: ClassifyConfig
  property_count: 5
  slug: reducto-classifyconfig
- name: ClassifyResponse
  property_count: 6
  slug: reducto-classifyresponse
- name: AsyncSplitConfig
  property_count: 6
  slug: reducto-config-v3-async-split-config
- name: EditConfig
  property_count: 5
  slug: reducto-editconfig
- name: EnhancedAsyncJobResponse
  property_count: 13
  slug: reducto-enhanced-async-job-response
- name: ExtractSettings
  property_count: 5
  slug: reducto-extractsettings
- name: ParseBlock
  property_count: 8
  slug: reducto-parseblock
- name: ParseChunk
  property_count: 5
  slug: reducto-parsechunk
- name: ParseResponse
  property_count: 8
  slug: reducto-parseresponse
- name: Settings
  property_count: 14
  slug: reducto-settings
- name: SplitResponse
  property_count: 3
  slug: reducto-splitresponse
- name: SyncSplitConfig
  property_count: 5
  slug: reducto-sync-split-config
- name: SyncExtractConfig
  property_count: 4
  slug: reducto-syncextractconfig
- name: SyncParseConfig
  property_count: 6
  slug: reducto-syncparseconfig
- name: SyncSplitConfig
  property_count: 5
  slug: reducto-syncsplitconfig
- name: UploadResponse
  property_count: 2
  slug: reducto-uploadresponse
jsonld:
- class_count: 36
  name: Reducto Context
  property_count: 30
  slug: reducto-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.reducto.ai.
  name: Reducto MCP Server
  slug: reducto-mcp-yml
modified: '2026-06-12'
name: Reducto
nav: Providers
network: true
overview: 'Reducto publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Cancel API, Classify API, Configure Webhook API, and 15 more. Tagged areas include Document Parsing, PDF, OCR, Data Extraction, and Artificial Intelligence.


  The Reducto catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reducto''s developer surface includes CLI, getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Reducto Plans Pricing
  plan_count: 13
  slug: reducto-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Reducto Rate Limits
  slug: reducto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reducto — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: reducto-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Reducto API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 10
  slug: reducto-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: base
      contribution: 1.91
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.85
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 71.3
    developer_ergonomics: 70.3
    discoverability: 90.0
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 85.0
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reducto/reducto-2026-06-20T192736.png
security:
- kind: authentication
  name: Reducto Authentication
  slug: reducto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reducto Domain Security
  slug: reducto-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Reducto Vulnerability Disclosure
  slug: reducto-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: reducto-upload-parse-retrieve
  slug: reducto-upload-parse-retrieve
  url: https://artifacts.apis.io/reducto/skills/reducto-upload-parse-retrieve.md
slug: reducto
tags:
- Document Parsing
- PDF
- OCR
- Data Extraction
- Artificial Intelligence
- Machine Learning
- Document Intelligence
- Structured Data
website: https://reducto.ai/
---
