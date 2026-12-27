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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: PDF.co Agentic Access
  operation_count: 68
  slug: pdf-co-agentic-access
  summary_line: 68 operations · 59 acting
api_count: 1
apis:
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Barcodes API from PDF.co — 2 operation(s) for barcodes.
  name: PDF.co Barcodes API
  phrasing_intents:
  - id: post_v1_barcode_generate
    intent: Generate a barcode image
    question: Can I generate a QR code or Code 128 barcode from text?
  - id: post_v1_barcode_read_from_url
    intent: Read barcodes from an image or PDF
    question: How do I extract QR codes from a picture on a URL?
  phrasing_ops: 2
  slug: pdf-co-barcodes-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Document, File & System API from PDF.co — 17 operation(s) for document, file & system.
  name: PDF.co Document, File & System API
  phrasing_intents:
  - id: post_v2_pdf_compress
    intent: Compress a PDF to reduce its size
    question: How do I shrink a large PDF file so it's easier to email?
  - id: post_v1_pdf_optimize
    intent: Optimize a PDF for smaller size
    question: What's the difference between PDF Optimize and PDF Compress?
  - id: post_v1_pdf_info
    intent: Read a PDF's properties and security settings
    question: What is the page count and author of a PDF?
  - id: post_v1_job_check
    intent: Check the status of a background PDF job
    question: Has my asynchronous PDF job finished processing?
  - id: get_v1_account_credit_balance
    intent: Check my PDF.co credit balance
    question: How many PDF.co credits do I have left?
  - id: post_v1_pdf_classifier
    intent: Classify a document by its content
    question: How do I automatically sort scanned invoices into folders?
  - id: post_v1_email_send
    intent: Send an email with a file attached
    question: How do I send a PDF attachment by email through the API?
  - id: post_v1_email_decode
    intent: Decode an email file into its components
    question: How do I extract the text and attachments from an email file?
  phrasing_ops: 18
  slug: pdf-co-document-file-system-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Editing API from PDF.co — 4 operation(s) for editing.
  name: PDF.co Editing API
  phrasing_intents:
  - id: post_v1_pdf_edit_add
    intent: Add text, images or forms to a PDF
    question: How do I put an image on a PDF document?
  - id: post_v1_pdf_edit_replace-text
    intent: Replace text in a PDF
    question: How do I replace every occurrence of a word in a PDF?
  - id: post_v1_pdf_edit_replace-text-with-image
    intent: Replace text with an image in a PDF
    question: Can I replace a word like 'Signature' with an image of a signature?
  - id: post_v1_pdf_edit_delete-text
    intent: Delete text from a PDF
    question: How do I remove sensitive text from a PDF?
  phrasing_ops: 4
  slug: pdf-co-editing-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Excel Conversion API from PDF.co — 6 operation(s) for excel conversion.
  name: PDF.co Excel Conversion API
  phrasing_intents:
  - id: post_v1_xls_convert_to_csv
    intent: Convert an Excel file to CSV
    question: How do I turn an uploaded Excel file into a CSV?
  - id: post_v1_xls_convert_to_json
    intent: Convert an Excel file to JSON
    question: How do I parse an Excel file into JSON?
  - id: post_v1_xls_convert_to_html
    intent: Convert an Excel file to HTML
    question: How do I render an Excel file as HTML?
  - id: post_v1_xls_convert_to_txt
    intent: Convert an Excel file to plain text
    question: How do I turn an Excel file into plain text?
  - id: post_v1_xls_convert_to_xml
    intent: Convert an Excel file to XML
    question: How do I convert an Excel file into XML?
  - id: post_v1_xls_convert_to_pdf
    intent: Convert an Excel file to PDF
    question: How do I turn an Excel file into a PDF?
  phrasing_ops: 6
  slug: pdf-co-excel-conversion-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Extraction API from PDF.co — 5 operation(s) for extraction.
  name: PDF.co Extraction API
  phrasing_intents:
  - id: post_v1_ai-invoice-parser
    intent: Extract data from an invoice with AI
    question: Can AI read invoices and return structured fields?
  - id: post_v1_pdf_documentparser
    intent: Parse a document with a template
    question: How do I extract data from a custom document layout with a template?
  - id: get_v1_documentparser_templates
    intent: List document parser templates
    question: What document parser templates do I have available?
  - id: get_v1_documentparser_templates_id
    intent: Get a document parser template
    question: What fields does a specific document parser template extract?
  - id: post_v1_pdf_attachments_extract
    intent: Extract attachments from a PDF
    question: How do I pull the files attached to a PDF?
  phrasing_ops: 5
  slug: pdf-co-extraction-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Find & Search API from PDF.co — 4 operation(s) for find & search.
  name: PDF.co Find & Search API
  phrasing_intents:
  - id: post_v1_pdf_find
    intent: Find text in a PDF and get coordinates
    question: How do I find a word in a PDF and get its coordinates?
  - id: post_v1_pdf_find_table
    intent: Find tables in a PDF with AI
    question: Can AI detect tables in a PDF and return their coordinates?
  - id: post_v1_pdf_makesearchable
    intent: Make scanned PDF text searchable with OCR
    question: How do I make a scanned PDF searchable by adding an invisible text layer?
  - id: post_v1_pdf_makeunsearchable
    intent: Make a PDF text unsearchable
    question: How do I convert a PDF into a scanned image so its text can't be searched?
  phrasing_ops: 4
  slug: pdf-co-find-search-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Forms API from PDF.co — 1 operation(s) for forms.
  name: PDF.co Forms API
  phrasing_intents:
  - id: post_v1_pdf_info_fields
    intent: Read form fields in a PDF
    question: What fillable form fields does a PDF contain?
  phrasing_ops: 1
  slug: pdf-co-forms-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The Pages API from PDF.co — 3 operation(s) for pages.
  name: PDF.co Pages API
  phrasing_intents:
  - id: post_v1_pdf_edit_delete-pages
    intent: Delete pages from a PDF
    question: How do I remove specific pages from a scanned PDF?
  - id: post_v1_pdf_edit_rotate
    intent: Rotate pages in a PDF
    question: How do I rotate certain pages in a PDF by a set angle?
  - id: post_v1_pdf_edit_rotate_auto
    intent: Auto-rotate scanned PDF pages with AI
    question: How do I fix the rotation of scanned pages automatically?
  phrasing_ops: 3
  slug: pdf-co-pages-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The PDF Conversion API from PDF.co — 21 operation(s) for pdf conversion.
  name: PDF.co PDF Conversion API
  phrasing_intents:
  - id: post_v1_pdf_convert_to_csv
    intent: Convert a PDF to CSV
    question: How do I turn a scanned PDF into a CSV spreadsheet with its tables?
  - id: post_v1_pdf_convert_to_json2
    intent: Convert a PDF to JSON preserving layout
    question: How do I convert a PDF to JSON with fonts, images and formatting?
  - id: post_v1_pdf_convert_to_json-meta
    intent: Convert a PDF to JSON using AI
    question: Can AI extract structured data from a PDF and return it as JSON?
  - id: post_v1_pdf_convert_to_text
    intent: Convert a PDF to plain text
    question: How do I get the plain text of a PDF with its layout preserved?
  - id: post_v1_pdf_convert_to_text-simple
    intent: Convert a PDF to text quickly
    question: Is there a fast, low-credit way to get text from a PDF?
  - id: post_v1_pdf_convert_to_xls
    intent: Convert a PDF to Excel (.xls)
    question: How do I convert a PDF to an older Excel .xls file?
  - id: post_v1_pdf_convert_to_xlsx
    intent: Convert a PDF to Excel (.xlsx)
    question: How do I convert a PDF to the modern Excel .xlsx format?
  - id: post_v1_pdf_convert_to_xml
    intent: Convert a PDF to XML
    question: How do I convert a PDF to XML with text, tables and image positions?
  phrasing_ops: 21
  slug: pdf-co-pdf-conversion-api
