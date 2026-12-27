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
    agent_card: false
    agent_skills: false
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Nanonets Agentic Access
  operation_count: 20
  slug: nanonets-agentic-access
  summary_line: 20 operations · 16 acting
api_count: 3
apis:
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: List external integrations connected to a Nanonets account (Postgres, MySQL, MSSQL, MongoDB, and other databases) and execute generic SQL queries against them in the context of a Nanonets workflow. Us
  name: Nanonets External Integrations API
  phrasing_intents:
  - id: getExternalIntegrations
    intent: List external database integrations
    question: Which external databases are connected to my Nanonets account?
  - id: executeQuery
    intent: Run a SQL-style query against an external integration
    question: Can I run a SQL-style query against a connected database integration?
  phrasing_ops: 2
  slug: nanonets-external-integrations-api
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: Assign files to reviewers.
  name: Nanonets File Assignment API
  phrasing_intents:
  - id: assignFiles
    intent: Assign files to a reviewer
    question: How do I send several files in a model to a teammate for review?
  phrasing_ops: 1
  slug: nanonets-file-assignment-api
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: Delete a processed file.
  name: Nanonets File Delete API
  phrasing_intents:
  - id: deleteFile
    intent: Permanently delete a processed file from a model
    question: How do I permanently remove a processed file from a model?
  phrasing_ops: 1
  slug: nanonets-file-delete-api
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: Retry exports to configured downstream destinations.
  name: Nanonets File Export API
  phrasing_intents:
  - id: retryAllExports
    intent: Retry failed exports for files
    question: How do I re-export files whose initial export failed?
  phrasing_ops: 1
  slug: nanonets-file-export-api
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: Approve and unapprove files post-extraction.
  name: Nanonets File Review API
  phrasing_intents:
  - id: verifyFile
    intent: Approve a processed file
    question: How do I mark a processed image as approved?
  - id: unverifyFile
    intent: Unapprove an approved file
    question: How do I undo an approval on a file?
  phrasing_ops: 2
  slug: nanonets-file-review-api
- baseURL: https://app.nanonets.com
  baseurl_source: spec
  description: Update or add extracted field values on a file.
  name: Nanonets File Update API
  phrasing_intents:
  - id: updateFileFields
    intent: Update fields on an image-level inference
    question: How do I add or change fields on a file's image-level inference?
  phrasing_ops: 1
  slug: nanonets-file-update-api
- baseURL: https://app.nanonets.com/api/v2
  baseurl_source: spec
  description: Predict on uploaded images or image URLs against a classification model.
  name: Nanonets Image Classification Predict API
  phrasing_intents:
  - id: imageCategorizationLabelFilePost
    intent: Classify an image file
    question: How do I classify a photo with my image classification model?
  - id: imageCategorizationLabelUrlsPost
    intent: Classify images from URLs
    question: Can I classify images by their public URLs instead of uploading files?
  phrasing_ops: 2
  slug: nanonets-image-classification-predict-api
- baseURL: https://app.nanonets.com/api/v2
  baseurl_source: spec
  description: Predict on uploaded files or file URLs against a Nanonets OCR model.
  name: Nanonets OCR Predict API
  phrasing_intents:
  - id: ocrModelLabelFileByModelIdPost
    intent: Label an uploaded image file with OCR
    question: How do I send a local PDF or image to my OCR model for prediction?
  - id: ocrModelLabelFileAsyncByModelIdPost
    intent: Label an uploaded image file with OCR asynchronously
    question: Can I send a large local file to my OCR model and get results later?
  - id: ocrModelLabelUrlsByModelIdPost
    intent: Label images from public URLs with OCR
    question: How do I send a public URL of an image to my OCR model?
  - id: ocrModelLabelUrlsAsyncByModelIdPost
    intent: Label image URLs with an OCR model
    question: How do I send a batch of public image URLs to an OCR model?
  phrasing_ops: 4
  slug: nanonets-ocr-predict-api
