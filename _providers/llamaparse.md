---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 115
  human_in_the_loop: 0
  name: LlamaParse Agentic Access
  operation_count: 244
  slug: llamaparse-agentic-access
  summary_line: 244 operations · 115 acting
api_count: 1
apis:
- description: Managed vector index API for ingesting parsed documents into searchable LlamaCloud indexes. Supports standard (1 credit/page), spreadsheet (2 credits/page), and multi-modal (2 credits/page) indexing m
  name: LlamaCloud Index API
  slug: llamaparse-index-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Agent Data API from LlamaParse — 5 operation(s) for agent data.
  name: LlamaParse Agent Data API
  slug: llamaparse-agent-data-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Batch Processing API from LlamaParse — 5 operation(s) for batch processing.
  name: LlamaParse Batch Processing API
  slug: llamaparse-batch-processing-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Batches API from LlamaParse — 2 operation(s) for batches.
  name: LlamaParse Batches API
  slug: llamaparse-batches-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Beta API from LlamaParse — 32 operation(s) for beta.
  name: LlamaParse Beta API
  slug: llamaparse-beta-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Chat API from LlamaParse — 4 operation(s) for chat.
  name: LlamaParse Chat API
  slug: llamaparse-chat-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Classifier API from LlamaParse — 3 operation(s) for classifier.
  name: LlamaParse Classifier API
  slug: llamaparse-classifier-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Document classification API that categorizes uploaded files by type or content. Available in fast (1 credit/page) and multimodal (2 credits/page) modes; useful for pre-filtering before invoking higher
  name: LlamaParse Classify API
  slug: llamaparse-classify-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Configurations API from LlamaParse — 2 operation(s) for configurations.
  name: LlamaParse Configurations API
  slug: llamaparse-configurations-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Data Sinks API from LlamaParse — 2 operation(s) for data sinks.
  name: LlamaParse Data Sinks API
  slug: llamaparse-data-sinks-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Data Sources API from LlamaParse — 2 operation(s) for data sources.
  name: LlamaParse Data Sources API
  slug: llamaparse-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Directories API from LlamaParse — 2 operation(s) for directories.
  name: LlamaParse Directories API
  slug: llamaparse-directories-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Directory Files API from LlamaParse — 4 operation(s) for directory files.
  name: LlamaParse Directory Files API
  slug: llamaparse-directory-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Embedding Model Configs API from LlamaParse — 2 operation(s) for embedding model configs.
  name: LlamaParse Embedding Model Configs API
  slug: llamaparse-embedding-model-configs-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Structured data extraction API that pulls typed JSON output from unstructured documents using developer-defined schemas. Supports cost-effective and agentic tiers; composable with Parse to reduce per-
  name: LlamaParse Extract API
  slug: llamaparse-extract-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Files API from LlamaParse — 4 operation(s) for files.
  name: LlamaParse Files API
  slug: llamaparse-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Indexes API from LlamaParse — 3 operation(s) for indexes.
  name: LlamaParse Indexes API
  slug: llamaparse-indexes-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Job Dashboard API from LlamaParse — 1 operation(s) for job dashboard.
  name: LlamaParse Job Dashboard API
  slug: llamaparse-job-dashboard-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The LlamaExtract API from LlamaParse — 16 operation(s) for llamaextract.
  name: LlamaParse LlamaExtract API
  slug: llamaparse-llamaextract-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Organizations API from LlamaParse — 4 operation(s) for organizations.
  name: LlamaParse Organizations API
  slug: llamaparse-organizations-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Page Figures API from LlamaParse — 4 operation(s) for page figures.
  name: LlamaParse Page Figures API
  slug: llamaparse-page-figures-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Page Screenshots API from LlamaParse — 3 operation(s) for page screenshots.
  name: LlamaParse Page Screenshots API
  slug: llamaparse-page-screenshots-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Parse API from LlamaParse — 5 operation(s) for parse.
  name: LlamaParse Parse API
  slug: llamaparse-parse-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Parsing API from LlamaParse — 14 operation(s) for parsing.
  name: LlamaParse Parsing API
  slug: llamaparse-parsing-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipeline Data Sources API from LlamaParse — 4 operation(s) for pipeline data sources.
  name: LlamaParse Pipeline Data Sources API
  slug: llamaparse-pipeline-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipeline Files API from LlamaParse — 7 operation(s) for pipeline files.
  name: LlamaParse Pipeline Files API
  slug: llamaparse-pipeline-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Pipelines API from LlamaParse — 16 operation(s) for pipelines.
  name: LlamaParse Pipelines API
  slug: llamaparse-pipelines-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Projects API from LlamaParse — 4 operation(s) for projects.
  name: LlamaParse Projects API
  slug: llamaparse-projects-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Retrieval API from LlamaParse — 4 operation(s) for retrieval.
  name: LlamaParse Retrieval API
  slug: llamaparse-retrieval-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Retrievers API from LlamaParse — 4 operation(s) for retrievers.
  name: LlamaParse Retrievers API
  slug: llamaparse-retrievers-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Sheets API from LlamaParse — 3 operation(s) for sheets.
  name: LlamaParse Sheets API
  slug: llamaparse-sheets-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Split API from LlamaParse — 2 operation(s) for split.
  name: LlamaParse Split API
  slug: llamaparse-split-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: The Usage Metrics API from LlamaParse — 1 operation(s) for usage metrics.
  name: LlamaParse Usage Metrics API
  slug: llamaparse-usage-metrics-api