- baseURL: https://api.pdf.co
  baseurl_source: spec
  description: The PDF Merging & Splitting API from PDF.co — 4 operation(s) for pdf merging & splitting.
  name: PDF.co PDF Merging & Splitting API
  phrasing_intents:
  - id: post_v1_pdf_merge
    intent: Merge PDF files into one PDF
    question: How do I combine several PDFs into one document?
  - id: post_v1_pdf_merge2
    intent: Merge PDFs, DOCs, images and ZIPs into a PDF
    question: Can I merge Word documents, Excel files or image files into a PDF?
  - id: post_v1_pdf_split
    intent: Split a PDF into page ranges
    question: How do I split a PDF into separate files for certain pages?
  - id: post_v1_pdf_split2
    intent: Split a PDF by text search
    question: Can I split a scanned PDF into sections at every occurrence of a keyword?
  phrasing_ops: 4
  slug: pdf-co-pdf-merging-splitting-api
artifact_total: 46
collections:
- collection_type: postman
  name: PDF.co Barcodes API
  slug: postman-pdf-co-barcodes-api
- collection_type: postman
  name: PDF.co Barcodes Document, File & System API
  slug: postman-pdf-co-document-file-system-api
- collection_type: postman
  name: PDF.co Barcodes Editing API
  slug: postman-pdf-co-editing-api
