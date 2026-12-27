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
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Mindee Agentic Access
  operation_count: 13
  slug: mindee-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 6
apis:
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: Extract structured fields from invoices, receipts, IDs, passports, resumes, bank statements, and any other document type via Mindee's configurable extraction models. Enqueue a file at POST /v2/inferen
  name: Mindee Extraction API
  phrasing_intents:
  - id: Enqueue_Extraction_Product_Inference_v2_products_extraction_enqueue_post
    intent: Send a file to a products extraction model
    question: How do I send a scanned receipt to a products extraction model for parsing?
  - id: Enqueue_Extraction_Product_Inference_v2_inferences_enqueue_post
    intent: Send a file to an extraction inference queue
    question: Can I queue a document for an extraction inference without a products model?
  - id: Get_Extraction_Product_Result_v2_products_extraction_results__inference_id__get
    intent: Get a products extraction inference result
    question: Where do I fetch the parsed data from a products extraction inference?
  - id: Get_Extraction_Product_Result_v2_inferences__inference_id__get
    intent: Get an extraction inference result
    question: How do I retrieve the result of any completed extraction inference?
  phrasing_ops: 4
  slug: mindee-extraction-api
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: 'Classify documents into predefined categories so they can be routed to the appropriate downstream extraction model. Enqueue at POST /v2/products/classification/enqueue and retrieve the label from GET '
  name: Mindee Classification API
  phrasing_intents:
  - id: Enqueue_Classification_Product_Inference_v2_products_classification_enqueue_post
    intent: Classify a document with a classification model
    question: How do I send a document to a classification model for processing?
  - id: Get_classification_Product_Result_v2_products_classification_results__inference_id__get
    intent: Get a completed classification inference result
    question: Where do I fetch the result of a classification inference I queued?
  phrasing_ops: 2
  slug: mindee-classification-api
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: Detect, isolate, and crop the document area inside a larger scanned image. Useful for cleaning up phone-captured documents prior to classification or extraction. Async enqueue/results pattern at /v2/p
  name: Mindee Crop API
  phrasing_intents:
  - id: Enqueue_Crop_Product_Inference_v2_products_crop_enqueue_post
    intent: Crop an image for a model
    question: How do I send an image to a crop model for processing?
  - id: Get_Crop_Product_Result_v2_products_crop_results__inference_id__get
    intent: Get a crop inference result
    question: How do I fetch the cropped result of a crop inference?
  phrasing_ops: 2
  slug: mindee-crop-api
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: Run full-page optical character recognition on a document and return the raw text plus bounding polygons. Enqueue at POST /v2/products/ocr/enqueue and retrieve the OCR payload from GET /v2/products/oc
  name: Mindee OCR API
  phrasing_intents:
  - id: Enqueue_OCR_Product_Inference_v2_products_ocr_enqueue_post
    intent: Send a file for OCR inference
    question: How do I send a scanned document to be processed by an OCR model?
  - id: Get_OCR_Product_Result_v2_products_ocr_results__inference_id__get
    intent: Get OCR inference results
    question: How do I fetch the results of an OCR inference I queued?
  phrasing_ops: 2
  slug: mindee-ocr-api
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: Split a multi-document PDF or image batch into individual documents that can each be classified and extracted independently. Async enqueue/results pattern at /v2/products/split/.
  name: Mindee Split API
  phrasing_intents:
  - id: Enqueue_Split_Product_Inference_v2_products_split_enqueue_post
    intent: Send a file to a split utility inference
    question: How do I send a document to a split utility so it picks the right model?
  - id: Get_Split_Product_Result_v2_products_split_results__inference_id__get
    intent: Get a split utility inference result
    question: How do I fetch the result of a split utility inference?
  phrasing_ops: 2
  slug: mindee-split-api
- baseURL: https://api-v2.mindee.net
  baseurl_source: spec
  description: Poll the status of asynchronous Mindee inference jobs across every Mindee model family via GET /v2/jobs/{job_id}. Jobs return Waiting, Processing, Failed, or Success states and a polling_url plus opti
  name: Mindee Jobs API
  phrasing_intents:
  - id: Get_Job_Status_v2_jobs__job_id__get
    intent: Check a classification job's status
    question: Has my document classification finished processing?
  phrasing_ops: 1
  slug: mindee-jobs-api
