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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Llamaindex Agentic Access
  operation_count: 42
  slug: llamaindex-agentic-access
  summary_line: 42 operations · 20 acting
api_count: 4
apis:
- description: LlamaIndex is an open-source Python framework for building LLM-powered applications including agents, RAG pipelines, and custom workflows. It provides data connectors for ingesting data from various s
  name: LlamaIndex Python Framework
  slug: python-framework
- description: LlamaIndex TypeScript is the JavaScript and TypeScript implementation of the LlamaIndex framework for building LLM-powered applications. It provides server-side TypeScript support for building agents,
  name: LlamaIndex TypeScript Framework
  slug: typescript-framework
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage data sources at the project level.
  name: llamaindex Data Sources API
  slug: llamaindex-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Create and manage extraction agents that are configured with specific schemas and extraction settings for processing documents.
  name: llamaindex Extraction Agents API
  slug: llamaindex-extraction-agents-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Run and monitor asynchronous extraction jobs that process documents through extraction agents.
  name: llamaindex Extraction Jobs API
  slug: llamaindex-extraction-jobs-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Upload, list, and manage files for use in pipelines and parsing jobs.
  name: llamaindex Files API
  slug: llamaindex-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Connect and manage external data sources for automatic document ingestion into an index.
  name: llamaindex Index Data Sources API
  slug: llamaindex-index-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage files within an index, including upload, listing, and status monitoring.
  name: llamaindex Index Files API
  slug: llamaindex-index-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Query indexed content using configurable retrieval modes and parameters.
  name: llamaindex Index Retrieval API
  slug: llamaindex-index-retrieval-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Monitor the processing status and health of an index.
  name: llamaindex Index Status API
  slug: llamaindex-index-status-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Create and manage indexes that serve as automated document ingestion pipelines with retrieval capabilities.
  name: llamaindex Indexes API
  slug: llamaindex-indexes-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Monitor and retrieve results from asynchronous parsing jobs.
  name: llamaindex Jobs API
  slug: llamaindex-jobs-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Parse documents into structured formats using AI-powered extraction. Supports multiple tiers for different quality and speed trade-offs.
  name: llamaindex Parsing API
  slug: llamaindex-parsing-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage data sinks that receive processed data from a pipeline.
  name: llamaindex Pipeline Data Sinks API
  slug: llamaindex-pipeline-data-sinks-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage data sources connected to a pipeline for automatic ingestion.
  name: llamaindex Pipeline Data Sources API
  slug: llamaindex-pipeline-data-sources-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage files associated with a specific pipeline.
  name: llamaindex Pipeline Files API
  slug: llamaindex-pipeline-files-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Monitor and manage ingestion jobs for a pipeline.
  name: llamaindex Pipeline Jobs API
  slug: llamaindex-pipeline-jobs-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Create, configure, sync, and manage document ingestion pipelines.
  name: llamaindex Pipelines API
  slug: llamaindex-pipelines-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Manage projects that organize pipelines, files, and other resources.
  name: llamaindex Projects API
  slug: llamaindex-projects-api
- baseURL: https://api.cloud.llamaindex.ai
  baseurl_source: declared
  description: Query and retrieve content from indexed pipelines.
  name: llamaindex Retrieval API
  slug: llamaindex-retrieval-api
artifact_total: 87
collections:
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources API
  slug: open-llamaindex-data-sources-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Extraction Agents API
  slug: open-llamaindex-extraction-agents-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Extraction Jobs API
  slug: open-llamaindex-extraction-jobs-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Files API
  slug: open-llamaindex-files-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Index Data Sources API
  slug: open-llamaindex-index-data-sources-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Index Files API
  slug: open-llamaindex-index-files-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Index Retrieval API
  slug: open-llamaindex-index-retrieval-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Index Status API
  slug: open-llamaindex-index-status-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Indexes API
  slug: open-llamaindex-indexes-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Jobs API
  slug: open-llamaindex-jobs-api
- collection_type: open
  name: LlamaIndex LlamaCloud API
  slug: open-llamaindex-llamacloud-api
- collection_type: open
  name: LlamaIndex LlamaCloud Index API
  slug: open-llamaindex-llamacloud-index-api
- collection_type: open
  name: LlamaIndex LlamaExtract API
  slug: open-llamaindex-llamaextract-api
- collection_type: open
  name: LlamaIndex LlamaParse API
  slug: open-llamaindex-llamaparse-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Parsing API
  slug: open-llamaindex-parsing-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Pipeline Data Sinks API
  slug: open-llamaindex-pipeline-data-sinks-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Pipeline Data Sources API
  slug: open-llamaindex-pipeline-data-sources-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Pipeline Files API
  slug: open-llamaindex-pipeline-files-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Pipeline Jobs API
  slug: open-llamaindex-pipeline-jobs-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Pipelines API
  slug: open-llamaindex-pipelines-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Projects API
  slug: open-llamaindex-projects-api
- collection_type: open
  name: LlamaIndex LlamaCloud Data Sources Retrieval API
  slug: open-llamaindex-retrieval-api
common:
- group: other
  href: https://artifacts.apis.io/llamaindex/capabilities/llamaindex-capability-edges.yml
  title: Llamaindex Business Capability Map
  type: CapabilityMap
  url: capabilities/llamaindex-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/llamaindex/rate-limits/llamaindex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llamaindex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llamaindex/finops/llamaindex-finops.yml
  title: ''
  type: FinOps
  url: finops/llamaindex-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.llamaindex.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/llamaindex/plans/llamaindex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llamaindex-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.llamaindex.ai/