artifact_total: 123
collections:
- collection_type: postman
  name: Llama Platform Agent Data API
  slug: postman-llamaparse-agent-data-api
- collection_type: postman
  name: Llama Platform Agent Data Batch Processing API
  slug: postman-llamaparse-batch-processing-api
- collection_type: postman
  name: Llama Platform Agent Data Batches API
  slug: postman-llamaparse-batches-api
- collection_type: postman
  name: Llama Platform Agent Data Beta API
  slug: postman-llamaparse-beta-api
- collection_type: postman
  name: Llama Platform Agent Data Chat API
  slug: postman-llamaparse-chat-api
- collection_type: postman
  name: Llama Platform Agent Data Classifier API
  slug: postman-llamaparse-classifier-api
- collection_type: postman
  name: Llama Platform Agent Data Classify API
  slug: postman-llamaparse-classify-api
- collection_type: postman
  name: Llama Platform Agent Data Configurations API
  slug: postman-llamaparse-configurations-api
- collection_type: postman
  name: Llama Platform Agent Data Data Sinks API
  slug: postman-llamaparse-data-sinks-api
- collection_type: postman
  name: Llama Platform Agent Data Data Sources API
  slug: postman-llamaparse-data-sources-api
- collection_type: postman
  name: Llama Platform Agent Data Directories API
  slug: postman-llamaparse-directories-api
- collection_type: postman
  name: Llama Platform Agent Data Directory Files API
  slug: postman-llamaparse-directory-files-api
- collection_type: postman
  name: Llama Platform Agent Data Embedding Model Configs API
  slug: postman-llamaparse-embedding-model-configs-api
- collection_type: postman
  name: Llama Platform Agent Data Extract API
  slug: postman-llamaparse-extract-api
- collection_type: postman
  name: Llama Platform Agent Data Files API
  slug: postman-llamaparse-files-api
- collection_type: postman
  name: Llama Platform Agent Data Indexes API
  slug: postman-llamaparse-indexes-api
- collection_type: postman
  name: Llama Platform Agent Data Job Dashboard API
  slug: postman-llamaparse-job-dashboard-api
- collection_type: postman
  name: Llama Platform Agent Data LlamaExtract API
  slug: postman-llamaparse-llamaextract-api
- collection_type: postman
  name: Llama Platform Agent Data Organizations API
  slug: postman-llamaparse-organizations-api
- collection_type: postman
  name: Llama Platform Agent Data Page Figures API
  slug: postman-llamaparse-page-figures-api
- collection_type: postman
  name: Llama Platform Agent Data Page Screenshots API
  slug: postman-llamaparse-page-screenshots-api
- collection_type: postman
  name: Llama Platform Agent Data Parse API
  slug: postman-llamaparse-parse-api
- collection_type: postman
  name: Llama Platform Agent Data Parsing API
  slug: postman-llamaparse-parsing-api
- collection_type: postman
  name: Llama Platform Agent Data Pipeline Data Sources API
  slug: postman-llamaparse-pipeline-data-sources-api
- collection_type: postman
  name: Llama Platform Agent Data Pipeline Files API
  slug: postman-llamaparse-pipeline-files-api
- collection_type: postman
  name: Llama Platform Agent Data Pipelines API
  slug: postman-llamaparse-pipelines-api
- collection_type: postman
  name: Llama Platform Agent Data Projects API
  slug: postman-llamaparse-projects-api
- collection_type: postman
  name: Llama Platform Agent Data Retrieval API
  slug: postman-llamaparse-retrieval-api
- collection_type: postman
  name: Llama Platform Agent Data Retrievers API
  slug: postman-llamaparse-retrievers-api
- collection_type: postman
  name: Llama Platform Agent Data Sheets API
  slug: postman-llamaparse-sheets-api
- collection_type: postman
  name: Llama Platform Agent Data Split API
  slug: postman-llamaparse-split-api
- collection_type: postman
  name: Llama Platform Agent Data Usage Metrics API
  slug: postman-llamaparse-usage-metrics-api
- collection_type: postman
  name: Llama Platform Agent Data V2 API
  slug: postman-llamaparse-v2-api