arazzos:
- description: Enqueue a bank statement with RAG and raw text enabled, poll until processed, then read the extracted transactions and balances.
  name: Mindee Bank Statement Extraction
  slug: mindee-bank-statement-extraction-workflow
- description: Enqueue a document for classification, poll until processed, then read the predicted document type.
  name: Mindee Classify Document Type
  slug: mindee-classify-document-type-workflow
- description: Classify an unknown document, then run extraction on the same file once the type is known, reading the parsed fields.
  name: Mindee Classify Then Extract
  slug: mindee-classify-then-extract-workflow
- description: Enqueue a document for cropping, poll until processed, then read the detected objects and their crop coordinates.
  name: Mindee Crop Document
  slug: mindee-crop-document-workflow
- description: Enqueue an arbitrary document against a custom model with raw text capture, poll until processed, then read fields and full text.
  name: Mindee Custom Document Extraction
  slug: mindee-custom-document-extraction-workflow
- description: Enqueue a publicly hosted document by URL for extraction, poll until processed, then read the extracted fields.
  name: Mindee Extract From URL
  slug: mindee-extract-from-url-workflow
- description: Enqueue an invoice for extraction, poll the job until processed, then read the extracted fields.
  name: Mindee Invoice Extraction
  slug: mindee-invoice-extraction-workflow
- description: Enqueue a document for full-page OCR, poll until processed, then read the per-page words and text content.
  name: Mindee OCR Full Text
  slug: mindee-ocr-full-text-workflow
- description: Run OCR over a document to capture its raw text, then extract structured fields from the same file, reading both outputs.
  name: Mindee OCR Then Extract
  slug: mindee-ocr-then-extract-workflow
- description: Enqueue a passport or identity document with polygon locations, poll until processed, then read the extracted holder fields.
  name: Mindee Passport and ID Extraction
  slug: mindee-passport-id-extraction-workflow
- description: Enqueue an extraction, poll the job, and branch explicitly on Processed, Processing, or Failed before reading the result.
  name: Mindee Poll Job With Failure Branch
  slug: mindee-poll-job-with-failure-branch-workflow
- description: Enqueue a receipt with confidence scoring, poll until processed, then read the extracted line items and totals.
  name: Mindee Receipt Extraction
  slug: mindee-receipt-extraction-workflow
- description: Enqueue a multi-document file for splitting, poll until processed, then read the identified document ranges.
  name: Mindee Split Multi-Document File
  slug: mindee-split-multi-document-workflow
- description: Split a multi-document file into ranges, then extract structured fields from the original file, reading splits and fields.
  name: Mindee Split Then Extract
  slug: mindee-split-then-extract-workflow
artifact_total: 61
collections:
- collection_type: postman
  name: Mindee Classification API
  slug: postman-mindee-classification-api
- collection_type: postman
  name: Mindee Crop API
  slug: postman-mindee-crop-api
- collection_type: postman
  name: Mindee Extraction API
  slug: postman-mindee-extraction-api
- collection_type: postman
  name: Mindee Jobs API
  slug: postman-mindee-jobs-api
- collection_type: postman
  name: Mindee OCR API
  slug: postman-mindee-ocr-api
- collection_type: postman
  name: Mindee Split API
  slug: postman-mindee-split-api
- collection_type: open
  name: Mindee Classification API
  slug: open-mindee-classification-api
- collection_type: open
  name: Mindee Classification Crop API
  slug: open-mindee-crop-api
- collection_type: open
  name: Mindee Classification Extraction API
  slug: open-mindee-extraction-api
- collection_type: open
  name: Mindee Classification Jobs API
  slug: open-mindee-jobs-api
- collection_type: open
  name: Mindee Classification Ocr API
  slug: open-mindee-ocr-api
- collection_type: open
  name: Mindee Classification Split API
  slug: open-mindee-split-api
common:
- group: other
  href: https://artifacts.apis.io/mindee/capabilities/mindee-capability-edges.yml
  title: Mindee Business Capability Map
  type: CapabilityMap
  url: capabilities/mindee-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindee.com/
