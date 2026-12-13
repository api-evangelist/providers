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
    agent_skills: platform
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: DocuPipe Agentic Access
  operation_count: 90
  slug: docupanda-agentic-access
  summary_line: 90 operations · 46 acting
api_count: 2
apis:
- description: Submit, retrieve, list, search, split, merge, bulk-download, and delete documents. DocuPipe parses files into searchable PDFs and structured page-level text, tables, and bounding boxes. Supports handw
  name: DocuPipe Documents API
  slug: docupanda-documents-api
- description: Create, edit, copy, delete, and list extraction schemas, plus AI auto-generate a schema from sample documents and retrieve schema proposals per document. Schemas define the structured JSON shape DocuP
  name: DocuPipe Schemas API
  slug: docupanda-schemas-api
- description: 'Run the agentic V3 standardization engine (or legacy V2) against documents to produce schema-compliant JSON. Retrieve results as JSON, plaintext, or XML; bulk-download as Excel or merged Excel; query '
  name: DocuPipe Standardizations API
  slug: docupanda-standardizations-api
- description: 'Classify batches of documents into a workspace-defined taxonomy. Manage the class taxonomy (add, edit, delete, list, copy classes across workspaces) and route documents to the right downstream schema '
  name: DocuPipe Classifications API
  slug: docupanda-classifications-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: Run free-form LLM analysis prompts against a single document or a batch and retrieve the resulting analysis by id. Useful for one-off Q&A, summaries, or red-flag checks that do not require a fixed ext
  name: DocuPipe Analysis API
  slug: docupanda-analysis-api
- description: Generate visual extraction reviews that highlight where each standardized field was sourced in the original document. List, update, share via presigned URL, and delete reviews. Underpins human-in-the-
  name: DocuPipe Reviews API
  slug: docupanda-reviews-api
- description: Define on-submit-document workflows that chain classification, schema selection, standardization, and review automatically when a new document is uploaded. List, update, and delete workflows.
  name: DocuPipe Workflows API
  slug: docupanda-workflows-api
- description: Inspect every job DocuPipe runs on your behalf with the credit cost it consumed. Retrieve a job by id, list jobs, bulk-delete jobs, and pull a summary count with credit breakdown for FinOps reporting.
  name: DocuPipe Jobs API
  slug: docupanda-jobs-api
- description: Register and deregister webhook endpoints to receive event-driven callbacks when documents finish processing, classifications complete, or standardizations are ready. Includes a portal-link endpoint t
  name: DocuPipe Webhooks API
  slug: docupanda-webhooks-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: Fetch the current account profile including remaining credits, plan tier, and workspace context. Pair with the Jobs API to build internal usage dashboards.
  name: DocuPipe Account API
  slug: docupanda-account-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Classification API from DocuPipe — 6 operation(s) for classification.
  name: DocuPipe Classification API
  slug: docupanda-classification-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Document API from DocuPipe — 18 operation(s) for document.
  name: DocuPipe Document API
  slug: docupanda-document-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Job API from DocuPipe — 4 operation(s) for job.
  name: DocuPipe Job API
  slug: docupanda-job-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Review API from DocuPipe — 6 operation(s) for review.
  name: DocuPipe Review API
  slug: docupanda-review-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Schema API from DocuPipe — 8 operation(s) for schema.
  name: DocuPipe Schema API
  slug: docupanda-schema-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Standardization API from DocuPipe — 19 operation(s) for standardization.
  name: DocuPipe Standardization API
  slug: docupanda-standardization-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Transformation API from DocuPipe — 6 operation(s) for transformation.
  name: DocuPipe Transformation API
  slug: docupanda-transformation-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Webhook API from DocuPipe — 5 operation(s) for webhook.
  name: DocuPipe Webhook API
  slug: docupanda-webhook-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Workflow API from DocuPipe — 5 operation(s) for workflow.
  name: DocuPipe Workflow API
  slug: docupanda-workflow-api
artifact_total: 94
common:
- group: other
  href: https://artifacts.apis.io/docupanda/capabilities/docupanda-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/docupanda-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/docupanda/agentic-access/docupanda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docupanda-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/docupanda/rules/docupanda-rules.yml
  title: ''
  type: Spectral
  url: rules/docupanda-rules.yml
- group: design
  href: https://artifacts.apis.io/docupanda/json-ld/docupanda-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docupanda-context.jsonld
- group: design
  href: https://artifacts.apis.io/docupanda/vocabulary/docupanda-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docupanda-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/docupanda/data-model/docupanda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docupanda-data-model.yml
- group: design
  href: https://artifacts.apis.io/docupanda/errors/docupanda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docupanda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docupanda/conformance/docupanda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docupanda-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docupanda/llms/docupanda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docupanda-llms.txt
- group: agent
  href: https://artifacts.apis.io/docupanda/well-known/docupanda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docupanda-well-known.yml
