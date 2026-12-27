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
    pagination_ratio: partial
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
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: DocuPipe Agentic Access
  operation_count: 90
  slug: docupanda-agentic-access
  summary_line: 90 operations · 46 acting
api_count: 3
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
  phrasing_intents:
  - id: list_analyses
    intent: List data analyses
    question: Which data analyses have been performed?
  - id: delete_analyses
    intent: Delete multiple analyses
    question: Can I delete several analyses at once?
  - id: get_analysis
    intent: Retrieve an analysis
    question: What questions and answers did an analysis return?
  - id: post_analyze_data
    intent: Analyze many documents at once
    question: Can I ask questions across a whole dataset of documents?
  - id: post_analyze_document
    intent: Analyze a single document
    question: Can I ask questions about just one document?
  phrasing_ops: 5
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
  phrasing_intents:
  - id: get_account
    intent: Get my account plan and credits
    question: Which DocuPipe plan am I on and how many credits remain?
  phrasing_ops: 1
  slug: docupanda-account-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Classification API from DocuPipe — 6 operation(s) for classification.
  name: DocuPipe Classification API
  phrasing_intents:
  - id: post_add_class
    intent: Add a class to the taxonomy
    question: How do I add a new class to my document classification taxonomy?
  - id: post_edit_class
    intent: Edit an existing class
    question: Can I rename a class that documents already reference?
  - id: delete_class
    intent: Delete a class from the taxonomy
    question: How do I remove a class from my taxonomy?
  - id: list_classes
    intent: List all taxonomy classes
    question: What classes exist in my taxonomy?
  - id: post_classify_batch
    intent: Classify a batch of documents
    question: How do I classify a batch of documents against my taxonomy classes?
  - id: post_copy_classification
    intent: Copy a class to another workspace
    question: How do I duplicate a class into a different workspace?
  phrasing_ops: 6
  slug: docupanda-classification-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Document API from DocuPipe — 18 operation(s) for document.
  name: DocuPipe Document API
  phrasing_intents:
  - id: list_datasets
    intent: List my document datasets
    question: Which datasets have I submitted documents to?
  - id: post_document
    intent: Submit a document for processing
    question: How do I upload a scanned contract so DocuPipe can extract its text?
  - id: bulk_ocr_download
    intent: Download OCR PDFs in bulk
    question: Can I download many processed documents as OCR PDFs in one zip?
  - id: bulk_original_download
    intent: Download original files in bulk
    question: Can I download the original files of many documents as one zip?
  - id: post_split_document
    intent: Split a document into sections
    question: Can I split a long document into separate sections with AI?
  - id: create_presigned_upload_url
    intent: Create a browser upload URL
    question: How do I upload a file from a browser without sending it to my server first?
  - id: get_document
    intent: Get a processed document's results
    question: Where do I get the plain text and bounding boxes extracted from a document?
  - id: delete_document
    intent: Delete a document
    question: Can I delete a document I submitted by mistake?
  phrasing_ops: 20
  slug: docupanda-document-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Job API from DocuPipe — 4 operation(s) for job.
  name: DocuPipe Job API
  phrasing_intents:
  - id: get_job
    intent: Get a job's details
    question: What status is a particular job in?
  - id: delete_jobs
    intent: Delete submitted jobs
    question: Can I delete jobs I no longer need?
  - id: list_jobs
    intent: List submitted jobs
    question: Which jobs have I submitted to DocuPipe?
  - id: get_job_summary
    intent: Get a job count by type
    question: How many jobs have I submitted, and how many credits did each type use?
  - id: wait_for_jobs
    intent: Wait for jobs to finish
    question: How do I pause until several jobs are done?
  phrasing_ops: 5
  slug: docupanda-job-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Review API from DocuPipe — 6 operation(s) for review.
  name: DocuPipe Review API
  phrasing_intents:
  - id: get_standardization_review
    intent: Get a review by standardization ID
    question: How do I retrieve the review that was generated for a standardization?
  - id: post_review_batch
    intent: Generate a visual review of standardization results
    question: How do I get a visual review of the fields extracted from a standardization?
  - id: get_review_by_id
    intent: Get a review by its ID
    question: How do I fetch a review object when I already have its review ID?
  - id: get_presigned_url
    intent: Get a presigned URL for a review
    question: How do I get a link to open a review in the DocuPanda UI?
  - id: update_review
    intent: Update a review's status
    question: How do I mark a review as approved or rejected?
  - id: list_reviews
    intent: List review objects
    question: Which reviews have been created in my account?
  - id: delete_reviews
    intent: Delete review objects
    question: How do I delete a review I no longer need?
  phrasing_ops: 7
  slug: docupanda-review-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Schema API from DocuPipe — 8 operation(s) for schema.
  name: DocuPipe Schema API
  phrasing_intents:
  - id: post_schema
    intent: Add a JSON schema for document standardization
    question: How do I add a new JSON schema to standardize documents against?
  - id: post_schema_autogenerate
    intent: Generate a schema from example documents
    question: Can the AI generate a schema from a set of sample documents?
  - id: post_copy_schema
    intent: Copy a schema to another workspace
    question: How do I duplicate a schema into a workspace I administer?
  - id: post_edit_schema
    intent: Edit an existing schema
    question: Can I rename or change the guidelines of a schema I already have?
  - id: delete_schema
    intent: Delete a schema
    question: How do I delete a schema I no longer standardize documents against?
  - id: get_schema
    intent: Retrieve a schema by ID
    question: What does a specific schema contain, including its JSON schema definition?
  - id: list_schemas
    intent: List all my schemas
    question: Which schemas do I have defined?
  - id: search_schemas
    intent: Search schemas by name or ID
    question: How do I find a schema when I only remember part of its name?
  phrasing_ops: 9
  slug: docupanda-schema-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Standardization API from DocuPipe — 19 operation(s) for standardization.
  name: DocuPipe Standardization API
  phrasing_intents:
  - id: match_standardization
    intent: Match a standardization to candidates
    question: How do I match a standardization to a list of candidate records?
  - id: list_extractions
    intent: List standardization and reasoning extractions
    question: Which standardization and reasoning extractions were generated for a document?
  - id: post_query
    intent: Query standardized documents with plain language
    question: Can I ask a plain-language question to find standardized documents?
  - id: bulk_excel_download
    intent: Download standardizations as an Excel zip
    question: Can I download many standardization results as Excel files in one zip?
  - id: bulk_xml_download
    intent: Download standardizations as an XML zip
    question: Can I download standardization results as XML files in a single zip?
  - id: merged_excel_download
    intent: Merge standardizations into one Excel file
    question: Can I merge several standardization results into one Excel file?
  - id: get_standardization
    intent: Get one standardization as JSON
    question: What does a single standardized document look like as JSON?
  - id: delete_standardization
    intent: Delete one standardization
    question: How do I delete a single standardized document?
  phrasing_ops: 21
  slug: docupanda-standardization-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Transformation API from DocuPipe — 6 operation(s) for transformation.
  name: DocuPipe Transformation API
  phrasing_intents:
  - id: create_transformation
    intent: Create a transformation rule
    question: How do I reformat names or convert units on extracted data?
  - id: apply_transformations
    intent: Apply transformations to data
    question: How do I run several transformations on a CSV or JSON file in sequence?
  - id: get_document_transformation_result
    intent: Get a transformed document
    question: What does a structured document look like after transformations?
  - id: get_transformation_result
    intent: Read a standardization's transformed result
    question: Can I fetch the transformed result of a document standardization?
  - id: get_transformation
    intent: Retrieve a transformation
    question: How do I see the code of a saved transformation?
  - id: list_transformations
    intent: List saved transformations
    question: What transformations have I saved?
  phrasing_ops: 6
  slug: docupanda-transformation-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Webhook API from DocuPipe — 5 operation(s) for webhook.
  name: DocuPipe Webhook API
  phrasing_intents:
  - id: delete_endpoint
    intent: Deregister a webhook endpoint
    question: How do I stop a webhook from receiving events?
  - id: get_webhook_endpoint
    intent: Get a webhook endpoint's signing secret
    question: Where do I find the signing secret for a webhook endpoint?
  - id: list_webhook_endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are registered in my workspace?
  - id: generate_endpoint
    intent: Register a webhook endpoint
    question: How do I register a URL to receive webhook events?
  - id: get_portal_link
    intent: Get a link to the webhook portal
    question: How do I configure webhook subscriptions in the app portal?
  phrasing_ops: 5
  slug: docupanda-webhook-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Workflow API from DocuPipe — 5 operation(s) for workflow.
  name: DocuPipe Workflow API
  phrasing_intents:
  - id: run_workflow_v2
    intent: Run a workflow on documents
    question: How do I kick off a workflow on a batch of documents?
  - id: post_workflow_on_submit_document
    intent: Create a workflow that runs on submitted documents
    question: How do I make a workflow run automatically when a document is submitted?
  - id: delete_workflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer use?
  - id: update_workflow
    intent: Update an existing workflow
    question: How do I change the steps of a workflow I already created?
  - id: list_workflows
    intent: List my workflows
    question: What workflows have I created?
  phrasing_ops: 5
  slug: docupanda-workflow-api