- collection_type: postman
  name: PDF.co Barcodes Excel Conversion API
  slug: postman-pdf-co-excel-conversion-api
- collection_type: postman
  name: PDF.co Barcodes Extraction API
  slug: postman-pdf-co-extraction-api
- collection_type: postman
  name: PDF.co Barcodes Find & Search API
  slug: postman-pdf-co-find-search-api
- collection_type: postman
  name: PDF.co Barcodes Forms API
  slug: postman-pdf-co-forms-api
- collection_type: postman
  name: PDF.co Barcodes Pages API
  slug: postman-pdf-co-pages-api
- collection_type: postman
  name: PDF.co Barcodes PDF Conversion API
  slug: postman-pdf-co-pdf-conversion-api
- collection_type: postman
  name: PDF.co Barcodes PDF Merging & Splitting API
  slug: postman-pdf-co-pdf-merging-splitting-api
- collection_type: open
  name: PDF.co Barcodes API
  slug: open-pdf-co-barcodes-api
- collection_type: open
  name: PDF.co Barcodes Document, File & System API
  slug: open-pdf-co-document-file-system-api
- collection_type: open
  name: PDF.co Barcodes Editing API
  slug: open-pdf-co-editing-api
- collection_type: open
  name: PDF.co Barcodes Excel Conversion API
  slug: open-pdf-co-excel-conversion-api
- collection_type: open
  name: PDF.co Barcodes Extraction API
  slug: open-pdf-co-extraction-api
- collection_type: open
  name: PDF.co Barcodes Find & Search API
  slug: open-pdf-co-find-search-api
- collection_type: open
  name: PDF.co Barcodes Forms API
  slug: open-pdf-co-forms-api
- collection_type: open
  name: PDF.co Barcodes Pages API
  slug: open-pdf-co-pages-api
- collection_type: open
  name: PDF.co Barcodes PDF Conversion API
  slug: open-pdf-co-pdf-conversion-api
- collection_type: open
  name: PDF.co Barcodes PDF Merging & Splitting API
  slug: open-pdf-co-pdf-merging-splitting-api
- collection_type: open
  name: PDF.co API
  slug: open-pdf-co
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdf.co/pricing
- group: company
  title: ''
  type: Website
  url: https://www.pdf.co/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pdfco/overview
- group: agent
  href: https://artifacts.apis.io/pdf-co/agentic-access/pdf-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdf-co-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdf-co/security/pdf-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pdf-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pdf-co/security/pdf-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf-co-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pdf-co/authentication/pdf-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdf-co-authentication.yml
- group: start
  title: PDF.co Home
  type: Portal
  url: https://pdf.co
- group: docs
  title: PDF.co Docs
  type: Documentation
  url: https://docs.pdf.co
- group: docs
  title: PDF.co API Reference
  type: Documentation
  url: https://docs.pdf.co/api-reference
- group: docs
  title: PDF.co OpenAPI Spec
  type: OpenAPI
  url: https://docs.pdf.co/openapi.json
- group: start
  title: Sign Up
  type: Signup
  url: https://app.pdf.co/signup
- group: start
  title: PDF.co Dashboard
  type: Login
  url: https://app.pdf.co/account/dashboard
- group: commercial
  title: Pricing
  type: Pricing
  url: https://pdf.co/pricing
- group: operate
  title: Support
  type: Support
  url: https://support.pdf.co/en
- group: docs
  title: Integrations
  type: Documentation
  url: https://pdf.co/integrations