- group: other
  href: https://artifacts.apis.io/docupanda/hosts/docupanda-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docupanda-hosts.yml
- group: build
  href: https://artifacts.apis.io/docupanda/integrations/docupanda-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/docupanda-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docupanda/vendors/docupanda-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docupanda-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.docupipe.ai/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.docupipe.ai/changelog
- group: auth
  href: https://artifacts.apis.io/docupanda/authentication/docupanda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docupanda-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.docupipe.ai/
- group: auth
  href: https://artifacts.apis.io/docupanda/security/docupanda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docupanda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docupanda/security/docupanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docupanda-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.docupipe.ai/
- group: start
  title: ''
  type: Portal
  url: https://www.docupanda.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.docupipe.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.docupipe.ai/reference/getting-started-with-docupipe
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.docupipe.ai/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.docupipe.ai/reference/authentication
- group: docs
  title: ''
  type: APIReference
  url: https://docs.docupipe.ai/llms.txt
- group: start
  title: ''
  type: Signup
  url: https://app.docupipe.ai/
- group: start
  title: ''
  type: Login
  url: https://app.docupipe.ai/
- group: start
  title: ''
  type: Console
  url: https://app.docupipe.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.docupipe.ai/status
- group: company
  title: ''
  type: Blog
  url: https://www.docupipe.ai/blog
- group: auth
  title: ''
  type: Security
  url: https://www.docupipe.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.docupipe.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocuPanda
- group: build
  title: ''
  type: SDKs
  url: https://github.com/DocuPanda/docupanda-python-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocuPipe
- group: build
  title: ''
  type: Tools
  url: https://github.com/DocuPipe/docupipe-desktop
- group: other
  title: ''
  type: Benchmarks
  url: https://www.docupipe.ai/benchmarks/docubench
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/DocuPipe/DocuBench
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docupipe.ai/pricing
created: '2026-05-25'
description: DocuPipe (formerly DocuPanda, operated by Hoss Inc.) is an AI-powered document intelligence API that converts unstructured documents — invoices, leases, medical records, claims, contracts, bills of lading, receipts, and more — into structured JSON. The platform pairs an OCR + parsing pipeline with custom extraction schemas, an agentic standardization engine, classification, workflows, visual review, and webhooks. It publishes DocuBench, an open benchmark for schema-based extraction across 72 documents. DocuPipe lists SOC 2 Type 2 and ISO 27001, offers a HIPAA BAA, and deploys in cloud, VPC, or on-premises.
features:
- Document extraction across PDFs, images, Office docs, handwriting, tables, and checkboxes
- 60+ language support
- Custom JSON schemas with AI-assisted auto-generation from sample documents
- Agentic V3 standardization engine with legacy V2 still supported
- Document classification with workspace-defined taxonomies
- On-submit-document workflows that chain classify → schema-select → standardize → review
- Visual review with source highlighting for human-in-the-loop QA
- Natural-language query across standardized data
- Searchable PDFs with built-in OCR
- Bulk download as Excel, merged Excel, XML, OCR PDF, and original file
- Document split (AI-based) and document merge
- Webhooks via portal-link subscription management
- Per-job credit accounting via the Jobs API
- SOC 2 Type 2, ISO 27001, HIPAA, GDPR
- End-to-end encryption in transit and at rest
- Segregated workspaces, audit logs, redundancy and disaster recovery
- On-premises / VPC deployment for Enterprise
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docupanda.png
integrations:
- description: Native Make app — DocuPipe actions and triggers for the no-code automation platform with 2,000+ connected apps.
  name: Make
- description: DocuPipe Document Understanding connector for the Workato enterprise iPaaS.
  name: Workato
- description: DocuPipe for n8n — extract documents inside open-source n8n workflows.
  name: n8n
- description: DocuPipe connector for Microsoft Power Automate.
  name: Microsoft Power Automate
- description: DocuPipe integration on the Boost.space platform.
  name: Boost.space
json_schemas:
- name: AddUpdateSchemaResponse
  property_count: 4
  slug: docupanda-add-update-schema-response
- name: Analysis
  property_count: 10
  slug: docupanda-analysis
- name: AnalyzeDataRequest
  property_count: 5
  slug: docupanda-analyze-data-request
- name: AnalyzeDocumentRequest
  property_count: 4
  slug: docupanda-analyze-document-request
- name: ApplyTransformationRequest
  property_count: 3
  slug: docupanda-apply-transformation-request
- name: ApplyTransformationResponse
  property_count: 7
  slug: docupanda-apply-transformation-response
- name: AutoGenerateSchemaRequest
  property_count: 8
  slug: docupanda-auto-generate-schema-request
- name: AutoGenerateSchemaResponse
  property_count: 6
  slug: docupanda-auto-generate-schema-response
- name: ClassAddRequest
  property_count: 2
  slug: docupanda-class-add-request