- baseURL: https://app.nanonets.com/api/v2
  baseurl_source: spec
  description: Retrieve prediction results for a file, page, or batch.
  name: Nanonets OCR Retrieve API
  phrasing_intents:
  - id: ocrModelGetPredictionFileByFileId
    intent: Get OCR predictions for a file
    question: How do I get the OCR results for one uploaded file?
  - id: ocrModelGetPredictionFileByPageId
    intent: Get OCR predictions for one page
    question: Can I get the OCR result for just a single page of a document?
  - id: ocrModelListPredictionFiles
    intent: List OCR predictions for a date range
    question: Which documents did my OCR model process in a given timeframe?
  phrasing_ops: 3
  slug: nanonets-ocr-retrieve-api
- baseURL: https://app.nanonets.com/api/v2
  baseurl_source: spec
  description: Upload training images and train or retrain an OCR model.
  name: Nanonets OCR Train API
  phrasing_intents:
  - id: ocrModelUploadFileByModelIdPost
    intent: Upload training images to a model
    question: How do I upload local training images to a custom OCR model?
  - id: ocrModelUploadUrlsByModelIdPost
    intent: Upload training images by URL
    question: Can I upload training images for a model using public URLs?
  - id: ocrModelTrainByModelIdPost
    intent: Train or retrain an OCR model
    question: How do I train a custom OCR model after uploading training images?
  phrasing_ops: 3
  slug: nanonets-ocr-train-api
arazzos:
- description: Submit a large document for async OCR, then poll until the file-level prediction is ready.
  name: Nanonets Async OCR Predict and Poll
  slug: nanonets-async-ocr-predict-and-poll-workflow
- description: Async-predict a document by URL, poll until ready, then approve the file.
  name: Nanonets Async URL Predict Poll and Approve
  slug: nanonets-async-url-predict-poll-approve-workflow
- description: List a model's recent predictions, then approve the first unmoderated file.
  name: Nanonets Batch Review Pending Files
  slug: nanonets-batch-review-pending-files-workflow
- description: Classify an uploaded image and branch on whether a top label was predicted.
  name: Nanonets Classify Image and Branch
  slug: nanonets-classify-image-and-branch-workflow
- description: Pull a single page's prediction, correct its fields, then approve the file.
  name: Nanonets Page-Level Correct and Approve
  slug: nanonets-page-level-correct-and-approve-workflow
- description: Predict on a file, fetch the file-level result, and assign it to a reviewer.
  name: Nanonets Predict and Assign Reviewer
  slug: nanonets-predict-and-assign-reviewer-workflow
- description: Extract a document, then validate it against an external database integration.
  name: Nanonets Predict and Enrich with Database
  slug: nanonets-predict-and-enrich-with-database-workflow
- description: Predict on a file, correct its extracted fields, and retry the export.
  name: Nanonets Predict Correct and Re-export
  slug: nanonets-predict-correct-and-reexport-workflow
- description: List external integrations, pick the first one, and run a SQL-style query.
  name: Nanonets Resolve Integration and Query
  slug: nanonets-resolve-integration-and-query-workflow
- description: Run a sync OCR prediction on a small file, then approve or hold it for review.
  name: Nanonets Sync Predict and Review
  slug: nanonets-sync-predict-and-review-workflow
- description: Upload annotated local training images to an OCR model, then kick off training.
  name: Nanonets Upload Training Images and Train
  slug: nanonets-upload-training-images-and-train-workflow
- description: Add training images to an OCR model from public URLs, then start training.
  name: Nanonets Upload Training URLs and Train
  slug: nanonets-upload-training-urls-and-train-workflow
artifact_total: 116
collections:
- collection_type: postman
  name: Nanonets External Integrations API
  slug: postman-nanonets-external-integrations-api
- collection_type: postman
  name: Nanonets File Management API
  slug: postman-nanonets-file-management-api
- collection_type: postman
  name: Nanonets Image Classification API
  slug: postman-nanonets-image-classification-api
- collection_type: postman
  name: Nanonets OCR API
  slug: postman-nanonets-ocr-api
- collection_type: open
  name: Nanonets External Integrations API
  slug: open-nanonets-external-integrations-api
- collection_type: open
  name: Nanonets External Integrations File Assignment API
  slug: open-nanonets-file-assignment-api
- collection_type: open
  name: Nanonets External Integrations File Delete API
  slug: open-nanonets-file-delete-api
- collection_type: open
  name: Nanonets External Integrations File Export API
  slug: open-nanonets-file-export-api