- group: build
  title: PDF.co GitHub
  type: GitHub
  url: https://github.com/pdfdotco
- group: build
  title: API Code Samples
  type: SourceCode
  url: https://github.com/pdfdotco/pdf-co-api-samples
- group: docs
  title: PDF.co MCP Server
  type: Documentation
  url: https://github.com/pdfdotco/pdfco-mcp
- group: build
  title: PDF.co n8n Node
  type: Plugin
  url: https://github.com/pdfdotco/n8n-nodes-pdfco
- group: company
  title: Blog
  type: Blog
  url: https://pdf.co/resources/blog
- group: docs
  title: Tutorials
  type: Documentation
  url: https://pdf.co/tutorials
- group: auth
  title: Security
  type: Security
  url: https://docs.pdf.co/knowledgebase/security
- group: commercial
  title: Terms
  type: TermsOfService
  url: https://pdf.co/terms
- group: commercial
  title: Privacy
  type: Privacy
  url: https://pdf.co/privacy
- group: auth
  title: Authentication
  type: Authentication
  url: https://docs.pdf.co/api-reference/authentication
- group: design
  title: Webhooks and Callbacks
  type: Webhooks
  url: https://docs.pdf.co/glossary/webhook-and-callbacks
- group: company
  title: About PDF.co
  type: About
  url: https://pdf.co/about
- group: commercial
  href: https://artifacts.apis.io/pdf-co/plans/pdf-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdf-co/rate-limits/pdf-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdf-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdf-co/finops/pdf-co-finops.yml
  title: ''
  type: FinOps
  url: finops/pdf-co-finops.yml
- group: other
  href: https://artifacts.apis.io/pdf-co/compliance/pdf-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pdf-co-compliance.yml
created: '2026-05-25'
description: PDF.co is a document-automation API for PDFs. It covers conversion to and from PDF, extraction and parsing of text, tables, invoices and forms, OCR, barcodes, editing, merging and splitting, searching and file management.
examples:
- key_count: 2
  name: PDF.co Ai Invoice Parser Example
  slug: pdf-co-ai-invoice-parser-example
- key_count: 2
  name: PDF.co Pdf To Json Example
  slug: pdf-co-pdf-to-json-example
finops:
- has_sources: true
  method: derived
  name: PDF.co Finops
  primary_unit: credits
  service_category: ''
  slug: pdf-co-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdf-co.png
json_schemas:
- name: PDF.co AI Invoice Parser Request
  property_count: 7
  slug: pdf-co-ai-invoice-parser
- name: PDF.co Document Parser Request
  property_count: 12
  slug: pdf-co-document-parser
- name: PDF.co Job Status
  property_count: 8
  slug: pdf-co-job-status
jsonld:
- class_count: 0
  name: Pdf Co Context
  property_count: 9
  slug: pdf-co-context
layout: provider
modified: '2026-09-15'
name: PDF.co
nav: Providers
network: true
overview: 'PDF.co publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Barcodes API, Document, File & System API, Editing API, and 7 more. Tagged areas include PDF, Document Automation, Artificial Intelligence, OCR, and Invoice Parsing.


  The PDF.co catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PDF.co''s developer surface includes pricing, authentication, developer portal, documentation, signup flow, support, GitHub presence, and 25 more developer resources.'
plans:
- name: PDF.co Plans Pricing
  plan_count: 6
  slug: pdf-co-plans-pricing
- name: PDF.co Price Estimates
  plan_count: 0
  slug: pdf-co-price-estimates
random_paper: 9
rate_limits:
- limit_count: 0
  name: PDF.co Rate Limits
  slug: pdf-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PDF.co — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: pdf-co-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.3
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
    base: 49.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.7
    catalog_earned_first_party: 12.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 9.8
    contract_quality: 66.7
    developer_ergonomics: 38.4
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdf-co/pdf-co-2026-06-20T191516.png
security:
- kind: authentication
  name: PDF.co Authentication
  slug: pdf-co-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PDF.co Domain Security
  slug: pdf-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PDF.co Trust Center
  slug: pdf-co-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: pdf-co
tags:
- PDF
- Document Automation
- Artificial Intelligence
- OCR
- Invoice Parsing
- Document Parsing
- Conversion
- Forms
- Barcodes
- E-Signature
website: https://www.pdf.co/
---