- name: ClassCopyRequest
  property_count: 2
  slug: docupanda-class-copy-request
- name: ClassObject
  property_count: 4
  slug: docupanda-class-object
- name: ClassifyBatchRequest
  property_count: 8
  slug: docupanda-classify-batch-request
- name: ClassifyBatchResponse
  property_count: 6
  slug: docupanda-classify-batch-response
- name: CreateTransformationRequest
  property_count: 6
  slug: docupanda-create-transformation-request
- name: CreateWebhookEndpointRequest
  property_count: 2
  slug: docupanda-create-webhook-endpoint-request
- name: CreateWebhookEndpointResponse
  property_count: 1
  slug: docupanda-create-webhook-endpoint-response
- name: DeleteAnalysesRequest
  property_count: 1
  slug: docupanda-delete-analyses-request
- name: DeleteWebhookEndpointRequest
  property_count: 1
  slug: docupanda-delete-webhook-endpoint-request
- name: DeleteWebhookEndpointResponse
  property_count: 1
  slug: docupanda-delete-webhook-endpoint-response
- name: DeletionResponse
  property_count: 1
  slug: docupanda-deletion-response
- name: Document
  property_count: 20
  slug: docupanda-document
- name: EditClassRequest
  property_count: 3
  slug: docupanda-edit-class-request
- name: EditSchemaRequest
  property_count: 4
  slug: docupanda-edit-schema-request
- name: GetAccountResponse
  property_count: 16
  slug: docupanda-get-account-response
- name: JobStandardize
  property_count: 25
  slug: docupanda-job-standardize
- name: JobTransformationAuthoring
  property_count: 25
  slug: docupanda-job-transformation-authoring
- name: ListTransformationsResponse
  property_count: 1
  slug: docupanda-list-transformations-response
- name: PostAnalyzeResponse
  property_count: 3
  slug: docupanda-post-analyze-response
- name: PostSchemaRequest
  property_count: 3
  slug: docupanda-post-schema-request
- name: Review
  property_count: 17
  slug: docupanda-review
- name: Schema
  property_count: 11
  slug: docupanda-schema
- name: StandardizeV2BatchRequest
  property_count: 11
  slug: docupanda-standardize-v2-batch-request
- name: TransformationResultResponse
  property_count: 12
  slug: docupanda-transformation-result-response
- name: TransformationSummary
  property_count: 9
  slug: docupanda-transformation-summary
- name: WebhookEndpointResponse
  property_count: 8
  slug: docupanda-webhook-endpoint-response
- name: WebhookPortalResponse
  property_count: 4
  slug: docupanda-webhook-portal-response
- name: WorkflowOnSubmitDocumentRequest
  property_count: 7
  slug: docupanda-workflow-on-submit-document-request
- name: WorkflowPostResponse
  property_count: 2
  slug: docupanda-workflow-post-response
- name: Workflow
  property_count: 5
  slug: docupanda-workflow
- name: WorkflowV2RunRequest
  property_count: 2
  slug: docupanda-workflow-v2-run-request
- name: WorkflowV2RunResponse
  property_count: 4
  slug: docupanda-workflow-v2-run-response
jsonld:
- class_count: 120
  name: Docupanda Context
  property_count: 204
  slug: docupanda-context
layout: provider
modified: '2026-10-06'
name: DocuPipe
nav: Providers
network: true
overview: 'DocuPipe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Analysis API, Account API, Classification API, and 16 more. Tagged areas include Artificial Intelligence, Document Extraction, Document Intelligence, Intelligent Document Processing, and OCR.


  The DocuPipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DocuPipe''s developer surface includes support, changelog, authentication, developer portal, documentation, API reference, getting-started guide, and 33 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: DocuPipe API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: docupanda-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 26.6
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 66.3
    discoverability: 83.9
    operational_transparency: 42.9
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docupanda/docupanda-2026-06-20T180119.png
security:
- kind: authentication
  name: DocuPipe Authentication
  slug: docupanda-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DocuPipe Domain Security
  slug: docupanda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DocuPipe Trust Center
  slug: docupanda-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: docupanda
tags:
- Artificial Intelligence
- Document Extraction
- Document Intelligence
- Intelligent Document Processing
- OCR
- Document AI
use_cases:
- description: Extract structured data from invoices, bank statements, loan applications, and purchase orders.
  name: Finance
- description: Standardize medical records and insurance claims with HIPAA BAA coverage.
  name: Healthcare
- description: Parse bills of lading, shipping documents, and customs paperwork.
  name: Logistics
- description: Extract lease terms (rental amount, dates, deposits, clauses) from rental and lease agreements.
  name: Real Estate
- description: Standardize contracts and extract clause-level data for downstream review.
  name: Legal
- description: 60+ language support for multinational document pipelines.
  name: Global Operations
website: https://www.docupipe.ai/
---