- collection_type: open
  name: Nanonets File Management API
  slug: open-nanonets-file-management-api
- collection_type: open
  name: Nanonets External Integrations File Update API
  slug: open-nanonets-file-update-api
- collection_type: open
  name: Nanonets Image Classification API
  slug: open-nanonets-image-classification-api
- collection_type: open
  name: Nanonets External Integrations Image Classification Predict API
  slug: open-nanonets-image-classification-predict-api
- collection_type: open
  name: Nanonets OCR API
  slug: open-nanonets-ocr-api
- collection_type: open
  name: Nanonets External Integrations OCR Predict API
  slug: open-nanonets-ocr-predict-api
- collection_type: open
  name: Nanonets External Integrations OCR Retrieve API
  slug: open-nanonets-ocr-retrieve-api
- collection_type: open
  name: Nanonets External Integrations OCR Train API
  slug: open-nanonets-ocr-train-api
common:
- group: other
  href: https://artifacts.apis.io/nanonets/capabilities/nanonets-capability-edges.yml
  title: Nanonets Business Capability Map
  type: CapabilityMap
  url: capabilities/nanonets-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanonets.com/
- group: agent
  href: https://artifacts.apis.io/nanonets/agentic-access/nanonets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nanonets-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nanonets/security/nanonets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanonets-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nanonets/authentication/nanonets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nanonets-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nanonets/overview
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-async-ocr-predict-and-poll-workflow.yml
  title: Nanonets Async OCR Predict and Poll
  type: Arazzo
  url: arazzo/nanonets-async-ocr-predict-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-async-url-predict-poll-approve-workflow.yml
  title: Nanonets Async URL Predict Poll and Approve
  type: Arazzo
  url: arazzo/nanonets-async-url-predict-poll-approve-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-batch-review-pending-files-workflow.yml
  title: Nanonets Batch Review Pending Files
  type: Arazzo
  url: arazzo/nanonets-batch-review-pending-files-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-classify-image-and-branch-workflow.yml
  title: Nanonets Classify Image and Branch
  type: Arazzo
  url: arazzo/nanonets-classify-image-and-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-page-level-correct-and-approve-workflow.yml
  title: Nanonets Page-Level Correct and Approve
  type: Arazzo
  url: arazzo/nanonets-page-level-correct-and-approve-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-predict-and-assign-reviewer-workflow.yml
  title: Nanonets Predict and Assign Reviewer
  type: Arazzo
  url: arazzo/nanonets-predict-and-assign-reviewer-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-predict-and-enrich-with-database-workflow.yml
  title: Nanonets Predict and Enrich with Database
  type: Arazzo
  url: arazzo/nanonets-predict-and-enrich-with-database-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-predict-correct-and-reexport-workflow.yml
  title: Nanonets Predict Correct and Re-export
  type: Arazzo
  url: arazzo/nanonets-predict-correct-and-reexport-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-resolve-integration-and-query-workflow.yml
  title: Nanonets Resolve Integration and Query
  type: Arazzo
  url: arazzo/nanonets-resolve-integration-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-sync-predict-and-review-workflow.yml
  title: Nanonets Sync Predict and Review
  type: Arazzo
  url: arazzo/nanonets-sync-predict-and-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-upload-training-images-and-train-workflow.yml
  title: Nanonets Upload Training Images and Train
  type: Arazzo
  url: arazzo/nanonets-upload-training-images-and-train-workflow.yml
- group: design
  href: https://artifacts.apis.io/nanonets/arazzo/nanonets-upload-training-urls-and-train-workflow.yml
  title: Nanonets Upload Training URLs and Train
  type: Arazzo
  url: arazzo/nanonets-upload-training-urls-and-train-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://nanonets.com
- group: start
  title: ''
  type: Console
  url: https://app.nanonets.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nanonets.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nanonets.com/docs/nanonets-overview
- group: auth
  title: ''
  type: Authentication
  url: https://docs.nanonets.com/reference/authentication
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.nanonets.com/reference/response-code-error
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.nanonets.com/reference/how-to-handle-429-error
- group: docs
  title: Generate API Key
  type: Documentation
  url: https://docs.nanonets.com/docs/generate-api-key
- group: docs
  title: Async and Sync File Processing
  type: Documentation
  url: https://docs.nanonets.com/docs/async-and-sync-file-processing
