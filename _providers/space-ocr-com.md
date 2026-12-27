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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: space-ocr-com Agentic Access
  operation_count: 23
  slug: space-ocr-com-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Amount API from space-ocr-com — 1 operation(s) for amount.
  name: space-ocr-com Amount API
  phrasing_intents:
  - id: getAmount
    intent: Check my account balance and quota
    question: How much OCR quota is left on my account?
  phrasing_ops: 1
  slug: space-ocr-com-amount-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Create API from space-ocr-com — 1 operation(s) for create.
  name: space-ocr-com Create API
  phrasing_intents:
  - id: postCreate
    intent: Create a folder, sheet, doc bundle or memo
    question: How do I create a new sheet inside a folder?
  phrasing_ops: 1
  slug: space-ocr-com-create-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Edit API from space-ocr-com — 1 operation(s) for edit.
  name: space-ocr-com Edit API
  phrasing_intents:
  - id: postEdit
    intent: Edit a row, column or memo on a sheet
    question: How do I change the text of a row or column on a sheet?
  phrasing_ops: 1
  slug: space-ocr-com-edit-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from space-ocr-com — 1 operation(s) for health.
  name: space-ocr-com Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: space-ocr-com-health-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Jobs API from space-ocr-com — 2 operation(s) for jobs.
  name: space-ocr-com Jobs API
  phrasing_intents:
  - id: getJobs
    intent: Poll several OCR jobs at once
    question: How do I check the status of several OCR jobs in one request?
  - id: getJobsByJobId
    intent: Check one OCR job's status
    question: Has my OCR job finished yet?
  phrasing_ops: 2
  slug: space-ocr-com-jobs-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Ocr API from space-ocr-com — 3 operation(s) for ocr.
  name: space-ocr-com Ocr API
  phrasing_intents:
  - id: postOcrFields
    intent: Extract structured fields from a scanned document
    question: How do I pull specific fields like name and address out of a scanned form?
  - id: postOcrMarkdown
    intent: Convert a scanned page to Markdown preserving layout
    question: How do I turn a scanned receipt or page into Markdown with its layout?
  - id: postOcrText
    intent: Extract plain text from a scanned image
    question: How do I get the raw text of a scanned page in reading order?
  phrasing_ops: 3
  slug: space-ocr-com-ocr-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Remove API from space-ocr-com — 1 operation(s) for remove.
  name: space-ocr-com Remove API
  phrasing_intents:
  - id: postRemove
    intent: Remove a folder, sheet or row
    question: How do I delete a folder and everything in it?
  phrasing_ops: 1
  slug: space-ocr-com-remove-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Space API from space-ocr-com — 1 operation(s) for space.
  name: space-ocr-com Space API
  phrasing_intents:
  - id: getSpace
    intent: List my MySpace tree
    question: How do I browse the folders and files in my MySpace?
  phrasing_ops: 1
  slug: space-ocr-com-space-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Upload API from space-ocr-com — 3 operation(s) for upload.
  name: space-ocr-com Upload API
  phrasing_intents:
  - id: postUpload
    intent: Upload images for OCR processing
    question: How do I upload scanned pages so they get OCR'd?
  - id: postUploadTicket
    intent: Mint an upload link for a sheet
    question: Can I give someone a short-lived link to upload documents to a sheet?
  - id: postUploadDirect
    intent: Upload files into an upload ticket
    question: How do I upload files into an upload ticket?
  - id: putUploadDirect
    intent: Upload a file as a raw body
    question: Can I upload a file with curl -T and no multipart form?
  phrasing_ops: 4
  slug: space-ocr-com-upload-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The View API from space-ocr-com — 1 operation(s) for view.
  name: space-ocr-com View API
  phrasing_intents:
  - id: getView
    intent: View the contents of an item
    question: How do I read the contents of a folder, sheet or document bundle?
  phrasing_ops: 1
  slug: space-ocr-com-view-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Webhook API from space-ocr-com — 2 operation(s) for webhook.
  name: space-ocr-com Webhook API
  phrasing_intents:
  - id: getWebhook
    intent: Get the current webhook URL
    question: What URL is my space-wide webhook sending events to?
  - id: putWebhook
    intent: Set or change the webhook URL
    question: How do I point my webhook at a new URL?
  - id: deleteWebhook
    intent: Remove the webhook configuration
    question: How do I stop webhook events from being sent?
  - id: postWebhookTest
    intent: Send a test event to the webhook
    question: Can I trigger a test event to my webhook URL?
  phrasing_ops: 4
  slug: space-ocr-com-webhook-api
