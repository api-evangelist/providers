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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: docuqueue-com Agentic Access
  operation_count: 35
  slug: docuqueue-com-agentic-access
  summary_line: 35 operations · 18 acting
api_count: 1
apis:
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Batch API from docuqueue-com — 4 operation(s) for batch.
  name: docuqueue-com Batch API
  phrasing_intents:
  - id: batch_upload_api_v1_templates__template_id__batch_upload_post
    intent: Parse a CSV or Excel file for batch generation
    question: How do I upload a spreadsheet of records to fill a template in one batch?
  - id: batch_generate_api_v1_templates__template_id__batch_generate_post
    intent: Generate PDFs from parsed batch data
    question: How do I turn parsed spreadsheet rows into PDFs with a template?
  - id: batch_status_api_v1_batch__batch_id__status_get
    intent: Check the status of a batch generation
    question: Are all the PDFs in my batch generation finished yet?
  - id: batch_download_zip_api_v1_batch__batch_id__download_zip_get
    intent: Download completed PDFs as a ZIP
    question: How do I download all the finished PDFs from a batch as one ZIP?
  phrasing_ops: 4
  slug: docuqueue-com-batch-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Conversion API from docuqueue-com — 4 operation(s) for conversion.
  name: docuqueue-com Conversion API
  phrasing_intents:
  - id: convert_urls_api_v1_convert_post
    intent: Convert URLs to PDF
    question: How do I turn a web page into a PDF?
  - id: convert_html_api_v1_convert_html_post
    intent: Convert raw HTML to a PDF
    question: How do I turn a raw HTML string into a formatted PDF?
  - id: get_status_api_v1_status__job_id__get
    intent: Check a PDF conversion job
    question: Has my PDF conversion finished?
  - id: download_pdf_api_v1_download__job_id__get
    intent: Download a generated PDF
    question: Where do I download the PDF once a conversion is done?
  phrasing_ops: 4
  slug: docuqueue-com-conversion-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Document Generation API from docuqueue-com — 1 operation(s) for document generation.
  name: docuqueue-com Document Generation API
  phrasing_intents:
  - id: create_document_api_v1_create_document_post
    intent: Generate a PDF from a template
    question: How do I turn a filled template into a PDF?
  phrasing_ops: 1
  slug: docuqueue-com-document-generation-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Forms API from docuqueue-com — 5 operation(s) for forms.
  name: docuqueue-com Forms API
  phrasing_intents:
  - id: upload_form_api_v1_forms_upload_post
    intent: Upload a fillable PDF form template
    question: How do I upload a fillable PDF so it detects form fields?
  - id: list_forms_api_v1_forms__get
    intent: List my PDF form templates
    question: Which fillable PDF forms have I uploaded?
  - id: get_form_api_v1_forms__form_id__get
    intent: Get a form template's details
    question: What field schema and mappings does a form template have?
  - id: update_form_api_v1_forms__form_id__put
    intent: Rename or remap fields on a form template
    question: How do I change the user-facing name of a form field?
  - id: delete_form_api_v1_forms__form_id__delete
    intent: Delete a form template
    question: How do I delete a fillable PDF form template?
  - id: fill_form_api_v1_forms__form_id__fill_post
    intent: Fill a PDF form with data
    question: How do I fill a PDF form with data and get the filled PDF back?
  - id: fill_form_batch_api_v1_forms__form_id__fill_batch_post
    intent: Fill many PDF forms from the same template
    question: Can I fill a batch of PDF forms from the same template at once?
  phrasing_ops: 7
  slug: docuqueue-com-forms-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Research API from docuqueue-com — 2 operation(s) for research.
  name: docuqueue-com Research API
  phrasing_intents:
  - id: view_research_deck_r__slug__get
    intent: Open a hosted research deck
    question: How do I share a research deck as a public viewer link?
  - id: research_deck_raw_api_v1_research__doc_id__raw_get
    intent: Download the raw HTML of a research deck
    question: How do I get the raw HTML behind a hosted research deck?
  phrasing_ops: 2
  slug: docuqueue-com-research-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Shared Documents API from docuqueue-com — 2 operation(s) for shared documents.
  name: docuqueue-com Shared Documents API
  phrasing_intents:
  - id: list_shared_documents_api_v1_shared_get
    intent: List my shared documents
    question: Which documents have I shared with others?
  - id: delete_shared_document_api_v1_shared__document_id__delete
    intent: Delete a shared document
    question: How do I remove a document I shared?
  phrasing_ops: 2
  slug: docuqueue-com-shared-documents-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Sharing API from docuqueue-com — 2 operation(s) for sharing.
  name: docuqueue-com Sharing API
  phrasing_intents:
  - id: view_shared_document_d__slug__get
    intent: Open a shared PDF viewer
    question: How do I open a shared document in the viewer iframe?
  - id: shared_document_raw_api_v1_shared__document_id__raw_get
    intent: Download a shared PDF
    question: Can I download the raw PDF of a shared document?
  phrasing_ops: 2
  slug: docuqueue-com-sharing-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The System API from docuqueue-com — 1 operation(s) for system.
  name: docuqueue-com System API
  phrasing_intents:
  - id: health_check_api_v1_health_get
    intent: Check API health and queue status
    question: Is the DocuQueue API up and responding?
  phrasing_ops: 1
  slug: docuqueue-com-system-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Templates API from docuqueue-com — 8 operation(s) for templates.
  name: docuqueue-com Templates API
  phrasing_intents:
  - id: create_template_api_v1_templates_post
    intent: Create an HTML Jinja2 template
    question: How do I turn an HTML page into a reusable template?
  - id: list_templates_api_v1_templates_get
    intent: List my templates
    question: Which HTML and .docx templates have I saved?
  - id: create_docx_template_api_v1_templates_docx_post
    intent: Upload a .docx template
    question: Can I upload a Word document as a template?
  - id: get_template_api_v1_templates__template_id__get
    intent: Get a template's schema
    question: What fields and schema does a template have?
  - id: update_template_api_v1_templates__template_id__put
    intent: Update a template
    question: Can I rename or change the HTML of a template?
  - id: delete_template_api_v1_templates__template_id__delete
    intent: Delete a template
    question: Can I delete a template I no longer use?
  - id: fill_template_api_v1_templates__template_id__fill_post
    intent: Fill a template and render PDF
    question: How do I turn a template into a filled PDF?
  - id: fill_template_batch_api_v1_templates__template_id__fill_batch_post
    intent: Batch fill a template into many PDFs
    question: Can I generate PDFs for a whole list of records at once?
  phrasing_ops: 11
  slug: docuqueue-com-templates-api