- group: docs
  title: Supported File Formats
  type: Documentation
  url: https://docs.nanonets.com/docs/file-formats
- group: docs
  title: Languages Supported
  type: Documentation
  url: https://docs.nanonets.com/docs/language-supported
- group: design
  title: ''
  type: Webhooks
  url: https://docs.nanonets.com/docs/webhook-export
- group: company
  title: ''
  type: Blog
  url: https://nanonets.com/blog/
- group: start
  title: ''
  type: Signup
  url: https://accounts.nanonets.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.nanonets.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.nanonets.com/privacy
- group: docs
  title: Data Processing Agreement
  type: Documentation
  url: https://legal.nanonets.com/dpa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NanoNets
- group: docs
  title: Postman Workspace
  type: Documentation
  url: https://www.postman.com/nanonetsapi/nanonets
- group: docs
  title: Hugging Face — Nanonets Open Models
  type: Documentation
  url: https://huggingface.co/nanonets
- group: docs
  title: IDP Leaderboard
  type: Documentation
  url: https://www.idp-leaderboard.org/
- group: build
  title: docext (on-prem OCR-free extraction)
  type: GitHubRepository
  url: https://github.com/NanoNets/docext
- group: build
  title: docstrange (document conversion)
  type: GitHubRepository
  url: https://github.com/NanoNets/docstrange
- group: build
  title: nanoindex (agentic RAG harness)
  type: GitHubRepository
  url: https://github.com/NanoNets/nanoindex
- group: build
  title: Python client (pip)
  type: SDKs
  url: https://github.com/NanoNets/nanonets-python-client
- group: build
  title: JavaScript / Node.js
  type: SDKs
  url: https://github.com/NanoNets/nanonets-javascript
- group: build
  title: Go
  type: SDKs
  url: https://github.com/NanoNets/nanonets-go
- group: build
  title: OCR Node.js SDK
  type: SDKs
  url: https://github.com/NanoNets/ocr-js-sdk
- group: build
  title: Image Classification Node.js SDK
  type: SDKs
  url: https://github.com/NanoNets/ic-js-sdk
- group: build
  title: Object Detection Python sample
  type: CodeExamples
  url: https://github.com/NanoNets/object-detection-sample-python
- group: build
  title: Object Detection Node.js sample
  type: CodeExamples
  url: https://github.com/NanoNets/object-detection-sample-nodejs
- group: build
  title: Object Detection Go sample
  type: CodeExamples
  url: https://github.com/NanoNets/object-detection-sample-golang
- group: build
  title: Object Detection PHP sample
  type: CodeExamples
  url: https://github.com/NanoNets/object-detection-sample-php
- group: build
  title: OCR Python sample
  type: CodeExamples
  url: https://github.com/NanoNets/nanonets-ocr-sample-python
- group: build
  title: n8n nodes for Nanonets
  type: Tools
  url: https://github.com/NanoNets/n8n-nodes-nanonets
- group: commercial
  href: https://artifacts.apis.io/nanonets/plans/nanonets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nanonets-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nanonets/rate-limits/nanonets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nanonets-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nanonets/finops/nanonets-finops.yml
  title: ''
  type: FinOps
  url: finops/nanonets-finops.yml
- group: design
  href: https://artifacts.apis.io/nanonets/rules/nanonets-rules.yml
  title: ''
  type: SpectralRules
  url: rules/nanonets-rules.yml
- group: design
  href: https://artifacts.apis.io/nanonets/vocabulary/nanonets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanonets-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/nanonets/terms/nanonets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nanonets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nanonets/privacy/nanonets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanonets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanonets/eligibility/nanonets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanonets-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nanonets/ai-preferences/nanonets-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nanonets-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nanonets/data-license/nanonets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nanonets-data-license.yml