- baseURL: https://app.docupipe.ai
  baseurl_source: declared
  description: The Health API from DocuPipe, for health.
  name: DocuPipe Health API
  slug: docupanda-health-api
artifact_total: 101
asyncapis:
- description: ''
  name: Docupanda Webhooks
  slug: docupanda-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/docupanda/rate-limits/docupanda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docupanda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docupanda/plans/docupanda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docupanda-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/docupanda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docupanda/asyncapi/docupanda-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/docupanda-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/docupanda/changelog/docupanda-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docupanda-changelog.yml
- group: other
  href: https://artifacts.apis.io/docupanda/overlays/docupanda-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/docupanda-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/docupanda/mcp/docupanda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docupanda-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docupipe.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docupipe.ai/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/docupanda/capabilities/docupanda-capability-edges.yml
  title: DocuPipe Business Capability Map
  type: X-CapabilityMap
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
  type: X-Hosts
  url: hosts/docupanda-hosts.yml
- group: build
  href: https://artifacts.apis.io/docupanda/integrations/docupanda-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/docupanda-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/docupanda/vendors/docupanda-vendors.yml
  title: ''
  type: X-Vendors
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
  title: DocuPipe (legacy domain, redirects to DocuPipe)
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
  title: llms.txt index of all API endpoints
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
  title: SOC 2 Type 2, ISO 27001, HIPAA, GDPR
  type: Compliance
  url: https://www.docupipe.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocuPanda
- group: build
  title: DocuPipe Python SDK (docupanda-python-api, published under the earlier DocuPanda organization)
  type: SDKs
  url: https://github.com/DocuPanda/docupanda-python-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocuPipe
- group: build
  title: DocuPipe Desktop (upload/download client)
  type: Tools
  url: https://github.com/DocuPipe/docupipe-desktop
- group: other
  title: DocuBench - schema-based extraction benchmark across 72 public documents
  type: Benchmarks
  url: https://www.docupipe.ai/benchmarks/docubench
- group: build
  title: DocuBench source, labels, schemas and scorer (MIT)
  type: GitHubRepository
  url: https://github.com/DocuPipe/DocuBench
- group: commercial
  title: Plans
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
mcp_servers:
- description: Remote MCP server at docs.docupipe.ai requiring an API key.
  name: DocuPipe MCP Server
  slug: docupanda-mcp-yml
modified: '2026-10-06'
name: DocuPipe
nav: Providers
network: true
overview: 'DocuPipe publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Analysis API, Account API, Classification API, and 17 more. Tagged areas include Artificial Intelligence, Document Extraction, Document Intelligence, Intelligent Document Processing, and OCR.


  The DocuPipe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DocuPipe''s developer surface includes changelog, support, authentication, developer portal, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: DocuPipe Plans Pricing
  plan_count: 4
  slug: docupanda-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: DocuPipe Rate Limits
  slug: docupanda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: DocuPipe API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 13
  slug: docupanda-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.01
  coverage:
    artifact_dirs: 34
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.8
  facets:
    access_clarity: 69.1
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 68.0
    discoverability: 90.0
    operational_transparency: 69.0
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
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
  summary_line: trust center published
skill_count: 2
skills:
- name: docupanda-create-and-retrieve-schema
  slug: docupanda-create-and-retrieve-schema
  url: https://artifacts.apis.io/docupanda/skills/docupanda-create-and-retrieve-schema.md
- name: docupanda-standardize-and-retrieve
  slug: docupanda-standardize-and-retrieve
  url: https://artifacts.apis.io/docupanda/skills/docupanda-standardize-and-retrieve.md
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