- group: agent
  href: https://artifacts.apis.io/llamaindex/agentic-access/llamaindex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llamaindex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/llamaindex/security/llamaindex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llamaindex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/llamaindex/authentication/llamaindex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llamaindex-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-llama
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/llamaindex
- group: design
  href: https://artifacts.apis.io/llamaindex/json-ld/llamaindex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llamaindex-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.llamaindex.ai/blog
- group: docs
  href: https://artifacts.apis.io/llamaindex/json-schema/llamaindex-pipeline-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/llamaindex-pipeline-schema.json
- group: docs
  href: https://artifacts.apis.io/llamaindex/json-schema/llamaindex-extraction-agent-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/llamaindex-extraction-agent-schema.json
- group: docs
  href: https://artifacts.apis.io/llamaindex/json-schema/llamaindex-parse-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/llamaindex-parse-job-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.llamaindex.ai/llms.txt
description: LlamaCloud is a hosted service for document processing and search, powered by LlamaIndex.
finops:
- has_sources: true
  method: generated
  name: Llamaindex Finops
  primary_unit: ''
  service_category: AI Infrastructure
  slug: llamaindex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llamaindex.png
json_schemas:
- name: CreateExtractionAgentRequest
  property_count: 5
  slug: llamaindex-createextractionagentrequest
- name: CreateExtractionJobRequest
  property_count: 2
  slug: llamaindex-createextractionjobrequest
- name: CreateIndexRequest
  property_count: 4
  slug: llamaindex-createindexrequest
- name: CreatePipelineRequest
  property_count: 3
  slug: llamaindex-createpipelinerequest
- name: CreateProjectRequest
  property_count: 1
  slug: llamaindex-createprojectrequest
- name: DataSink
  property_count: 4
  slug: llamaindex-datasink
- name: DataSource
  property_count: 6
  slug: llamaindex-datasource
- name: DataSourceInput
  property_count: 4
  slug: llamaindex-datasourceinput
- name: LlamaIndex Extraction Agent
  property_count: 9
  slug: llamaindex-extraction-agent
- name: ExtractionAgent
  property_count: 7
  slug: llamaindex-extractionagent
- name: ExtractionJob
  property_count: 6
  slug: llamaindex-extractionjob
- name: ExtractionResult
  property_count: 2
  slug: llamaindex-extractionresult
- name: File
  property_count: 6
  slug: llamaindex-file
- name: FileExtractionResult
  property_count: 5
  slug: llamaindex-fileextractionresult
- name: Index
  property_count: 8
  slug: llamaindex-index
- name: IndexFile
  property_count: 4
  slug: llamaindex-indexfile
- name: IndexFileCounts
  property_count: 5
  slug: llamaindex-indexfilecounts
- name: IndexFileInput
  property_count: 2
  slug: llamaindex-indexfileinput
- name: IndexJob
  property_count: 5
  slug: llamaindex-indexjob
- name: LlamaIndex Parse Job
  property_count: 12
  slug: llamaindex-parse-job
- name: ParseJob
  property_count: 8
  slug: llamaindex-parsejob
- name: ParseJobCreated
  property_count: 2
  slug: llamaindex-parsejobcreated
- name: ParsePage
  property_count: 3
  slug: llamaindex-parsepage
- name: ParseRequest
  property_count: 7
  slug: llamaindex-parserequest
- name: ParseResult
  property_count: 5
  slug: llamaindex-parseresult
- name: ParseUploadRequest
  property_count: 2
  slug: llamaindex-parseuploadrequest
- name: LlamaIndex Pipeline
  property_count: 10
  slug: llamaindex-pipeline
- name: PipelineFile
  property_count: 4
  slug: llamaindex-pipelinefile
- name: PipelineFileInput
  property_count: 2
  slug: llamaindex-pipelinefileinput
- name: PipelineJob
  property_count: 5
  slug: llamaindex-pipelinejob
- name: Project
  property_count: 4
  slug: llamaindex-project
- name: RetrievalRequest
  property_count: 3
  slug: llamaindex-retrievalrequest
- name: RetrievalResponse
  property_count: 1
  slug: llamaindex-retrievalresponse
- name: RetrievalResult
  property_count: 3
  slug: llamaindex-retrievalresult
- name: UpdateExtractionAgentRequest
  property_count: 3
  slug: llamaindex-updateextractionagentrequest
json_structures:
- name: Llamaindex Structure
  property_count: 0
  slug: llamaindex-structure
jsonld:
- class_count: 0
  name: Llamaindex Context
  property_count: 9
  slug: llamaindex-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.llamaindex.ai over HTTP; 26 tools listed.
  name: Llamaindex MCP Server
  slug: llamaindex
modified: '2026-09-16'
name: Llamaindex
nav: Providers
network: true
overview: 'Llamaindex publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Data Sources API, Extraction Agents API, Extraction Jobs API, and 17 more. Tagged areas include Agents, Framework, LLM, Open Source, and RAG.


  The Llamaindex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Llamaindex''s developer surface includes pricing, authentication, engineering blog, and 14 more developer resources.'
plans:
- name: Llamaindex Plans Pricing
  plan_count: 4
  slug: llamaindex-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Llamaindex Rate Limits
  slug: llamaindex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Llamaindex — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: llamaindex-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.55
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.3
    catalog_earned_first_party: 12.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 63.1
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/llamaindex/llamaindex-2026-06-20T184621.png
security:
- kind: authentication
  name: Llamaindex Authentication
  slug: llamaindex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Llamaindex Domain Security
  slug: llamaindex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llamaindex
tags:
- Agents
- Framework
- LLM
- Open Source
- RAG
- LlamaIndex
website: https://www.llamaindex.ai/
---