- group: agent
  href: https://artifacts.apis.io/mindee/agentic-access/mindee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mindee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mindee/security/mindee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mindee/authentication/mindee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mindee-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mindee/overview
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-bank-statement-extraction-workflow.yml
  title: Mindee Bank Statement Extraction
  type: Arazzo
  url: arazzo/mindee-bank-statement-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-classify-document-type-workflow.yml
  title: Mindee Classify Document Type
  type: Arazzo
  url: arazzo/mindee-classify-document-type-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-classify-then-extract-workflow.yml
  title: Mindee Classify Then Extract
  type: Arazzo
  url: arazzo/mindee-classify-then-extract-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-crop-document-workflow.yml
  title: Mindee Crop Document
  type: Arazzo
  url: arazzo/mindee-crop-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-custom-document-extraction-workflow.yml
  title: Mindee Custom Document Extraction
  type: Arazzo
  url: arazzo/mindee-custom-document-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-extract-from-url-workflow.yml
  title: Mindee Extract From URL
  type: Arazzo
  url: arazzo/mindee-extract-from-url-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-invoice-extraction-workflow.yml
  title: Mindee Invoice Extraction
  type: Arazzo
  url: arazzo/mindee-invoice-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-ocr-full-text-workflow.yml
  title: Mindee OCR Full Text
  type: Arazzo
  url: arazzo/mindee-ocr-full-text-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-ocr-then-extract-workflow.yml
  title: Mindee OCR Then Extract
  type: Arazzo
  url: arazzo/mindee-ocr-then-extract-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-passport-id-extraction-workflow.yml
  title: Mindee Passport and ID Extraction
  type: Arazzo
  url: arazzo/mindee-passport-id-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-poll-job-with-failure-branch-workflow.yml
  title: Mindee Poll Job With Failure Branch
  type: Arazzo
  url: arazzo/mindee-poll-job-with-failure-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-receipt-extraction-workflow.yml
  title: Mindee Receipt Extraction
  type: Arazzo
  url: arazzo/mindee-receipt-extraction-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-split-multi-document-workflow.yml
  title: Mindee Split Multi-Document File
  type: Arazzo
  url: arazzo/mindee-split-multi-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/mindee/arazzo/mindee-split-then-extract-workflow.yml
  title: Mindee Split Then Extract
  type: Arazzo
  url: arazzo/mindee-split-then-extract-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://mindee.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mindee.com
- group: start
  title: Quick Start
  type: GettingStarted
  url: https://docs.mindee.com/getting-started/quick-start
- group: docs
  title: API Overview
  type: Documentation
  url: https://docs.mindee.com/integrations/api-overview
- group: auth
  title: API Keys
  type: Authentication
  url: https://docs.mindee.com/integrations/api-keys
- group: design
  title: Webhooks
  type: Webhooks
  url: https://docs.mindee.com/integrations/webhooks
- group: docs
  title: Polling for Results
  type: Documentation
  url: https://docs.mindee.com/integrations/polling-for-results
- group: design
  title: Problem Database
  type: ErrorCodes
  url: https://docs.mindee.com/integrations/problem-database
- group: operate
  title: Technical Limitations
  type: RateLimits
  url: https://docs.mindee.com/integrations/technical-limitations
- group: docs
  title: Response Times
  type: Documentation
  url: https://docs.mindee.com/integrations/response-times
- group: docs
  title: Mindee V2 OpenAPI
  type: OpenAPI
  url: https://api-v2.mindee.net/openapi.json
- group: start
  title: Mindee Platform
  type: Signup
  url: https://app.mindee.com
- group: auth
  title: API Keys Console
  type: Authentication
  url: https://app.mindee.com/api-keys
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mindee.com
- group: commercial
  title: Pricing
  type: Pricing
  url: https://mindee.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mindee.com/blog
- group: company
  title: ''
  type: AboutUs
  url: https://mindee.com/about
- group: company
  title: ''
  type: Careers
  url: https://mindee.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://mindee.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mindee
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mindee_official
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mindee
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-python
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-nodejs
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-java
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-php
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-ruby
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/mindee/mindee-api-dotnet
- group: build
  title: React Computer Vision SDK
  type: SDKs
  url: https://github.com/mindee/react-mindee-js
- group: build
  title: Vue Computer Vision SDK
  type: SDKs
  url: https://github.com/mindee/vue-mindee-js
- group: other
  title: docTR (Open-source OCR)
  type: OpenSource
  url: https://github.com/mindee/doctr
- group: build
  title: Zapier Integration
  type: Integrations
  url: https://github.com/mindee/integration-zapier