- collection_type: open
  name: Llama Platform Agent Data API
  slug: open-llamaparse-agent-data-api
- collection_type: open
  name: Llama Platform Agent Data Batch Processing API
  slug: open-llamaparse-batch-processing-api
- collection_type: open
  name: Llama Platform Agent Data Batches API
  slug: open-llamaparse-batches-api
- collection_type: open
  name: Llama Platform Agent Data Beta API
  slug: open-llamaparse-beta-api
- collection_type: open
  name: Llama Platform Agent Data Chat API
  slug: open-llamaparse-chat-api
- collection_type: open
  name: Llama Platform Agent Data Classifier API
  slug: open-llamaparse-classifier-api
- collection_type: open
  name: Llama Platform Agent Data Classify API
  slug: open-llamaparse-classify-api
- collection_type: open
  name: Llama Platform Agent Data Configurations API
  slug: open-llamaparse-configurations-api
- collection_type: open
  name: Llama Platform Agent Data Data Sinks API
  slug: open-llamaparse-data-sinks-api
- collection_type: open
  name: Llama Platform Agent Data Data Sources API
  slug: open-llamaparse-data-sources-api
- collection_type: open
  name: Llama Platform Agent Data Directories API
  slug: open-llamaparse-directories-api
- collection_type: open
  name: Llama Platform Agent Data Directory Files API
  slug: open-llamaparse-directory-files-api
- collection_type: open
  name: Llama Platform Agent Data Embedding Model Configs API
  slug: open-llamaparse-embedding-model-configs-api
- collection_type: open
  name: Llama Platform Agent Data Extract API
  slug: open-llamaparse-extract-api
- collection_type: open
  name: Llama Platform Agent Data Files API
  slug: open-llamaparse-files-api
- collection_type: open
  name: Llama Platform Agent Data Indexes API
  slug: open-llamaparse-indexes-api
- collection_type: open
  name: Llama Platform Agent Data Job Dashboard API
  slug: open-llamaparse-job-dashboard-api
- collection_type: open
  name: Llama Platform Agent Data LlamaExtract API
  slug: open-llamaparse-llamaextract-api
- collection_type: open
  name: Llama Platform Agent Data Organizations API
  slug: open-llamaparse-organizations-api
- collection_type: open
  name: Llama Platform Agent Data Page Figures API
  slug: open-llamaparse-page-figures-api
- collection_type: open
  name: Llama Platform Agent Data Page Screenshots API
  slug: open-llamaparse-page-screenshots-api
- collection_type: open
  name: Llama Platform Agent Data Parse API
  slug: open-llamaparse-parse-api
- collection_type: open
  name: Llama Platform Agent Data Parsing API
  slug: open-llamaparse-parsing-api
- collection_type: open
  name: Llama Platform Agent Data Pipeline Data Sources API
  slug: open-llamaparse-pipeline-data-sources-api
- collection_type: open
  name: Llama Platform Agent Data Pipeline Files API
  slug: open-llamaparse-pipeline-files-api
- collection_type: open
  name: Llama Platform Agent Data Pipelines API
  slug: open-llamaparse-pipelines-api
- collection_type: open
  name: Llama Platform Agent Data Projects API
  slug: open-llamaparse-projects-api
- collection_type: open
  name: Llama Platform Agent Data Retrieval API
  slug: open-llamaparse-retrieval-api
- collection_type: open
  name: Llama Platform Agent Data Retrievers API
  slug: open-llamaparse-retrievers-api
- collection_type: open
  name: Llama Platform Agent Data Sheets API
  slug: open-llamaparse-sheets-api
- collection_type: open
  name: Llama Platform Agent Data Split API
  slug: open-llamaparse-split-api
- collection_type: open
  name: Llama Platform Agent Data Usage Metrics API
  slug: open-llamaparse-usage-metrics-api
- collection_type: open
  name: Llama Platform Agent Data V2 API
  slug: open-llamaparse-v2-api
common:
- group: other
  href: https://artifacts.apis.io/llamaparse/capabilities/llamaparse-capability-edges.yml
  title: LlamaParse Business Capability Map
  type: CapabilityMap
  url: capabilities/llamaparse-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/run-llama/llama-parse-py/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/run-llama/llama-parse-py/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/run-llama/llama-parse-py/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/run-llama/llama-parse-py/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/run-llama/llama-parse-py/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/llamaparse/overview
- group: agent
  href: https://artifacts.apis.io/llamaparse/agentic-access/llamaparse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llamaparse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/llamaparse/security/llamaparse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llamaparse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/llamaparse/authentication/llamaparse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llamaparse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.llamaindex.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.llamaindex.ai/llamaparse/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.llamaindex.ai/llamaparse/parse/guides/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-llama
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/run-llama/llama-parse-py
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/run-llama/llama-cloud-ts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/llamaindex
- group: other
  title: ''
  type: X
  url: https://twitter.com/llama_index
