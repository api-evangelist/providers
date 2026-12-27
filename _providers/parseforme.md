---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.parseforme.com/v1
  baseurl_source: declared
  description: The webhooks API from ParseForMe — 4 operation(s) for webhooks.
  name: ParseForMe Webhooks API
  phrasing_intents:
  - id: V1WebhooksController_create
    intent: Register a webhook endpoint
    question: How do I get ParseForMe to send parsed document data to my server?
  - id: V1WebhooksController_list
    intent: List webhook endpoints
    question: Which webhook endpoints are registered in my workspace?
  - id: V1WebhooksController_remove
    intent: Delete a webhook endpoint
    question: How do I stop webhook deliveries to a URL?
  - id: V1WebhooksController_rotate
    intent: Rotate a webhook signing secret
    question: Can I rotate a webhook's signing secret without downtime?
  - id: V1WebhooksController_test
    intent: Send a test event to a webhook
    question: Can I send a test parsed document event to my webhook?
  phrasing_ops: 5
  slug: parseforme-webhooks-api
- baseURL: https://api.parseforme.com/v1
  baseurl_source: declared
  description: The Document Types API from ParseForMe — 1 operation(s) for document types.
  name: ParseForMe Document Types API
  phrasing_intents:
  - id: V1CatalogController_documentTypes
    intent: List document types and their fields
    question: Which document types can I extract fields from?
  phrasing_ops: 1
  slug: parseforme-document-types-api
- baseURL: https://api.parseforme.com/v1
  baseurl_source: declared
  description: The Documents API from ParseForMe — 3 operation(s) for documents.
  name: ParseForMe Documents API
  slug: parseforme-documents-api
- baseURL: https://api.parseforme.com/v1
  baseurl_source: declared
  description: The Me API from ParseForMe — 1 operation(s) for me.
  name: ParseForMe Me API
  phrasing_intents:
  - id: V1MeController_me
    intent: Check my workspace and token balance
    question: Which ParseForMe workspace is my API key tied to?
  phrasing_ops: 1
  slug: parseforme-me-api
- baseURL: https://api.parseforme.com/v1
  baseurl_source: declared
  description: The Meta API from ParseForMe — 1 operation(s) for meta.
  name: ParseForMe Meta API
  phrasing_intents:
  - id: V1CatalogController_meta
    intent: Get callback addresses for webhooks
    question: Which IP addresses do ParseForMe webhooks come from?
  phrasing_ops: 1
  slug: parseforme-meta-api
artifact_total: 16
asyncapis:
- description: ''
  name: Parseforme Webhooks
  slug: parseforme-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.parseforme.com/
- group: auth
  href: https://artifacts.apis.io/parseforme/security/parseforme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parseforme-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parseforme/authentication/parseforme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parseforme-authentication.yml
- group: agent
  href: https://artifacts.apis.io/parseforme/well-known/parseforme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parseforme-well-known.yml
- group: agent
  href: https://artifacts.apis.io/parseforme/llms/parseforme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parseforme-llms.txt
- group: build
  href: https://artifacts.apis.io/parseforme/packages/parseforme-packages.yml
  title: ''
  type: Packages
  url: packages/parseforme-packages.yml
- group: other
  href: https://artifacts.apis.io/parseforme/overlays/parseforme-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parseforme-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/parseforme/conformance/parseforme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parseforme-conformance.yml
- group: design
  href: https://artifacts.apis.io/parseforme/errors/parseforme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parseforme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parseforme/lifecycle/parseforme-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parseforme-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parseforme/conventions/parseforme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parseforme-conventions.yml
- group: design
  href: https://artifacts.apis.io/parseforme/conventions/parseforme-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parseforme-conventions.yml
- group: design
  href: https://artifacts.apis.io/parseforme/data-model/parseforme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parseforme-data-model.yml
- group: design
  href: https://artifacts.apis.io/parseforme/asyncapi/parseforme-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parseforme-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/parseforme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/parseforme/sandbox/parseforme-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parseforme-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/parseforme/plans/parseforme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parseforme-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parseforme/rate-limits/parseforme-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parseforme-rate-limits.yml
- group: other
  title: ''
  type: ContentSignal
  url: https://parseforme.com/robots.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://parseforme.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://parseforme.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parseforme.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parseforme.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://parseforme.com/blog
- group: operate
  title: ''
  type: Support
  url: https://parseforme.com/contact
- group: commercial
  href: https://artifacts.apis.io/parseforme/terms/parseforme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parseforme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parseforme/privacy/parseforme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parseforme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parseforme/eligibility/parseforme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parseforme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parseforme/ai-preferences/parseforme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parseforme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parseforme/data-license/parseforme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parseforme-data-license.yml
created: '2026-09-03'
description: A document-parsing / intelligent-document-processing service that converts PDFs, scans and photos (invoices, bank statements, receipts, resumes, purchase orders, shipping docs, utility bills, payslips) into typed, confidence-scored fields, exportable to JSON/CSV/XLSX/Google Sheets or driven via REST.
finops:
- has_sources: true
  method: derived
  name: ParseForMe Finops
  primary_unit: tokens (1 token = 1 page)
  service_category: ''
  slug: parseforme-finops
  template: false
image: https://parseforme.com/opengraph-image.png
layout: provider
modified: '2026-09-03'
name: ParseForMe
nav: Providers
network: true
overview: 'ParseForMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Webhooks API, Document Types API, Documents API, and 2 more. Tagged areas include Document Parsing, OCR, Data Extraction, Document AI, and Intelligent Document Processing.


  The ParseForMe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ParseForMe''s developer surface includes authentication, sandbox, pricing, signup flow, engineering blog, support, and 24 more developer resources.'
plans:
- name: ParseForMe Plans Pricing
  plan_count: 4
  slug: parseforme-plans-pricing
- name: ParseForMe Price Estimates
  plan_count: 0
  slug: parseforme-price-estimates
random_paper: 36
rate_limits:
- limit_count: 5
  name: ParseForMe Rate Limits
  slug: parseforme-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ParseForMe API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: parseforme-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 57.4
    developer_ergonomics: 43.6
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 53.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parseforme/parseforme-2026-10-11T112357.png
security:
- kind: authentication
  name: ParseForMe Authentication
  slug: parseforme-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ParseForMe Domain Security
  slug: parseforme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Parse a document and read back its fields
  slug: parseforme-parse-a-document
  url: https://artifacts.apis.io/parseforme/skills/parseforme-parse-a-document.md
- name: Poll for parsed documents and export them
  slug: parseforme-poll-and-export
  url: https://artifacts.apis.io/parseforme/skills/parseforme-poll-and-export.md
- name: Receive parse results by webhook
  slug: parseforme-receive-webhooks
  url: https://artifacts.apis.io/parseforme/skills/parseforme-receive-webhooks.md
slug: parseforme
tags:
- Document Parsing
- OCR
- Data Extraction
- Document AI
- Intelligent Document Processing
- Invoices
- Bank Statements
- Receipts
- Resume
- PDF
- Webhook
- REST
website: https://www.parseforme.com/
---