created: '2026-05-25'
description: Nanonets is a no-code document AI and OCR platform that combines a custom-model OCR API, pre-built document models (invoices, receipts, purchase orders, bills of lading, passports, driver's licenses, bank statements), image classification, and a visual workflow builder with imports, transformations, lookups, approvals, and ERP/CRM/database exports. The Nanonets OCR-3 model and the open-source docext toolkit power the IDP Leaderboard number-one ranking. Enterprise tier adds SAML SSO, SCIM, role-based access, on-prem and private-cloud deployment, HIPAA, SOC 2 Type II, and ISO 27001.
examples:
- key_count: 2
  name: Nanonets Image Classify Urls Example
  slug: nanonets-image-classify-urls-example
- key_count: 2
  name: Nanonets Ocr Predict File Example
  slug: nanonets-ocr-predict-file-example
features:
- description: Highest-accuracy OCR model on the public IDP Leaderboard, ahead of GPT-5, Gemini, and Claude.
  name: Nanonets OCR-3 model
- description: Train an extraction model from a handful of examples or even from a written field description, without large labeled datasets.
  name: Instant Learning (zero-shot) models
- description: Ready-to-use models for invoices, receipts, purchase orders, bills of lading, bank statements, passports, and driver's licenses.
  name: Pre-built document models
- description: Upload images, annotate labels and tables, train and retrain a model tied to a unique `model_id`.
  name: Custom-trained OCR models
- description: Classify incoming documents and route each to the correct extraction model and workflow.
  name: Document Classification and Routing
- description: Multi-page table parsing with per-cell bounding boxes, row/column indices, and OCR text.
  name: Table extraction
- description: Sync endpoints optimized for ≤3-page files; async endpoints for larger documents with polling by `request_file_id`.
  name: Sync and async file processing
- description: No-code visual pipeline of imports, transformations, lookups, approvals, conditional routing, and exports.
  name: Workflow builder
- description: Field- and cell-level approval rules with reviewer assignment, comments, validation status, and duplicate detection.
  name: Approval rules and review queues
- description: Custom Python blocks inside the workflow for bespoke data transformation and validation logic.
  name: Python post-processing blocks
- description: LLM-powered transformation steps for normalization, enrichment, and classification.
  name: Generative AI blocks
- description: Mask personally identifiable information before downstream export.
  name: PII Masking
- description: Per-field and per-cell confidence scores feed routing rules and human-in-the-loop review.
  name: Confidence scoring
- description: Run the Nanonets OCR stack inside customer infrastructure with the OCR Docker offering.
  name: On-prem and private cloud deployment
- description: Embed the Nanonets review experience under a customer-branded domain.
  name: White-label review and approval UI
- description: Enterprise-grade identity and lifecycle management.
  name: SAML SSO and SCIM
- description: Enterprise audit trail with SIEM-ready export.
  name: Audit logs and SIEM integration
- description: US, EU, and APAC region choices for enterprise customers.
  name: Data residency
- description: On-prem, OCR-free unstructured data extraction and benchmarking toolkit, MIT-licensed.
  name: Open-source extraction toolkit (docext)
- description: Convert any document, PDF, image, Word doc, PPT, or URL into Markdown, JSON, CSV, or HTML.
  name: Document conversion (docstrange)
- description: Tree- and graph-based reasoning harness for long-document retrieval with citations down to the pixel.
  name: Agentic RAG (nanoindex)
finops:
- has_sources: true
  method: derived
  name: Nanonets Finops
  primary_unit: run
  service_category: ''
  slug: nanonets-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nanonets.png
integrations:
- description: ERP export connector for posting extracted data.
  name: SAP
- description: Accounting export connector for invoices and bills.
  name: QuickBooks
- description: Accounting export connector and lookup data source.
  name: Xero
- description: ERP export connector.
  name: Sage
- description: ERP export connector with credential setup guide and lookup support.
  name: NetSuite
- description: Accounting export connector.
  name: Zoho Books
- description: CRM export connector for routing extracted records into Salesforce objects.
  name: Salesforce
- description: CRM destination for extracted data.
  name: HubSpot
- description: Email import and inbox-based intake.
  name: Gmail
- description: Email import action with run history.
  name: Microsoft Outlook / Email
- description: Notification and collaboration channel.
  name: Slack
- description: Notification and collaboration channel.
  name: Microsoft Teams
- description: Project management destination.
  name: Jira
- description: Project management destination.
  name: Asana
- description: Import and export connector for cloud-stored documents.
  name: Google Drive
- description: Import and export connector.
  name: Dropbox
- description: Cloud storage source.
  name: Box
- description: Import and export connector.
  name: OneDrive
- description: Import and export connector.
  name: SharePoint
- description: Lookup data source and export destination.
  name: Google Sheets
- description: Export destination.
  name: Google Docs
- description: Export destination.
  name: Microsoft Excel
- description: Export destination.
  name: Smartsheet
- description: Export destination for partner integrations.
  name: FTP server
- description: Data warehouse destination.
  name: Snowflake
- description: Payment and billing data source.
  name: Stripe
- description: Support workflow integration.
  name: Zendesk
- description: Document destination.
  name: Notion
- description: Trigger-based intake for arbitrary SaaS connections.
  name: Zapier
- description: Open-source workflow automation via `n8n-nodes-nanonets`.
  name: n8n
- description: Push extracted data to any HTTP endpoint with a documented payload structure.
  name: Webhooks
- description: External database integrations for lookups and execute-query operations.
  name: PostgreSQL / MySQL / MSSQL / MongoDB
json_schemas:
- name: Nanonets Prediction
  property_count: 15
  slug: nanonets-prediction
jsonld:
- class_count: 34
  name: Nanonets Context
  property_count: 1
  slug: nanonets-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nanonets.com over HTTP.
  name: Nanonets MCP Server
  slug: nanonets
modified: '2026-05-25'
name: Nanonets
nav: Providers
network: true
overview: 'Nanonets publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including External Integrations API, File Assignment API, File Delete API, and 7 more. Tagged areas include Artificial Intelligence, OCR, Document AI, Intelligent Document Processing, and Data Extraction.


  The Nanonets catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Nanonets'' developer surface includes authentication, developer portal, developer console, documentation, getting-started guide, engineering blog, signup flow, and 56 more developer resources.'
plans:
- name: Nanonets Plans Pricing
  plan_count: 6
  slug: nanonets-plans-pricing
- name: Nanonets Price Estimates
  plan_count: 0
  slug: nanonets-price-estimates
random_paper: 30
rate_limits:
- limit_count: 3
  name: Nanonets Rate Limits
  slug: nanonets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nanonets — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nanonets-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Nanonets API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: nanonets-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.72
  coverage:
    artifact_dirs: 34
    catalog_earned: 75.4
    catalog_earned_first_party: 12.0
    catalog_gap: 39.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 27.3
    contract_quality: 59.6
    developer_ergonomics: 68.6
    discoverability: 65.0
    operational_transparency: 19.0
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nanonets/nanonets-2026-06-20T185940.png
security:
- kind: authentication
  name: Nanonets Authentication
  slug: nanonets-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nanonets Domain Security
  slug: nanonets-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nanonets
solutions:
- description: Free tier with $200 in credits, API access, email import, cloud storage connectors, up to 3 users, and community support.
  name: Starter
- description: Volume-discount tier adding classification AI, barcode and signature detection, generative AI blocks, custom Python blocks, ERP and database integrations, AI reporting, and team-wide credit sharing.
  name: Growth
- description: Tailored pricing with SAML SSO, SCIM, RBAC, HIPAA and SOC 2 compliance, private cloud or on-prem deployment, data residency, enterprise connectors (Salesforce, SAP, Oracle), dedicated support and SLAs, audit logs, SIEM integration, and whitelabel UI.
  name: Enterprise
tags:
- Artificial Intelligence
- OCR
- Document AI
- Intelligent Document Processing
- Data Extraction
- Workflow Automation
- Computer Vision
- No-Code
use_cases:
- description: Multi-format invoice capture, 3-way matching, approval routing, and ERP posting (claimed 80% cost reduction).
  name: Accounts Payable automation
- description: Extract and reconcile purchase orders across formats and channels.
  name: Order management
- description: Bill of lading, packing list, and customs document extraction.
  name: Logistics and shipping
- description: Medical claim, EOB, and patient intake document processing under HIPAA BAA.
  name: Healthcare revenue cycle
- description: Extract obligations, parties, dates, and renewal terms from contracts.
  name: Contract analysis
- description: Insurance claim intake, FNOL document parsing, and adjudication support.
  name: Claims handling
- description: Extract W-9, tax certificate, and KYB document data for vendor master records.
  name: Vendor onboarding
- description: Driver's license, passport, and insurance card capture for identity workflows.
  name: ID and insurance verification
website: https://www.nanonets.com/
---