- baseURL: https://api.space-ocr.com
  baseurl_source: declared
  description: The Webhooks API from space-ocr-com — 3 operation(s) for webhooks.
  name: space-ocr-com Webhooks API
  phrasing_intents:
  - id: getWebhooksDeliveries
    intent: List recent webhook deliveries
    question: Which webhooks has my OCR service delivered recently?
  - id: getWebhooksDeliveriesByDeliveryId
    intent: Get a webhook delivery's full payload
    question: What did my OCR service send in a specific webhook delivery?
  - id: postWebhooksDeliveriesByDeliveryIdRedeliver
    intent: Redeliver a failed webhook
    question: Can I resend a webhook that failed to reach my server?
  phrasing_ops: 3
  slug: space-ocr-com-webhooks-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/space-ocr-com/capabilities/space-ocr-com-capability-edges.yml
  title: space-ocr-com Business Capability Map
  type: CapabilityMap
  url: capabilities/space-ocr-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/space-ocr-com/agentic-access/space-ocr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/space-ocr-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/space-ocr-com/rate-limits/space-ocr-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/space-ocr-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/space-ocr-com/plans/space-ocr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/space-ocr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/rules/space-ocr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/space-ocr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/json-ld/space-ocr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/space-ocr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/space-ocr-com/vocabulary/space-ocr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/space-ocr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/data-model/space-ocr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/space-ocr-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/conventions/space-ocr-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/space-ocr-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/conventions/space-ocr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/space-ocr-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/space-ocr-com/authentication/space-ocr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/space-ocr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/errors/space-ocr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/space-ocr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/space-ocr-com/conformance/space-ocr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/space-ocr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/space-ocr-com/llms/space-ocr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/space-ocr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/space-ocr-com/mcp/space-ocr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/space-ocr-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/space-ocr-com/hosts/space-ocr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/space-ocr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/space-ocr-com/vendors/space-ocr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/space-ocr-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.space-ocr.com<button
- group: auth
  href: https://artifacts.apis.io/space-ocr-com/security/space-ocr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/space-ocr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://space-ocr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://space-ocr.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://space-ocr.com/api/
- group: operate
  title: ''
  type: Support
  url: https://space-ocr.com/support/
- group: company
  title: ''
  type: Blog
  url: https://space-ocr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://space-ocr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://space-ocr.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://space-ocr.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://space-ocr.com/privacy/
created: '2026-10-31'
description: 'A field extraction API with built-in verification. Send a document photo with a list of field names — one POST returns typed JSON. No training, no processor setup, no SDK. Every value carries the box / quad it was read from (coordinates come from the OCR pass, not the language model), and values that fail the cross-check come back on an explicit review list — a work list, not a bare confidence score. Measured side by side against Mistral Document AI on the same photos, same schema, same grading script: field accuracy 91.1% vs 70.0%, and 16 of 463 values moved across three runs vs 100 (8 cases over 7 documents · 463 fields · 3 runs each · August 2026).'
finops:
- has_sources: true
  method: derived
  name: space-ocr-com Finops
  primary_unit: ''
  service_category: ''
  slug: space-ocr-com-finops
  template: true
image: https://space-ocr.com/ico.svg
json_schemas:
- name: ColumnSpec
  property_count: 14
  slug: space-ocr-com-column-spec
- name: FieldSpec
  property_count: 13
  slug: space-ocr-com-field-spec
- name: OcrFieldsResponse
  property_count: 3
  slug: space-ocr-com-ocr-fields-response
- name: OcrMarkdownResponse
  property_count: 3
  slug: space-ocr-com-ocr-markdown-response
- name: OcrTextResponse
  property_count: 3
  slug: space-ocr-com-ocr-text-response
- name: UploadForm
  property_count: 3
  slug: space-ocr-com-upload-form
jsonld:
- class_count: 15
  name: Space Ocr Com Context
  property_count: 53
  slug: space-ocr-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.space-ocr.com.
  name: space-ocr-com MCP Server
  slug: space-ocr-com-mcp-yml
modified: '2026-10-31'
name: space-ocr-com
nav: Providers
network: true
overview: 'space-ocr-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Amount API, Create API, Edit API, and 9 more. Tagged areas include OCR, Artificial Intelligence, Document Processing, and Field-Extraction.


  The space-ocr-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  space-ocr-com''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: space-ocr-com Plans Pricing
  plan_count: 3
  slug: space-ocr-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: space-ocr-com Rate Limits
  slug: space-ocr-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: space-ocr-com API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: space-ocr-com-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/space-ocr-com/space-ocr-com-2026-11-03T143600.png
security:
- kind: authentication
  name: space-ocr-com Authentication
  slug: space-ocr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: space-ocr-com Domain Security
  slug: space-ocr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: space-ocr-com
tags:
- OCR
- Artificial Intelligence
- Document Processing
- Field-Extraction
website: https://space-ocr.com/
---