- group: build
  title: Microsoft Flow Integration
  type: Integrations
  url: https://github.com/mindee/integration-microsoft-flow
- group: docs
  title: Platform Documentation Repository
  type: Documentation
  url: https://github.com/mindee/platform-docs
- group: commercial
  href: https://artifacts.apis.io/mindee/plans/mindee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mindee/rate-limits/mindee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mindee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mindee/finops/mindee-finops.yml
  title: ''
  type: FinOps
  url: finops/mindee-finops.yml
- group: design
  href: https://artifacts.apis.io/mindee/vocabulary/mindee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mindee/rules/mindee-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mindee-rules.yml
created: '2026-05-25'
description: Mindee is a document parsing and intelligent document processing platform. Its REST API (api-v2.mindee.net) provides asynchronous inference across five model families — Extraction, Classification, Crop, OCR, and Split — plus a unified Jobs endpoint for polling. Mindee ships prebuilt models for invoices, receipts, passports, IDs, resumes, bank statements, and barcodes, along with customer-configurable extraction models with their own Data Schemas. Native SDKs cover Python, Node.js, Java, PHP, Ruby, and .NET, and front-end vision SDKs cover React and Vue. Mindee also stewards the open-source docTR OCR library.
examples:
- key_count: 2
  name: Mindee Extraction Enqueue Example
  slug: mindee-extraction-enqueue-example
- key_count: 2
  name: Mindee Extraction Result Example
  slug: mindee-extraction-result-example
features:
- Async enqueue/results pattern across all Mindee models with a unified job polling endpoint
- Configurable extraction models with customer-defined Data Schemas
- Library of ready-to-use models for invoices, receipts, IDs, passports, driver's licenses, resumes, bank statements, and barcodes
- Classification, Crop, OCR, and Split utility models for full IDP pipelines
- Continuous Learning via Retrieval-Augmented Generation against a customer knowledge base
- Confidence scores and bounding polygons (Pro and higher)
- Full raw OCR text option on extraction inferences
- 100 MB file size limit; up to 200 pages per PDF
- Webhook-based result delivery in addition to polling
- Per-model and per-API-key usage insights inside the platform console
- Native SDKs for Python, Node.js, Java, PHP, Ruby, and .NET
- Front-end computer vision SDKs for React and Vue
- Open-source docTR library for self-hosted OCR
- Zapier and Microsoft Flow integrations for no-code automation
- Credit-based pricing with monthly subscription tiers and per-credit overage
finops:
- has_sources: true
  method: derived
  name: Mindee Finops
  primary_unit: credits
  service_category: ''
  slug: mindee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindee.png
json_schemas:
- name: Mindee Inference
  property_count: 1
  slug: mindee-inference
- name: Mindee Job
  property_count: 1
  slug: mindee-job
json_structures:
- name: Mindee Extraction Structure
  property_count: 1
  slug: mindee-extraction-structure
jsonld:
- class_count: 11
  name: Mindee Context
  property_count: 14
  slug: mindee-context
layout: provider
modified: '2026-05-25'
name: Mindee
nav: Providers
network: true
overview: 'Mindee is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Extraction API, Classification API, Crop API, and 3 more. Tagged areas include Document Parsing, OCR, Intelligent Document Processing, Artificial Intelligence, and Machine Learning.


  The Mindee catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mindee''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 52 more developer resources.'
plans:
- name: Mindee Plans Pricing
  plan_count: 3
  slug: mindee-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Mindee Rate Limits
  slug: mindee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mindee — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mindee-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Mindee API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 2
  slug: mindee-rules
score:
  band: developing
  composite: 53.5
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
    base: 54.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 28
    catalog_earned: 75.4
    catalog_earned_first_party: 12.0
    catalog_gap: 39.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 73.5
    developer_ergonomics: 61.6
    discoverability: 69.6
    operational_transparency: 26.2
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/mindee/mindee-2026-06-20T185555.png
security:
- kind: authentication
  name: Mindee Authentication
  slug: mindee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mindee Domain Security
  slug: mindee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindee
tags:
- Document Parsing
- OCR
- Intelligent Document Processing
- Artificial Intelligence
- Machine Learning
- Invoices
- Receipts
- IDS
- Computer Vision
website: https://www.mindee.com/
---