- baseURL: https://docuqueue.com/api/v1
  baseurl_source: declared
  description: The Upload API from docuqueue-com — 1 operation(s) for upload.
  name: docuqueue-com Upload API
  phrasing_intents:
  - id: upload_pdf_api_v1_upload_post
    intent: Upload a PDF to get a shareable link
    question: How do I upload a PDF so I can share it?
  phrasing_ops: 1
  slug: docuqueue-com-upload-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/docuqueue-com/agentic-access/docuqueue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docuqueue-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/docuqueue-com/plans/docuqueue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docuqueue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docuqueue-com/rules/docuqueue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/docuqueue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/docuqueue-com/json-ld/docuqueue-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docuqueue-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/docuqueue-com/vocabulary/docuqueue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docuqueue-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docuqueue-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docuqueue-com/data-model/docuqueue-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docuqueue-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/docuqueue-com/authentication/docuqueue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docuqueue-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/docuqueue-com/errors/docuqueue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docuqueue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docuqueue-com/conformance/docuqueue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docuqueue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docuqueue-com/llms/docuqueue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docuqueue-com-llms.txt
- group: other
  href: https://artifacts.apis.io/docuqueue-com/a2a/docuqueue-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/docuqueue-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/docuqueue-com/mcp/docuqueue-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docuqueue-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docuqueue-com/well-known/docuqueue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docuqueue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/docuqueue-com/hosts/docuqueue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docuqueue-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/docuqueue-com/packages/docuqueue-com-packages.yml
  title: ''
  type: SDKs
  url: packages/docuqueue-com-packages.yml
