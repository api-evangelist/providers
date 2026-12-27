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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PDF Monkey Agentic Access
  operation_count: 13
  slug: pdf-monkey-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.pdfmonkey.io/api/v1
  baseurl_source: declared
  description: Endpoints for verifying API credentials and retrieving account information
  name: PDF Monkey Authentication API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current authenticated user
    question: Which user account is my API key authenticated as?
  phrasing_ops: 1
  slug: pdf-monkey-authentication-api
- baseURL: https://api.pdfmonkey.io/api/v1
  baseurl_source: declared
  description: Create, retrieve, update, delete, and list PDF documents
  name: PDF Monkey Documents API
  phrasing_intents:
  - id: createDocument
    intent: Create a PDF document from a template
    question: How do I generate a PDF from a Handlebars template and JSON data?
  - id: createDocumentSync
    intent: Generate a PDF synchronously
    question: Can I wait for a document to finish generating before my app continues?
  - id: getDocument
    intent: Get a full document with payload and logs
    question: Where can I see the full payload and generation logs for a document?
  - id: updateDocument
    intent: Update a document's properties
    question: How do I regenerate an existing document?
  - id: deleteDocument
    intent: Delete a document and its file
    question: How do I permanently remove a generated PDF document?
  - id: listDocumentCards
    intent: List lightweight document cards
    question: Which documents are ready to download in my workspace?
  - id: getDocumentCard
    intent: Check a document's generation status
    question: Has my document finished generating yet?
  phrasing_ops: 7
  slug: pdf-monkey-documents-api
- baseURL: https://api.pdfmonkey.io/api/v1
  baseurl_source: declared
  description: Manage document templates for PDF generation
  name: PDF Monkey Templates API
  phrasing_intents:
  - id: listTemplateCards
    intent: List document templates
    question: Which document templates are available in my workspace?
  - id: createTemplate
    intent: Create a document template
    question: How do I create a new document template with HTML and SCSS?
  - id: getTemplate
    intent: Get a document template
    question: What HTML, SCSS and settings does a template have?
  - id: updateTemplate
    intent: Update a document template
    question: How do I change the HTML body of an existing template?
  - id: deleteTemplate
    intent: Delete a document template
    question: How do I permanently delete a template?
  phrasing_ops: 5
  slug: pdf-monkey-templates-api
artifact_total: 21
collections:
- collection_type: open
  name: PDF Monkey Authentication API
  slug: open-pdf-monkey-authentication-api
- collection_type: open
  name: PDFMonkey Document Cards API
  slug: open-pdf-monkey-document-cards-api
- collection_type: open
  name: PDF Monkey Authentication Documents API
  slug: open-pdf-monkey-documents-api
- collection_type: open
  name: PDF Monkey Authentication Templates API
  slug: open-pdf-monkey-templates-api
- collection_type: open
  name: PDFMonkey API
  slug: open-pdfmonkey
common:
- group: agent
  href: https://artifacts.apis.io/pdf-monkey/agentic-access/pdf-monkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdf-monkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdf-monkey/security/pdf-monkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf-monkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pdf-monkey/authentication/pdf-monkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdf-monkey-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pdfmonkey.io
- group: docs
  title: ''
  type: Documentation
  url: https://pdfmonkey.io/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pdfmonkey
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pdfmonkey/
- group: company
  title: ''
  type: Blog
  url: https://www.pdfmonkey.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdfmonkey.io/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pdfmonkey.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/pdfmonkey
- group: commercial
  href: https://artifacts.apis.io/pdf-monkey/plans/pdf-monkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf-monkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdf-monkey/rate-limits/pdf-monkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdf-monkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdf-monkey/finops/pdf-monkey-finops.yml
  title: ''
  type: FinOps
  url: finops/pdf-monkey-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pdfmonkey
created: 2026-06-13
description: PDF Monkey is a PDF generation REST API that uses Handlebars templates to produce high-quality PDFs from JSON data. Developers build templates in a visual dashboard, call the API with dynamic JSON payloads, and retrieve generated documents via signed download URLs or webhooks. The service supports document management, asynchronous and synchronous generation, webhook notifications powered by Svix, fillable PDF forms, password protection, and integrations with Zapier, Make, and n8n.
examples:
- key_count: 4
  name: Create Document Sync
  slug: create-document-sync
- key_count: 4
  name: Create Document
  slug: create-document
- key_count: 4
  name: List Documents
  slug: list-documents
finops:
- has_sources: false
  method: generated
  name: PDF Monkey Finops
  primary_unit: ''
  service_category: ''
  slug: pdf-monkey-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdf-monkey.png
json_schemas:
- name: DocumentTemplate
  property_count: 20
  slug: document-template
- name: Document
  property_count: 16
  slug: document
jsonld:
- class_count: 0
  name: Pdf Monkey Context
  property_count: 0
  slug: pdf-monkey
layout: provider
modified: '2026-08-08'
name: PDF Monkey
nav: Providers
network: true
overview: 'PDF Monkey publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Documents API, and Templates API. Tagged areas include PDF, Document Generation, Templates, Handlebars, and REST API.


  The PDF Monkey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PDF Monkey''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: PDF Monkey Plans Pricing
  plan_count: 5
  slug: pdf-monkey-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: PDF Monkey Rate Limits
  slug: pdf-monkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PDF Monkey — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pdf-monkey-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 69.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pdf-monkey/pdf-monkey-2026-08-07T191719.png
security:
- kind: authentication
  name: PDF Monkey Authentication
  slug: pdf-monkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PDF Monkey Domain Security
  slug: pdf-monkey-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pdf-monkey
tags:
- PDF
- Document Generation
- Templates
- Handlebars
- REST API
- Webhook
website: https://www.pdfmonkey.io
---