- group: company
  title: ''
  type: Blog
  url: https://www.llamaindex.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.llamaindex.ai/python/framework/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.llamaindex.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://llamaindex.statuspage.io/
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/llama-cloud/
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://www.npmjs.com/package/@llamaindex/llama-cloud
- group: commercial
  href: https://artifacts.apis.io/llamaparse/plans/llamaparse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llamaparse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llamaparse/rate-limits/llamaparse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llamaparse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llamaparse/finops/llamaparse-finops.yml
  title: ''
  type: FinOps
  url: finops/llamaparse-finops.yml
- group: docs
  href: https://artifacts.apis.io/llamaparse/openapi/_original/llamaparse-llamacloud-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/llamaparse-llamacloud-openapi.yml
- group: design
  href: https://artifacts.apis.io/llamaparse/vocabulary/llamaparse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llamaparse-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llamaparse/json-ld/llamaparse-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/llamaparse-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/llamaparse/terms/llamaparse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llamaparse-terms-of-service.yml
created: '2026-06-12'
description: 'LlamaParse is an enterprise document parsing and AI pipeline platform from LlamaIndex that converts complex PDFs, Office files, and 130+ document formats into LLM-ready structured outputs. The platform offers six composable products under a single API key: Parse (agentic OCR), Extract (structured data extraction), Classify, Split, Sheets, and Index. Parse supports tier-based processing from fast and cost-effective modes to advanced agentic and agentic-plus tiers that preserve tables, figures, and layout for high-fidelity RAG and document AI workflows. Developers access the platform through Python and TypeScript SDKs or directly via the LlamaCloud REST API, with EU-region hosting available.'
examples:
- key_count: 4
  name: LlamaParse Classify Job Response
  slug: llamaparse-classify-job-response
- key_count: 4
  name: LlamaParse Extract Job Request
  slug: llamaparse-extract-job-request
- key_count: 5
  name: LlamaParse Parse Upload Request
  slug: llamaparse-parse-upload-request
finops:
- has_sources: true
  method: derived
  name: LlamaParse Finops
  primary_unit: subscription
  service_category: ''
  slug: llamaparse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llamaparse.png
json_schemas:
- name: BatchJobCreateRequest
  property_count: 5
  slug: llamaparse-batchjobcreaterequest
- name: BatchJobResponse
  property_count: 17
  slug: llamaparse-batchjobresponse
- name: Body_upload_file_api_v1_parsing_upload_post
  property_count: 113
  slug: llamaparse-body-upload-file-api-v1-parsing-upload-post
- name: ClassifyJob
  property_count: 12
  slug: llamaparse-classifyjob
- name: ClassifyJobCreate
  property_count: 5
  slug: llamaparse-classifyjobcreate
- name: ClassifyJobResults
  property_count: 3
  slug: llamaparse-classifyjobresults
- name: ExtractJob
  property_count: 6
  slug: llamaparse-extractjob
- name: ExtractJobCreate
  property_count: 6
  slug: llamaparse-extractjobcreate
- name: ExtractResultset
  property_count: 4
  slug: llamaparse-extractresultset
- name: SplitCreateRequest
  property_count: 3
  slug: llamaparse-splitcreaterequest
- name: SplitJobResponse
  property_count: 11
  slug: llamaparse-splitjobresponse
- name: SplitResultResponse
  property_count: 1
  slug: llamaparse-splitresultresponse
jsonld:
- class_count: 47
  name: Llamaparse Context
  property_count: 21
  slug: llamaparse-context
layout: provider
modified: '2026-06-12'
name: LlamaParse
nav: Providers
network: true
overview: 'LlamaParse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Agent Data API, Batch Processing API, Batches API, and 30 more. Tagged areas include Document Parsing, OCR, PDF, LLM, and RAG.


  The LlamaParse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LlamaParse''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, and 25 more developer resources.'
plans:
- name: LlamaParse Plans Pricing
  plan_count: 4
  slug: llamaparse-plans-pricing
- name: LlamaParse Price Estimates
  plan_count: 0
  slug: llamaparse-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: LlamaParse Rate Limits
  slug: llamaparse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: LlamaParse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: llamaparse-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: base
      contribution: 3.58
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 44.7
    contract_governance: 23.5
    contract_quality: 59.9
    developer_ergonomics: 43.0
    discoverability: 73.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 85.0
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/llamaparse/llamaparse-2026-06-20T184622.png
security:
- kind: authentication
  name: LlamaParse Authentication
  slug: llamaparse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LlamaParse Domain Security
  slug: llamaparse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llamaparse
tags:
- Document Parsing
- OCR
- PDF
- LLM
- RAG
- Artificial Intelligence
- Document Intelligence
- Structured Data Extraction
website: https://www.llamaindex.ai/
---