- group: build
  href: https://artifacts.apis.io/docuqueue-com/packages/docuqueue-com-packages.yml
  title: ''
  type: Packages
  url: packages/docuqueue-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://docuqueue.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docuqueue.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://docuqueue.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docuqueue.com/docs/mcp-setup
- group: auth
  href: https://artifacts.apis.io/docuqueue-com/security/docuqueue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docuqueue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docuqueue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docuqueue.com/docs/document-generation
- group: docs
  title: ''
  type: APIReference
  url: https://docuqueue.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://docuqueue.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docuqueue.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docuqueue.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@docuqueue.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dvcoolarun
- group: commercial
  href: https://artifacts.apis.io/docuqueue-com/terms/docuqueue-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docuqueue-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docuqueue-com/privacy/docuqueue-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docuqueue-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docuqueue-com/eligibility/docuqueue-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docuqueue-com-eligibility.yml
created: '2026-10-30'
description: DocuQueue is an AI‑powered document automation platform designed for the agent era. It offers a REST API and MCP integration that lets developers generate, fill, and batch PDFs, contracts, invoices, certificates, and other documents on demand. Built by Arun in India, the service provides a free tier with initial credits and scales with usage, targeting legal, sales, HR, real‑estate, and other enterprise workflows.
finops:
- has_sources: true
  method: derived
  name: docuqueue-com Finops
  primary_unit: ''
  service_category: ''
  slug: docuqueue-com-finops
  template: true
image: https://docuqueue.com/legal/assets/docuqueue-logo-192.png
json_schemas:
- name: BatchStatusResponse
  property_count: 8
  slug: docuqueue-com-batch-status-response
- name: ConvertResponse
  property_count: 5
  slug: docuqueue-com-convert-response
- name: CreateDocumentRequest
  property_count: 4
  slug: docuqueue-com-create-document-request
- name: CreateDocumentResponse
  property_count: 4
  slug: docuqueue-com-create-document-response
- name: FormDetailResponse
  property_count: 11
  slug: docuqueue-com-form-detail-response
- name: FormUploadResponse
  property_count: 7
  slug: docuqueue-com-form-upload-response
- name: HealthResponse
  property_count: 3
  slug: docuqueue-com-health-response
- name: SharedDocumentListResponse
  property_count: 4
  slug: docuqueue-com-shared-document-list-response
- name: TemplateResponse
  property_count: 13
  slug: docuqueue-com-template-response
- name: UploadResponse
  property_count: 6
  slug: docuqueue-com-upload-response
jsonld:
- class_count: 38
  name: Docuqueue Com Context
  property_count: 71
  slug: docuqueue-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docuqueue.com.
  name: docuqueue-com MCP Server
  slug: docuqueue-com-mcp-yml
modified: '2026-10-30'
name: docuqueue-com
nav: Providers
network: true
overview: 'docuqueue-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Batch API, Conversion API, Document Generation API, and 7 more. Tagged areas include Company, Artificial Intelligence, Document Automation, PDF, and REST API.


  The docuqueue-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  docuqueue-com''s developer surface includes authentication, changelog, engineering blog, getting-started guide, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: docuqueue-com Plans Pricing
  plan_count: 4
  slug: docuqueue-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: docuqueue-com Rate Limits
  slug: docuqueue-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: docuqueue-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: docuqueue-com-rules
score:
  band: strong
  composite: 54.6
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
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.58
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/docuqueue-com/docuqueue-com-2026-11-03T130904.png
security:
- kind: authentication
  name: docuqueue-com Authentication
  slug: docuqueue-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: docuqueue-com Domain Security
  slug: docuqueue-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: convert-urls
  slug: convert-urls
  url: https://artifacts.apis.io/docuqueue-com/skills/convert-urls.md
slug: docuqueue-com
tags:
- Company
- Artificial Intelligence
- Document Automation
- PDF
- REST API
- MCP
website: https://docuqueue.com/
---
