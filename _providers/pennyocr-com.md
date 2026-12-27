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
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: PennyOCR Agentic Access
  operation_count: 35
  slug: pennyocr-com-agentic-access
  summary_line: 35 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Admin API from PennyOCR — 3 operation(s) for admin.
  name: PennyOCR Admin API
  slug: pennyocr-com-admin-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Auth API from PennyOCR — 2 operation(s) for auth.
  name: PennyOCR Auth API
  slug: pennyocr-com-auth-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Balance API from PennyOCR — 1 operation(s) for balance.
  name: PennyOCR Balance API
  slug: pennyocr-com-balance-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Billing API from PennyOCR — 1 operation(s) for billing.
  name: PennyOCR Billing API
  slug: pennyocr-com-billing-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Dashboard API from PennyOCR — 15 operation(s) for dashboard.
  name: PennyOCR Dashboard API
  slug: pennyocr-com-dashboard-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Demo API from PennyOCR — 1 operation(s) for demo.
  name: PennyOCR Demo API
  slug: pennyocr-com-demo-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Estimate API from PennyOCR — 1 operation(s) for estimate.
  name: PennyOCR Estimate API
  slug: pennyocr-com-estimate-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Health API from PennyOCR — 2 operation(s) for health.
  name: PennyOCR Health API
  slug: pennyocr-com-health-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Models API from PennyOCR — 1 operation(s) for models.
  name: PennyOCR Models API
  slug: pennyocr-com-models-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Ocr API from PennyOCR — 2 operation(s) for ocr.
  name: PennyOCR Ocr API
  slug: pennyocr-com-ocr-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Webhooks API from PennyOCR — 1 operation(s) for webhooks.
  name: PennyOCR Webhooks API
  slug: pennyocr-com-webhooks-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Chat Completions API from PennyOCR — 1 operation(s) for chat completions.
  name: PennyOCR Chat Completions API
  slug: pennyocr-com-chat-completions-api
- baseURL: https://api.pennyocr.com
  baseurl_source: declared
  description: The Open Router API from PennyOCR — 2 operation(s) for open router.
  name: PennyOCR Open Router API
  slug: pennyocr-com-open-router-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/pennyocr-com/capabilities/pennyocr-com-capability-edges.yml
  title: PennyOCR Business Capability Map
  type: CapabilityMap
  url: capabilities/pennyocr-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pennyocr-com/agentic-access/pennyocr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pennyocr-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pennyocr-com/plans/pennyocr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pennyocr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pennyocr-com/rules/pennyocr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pennyocr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pennyocr-com/json-ld/pennyocr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pennyocr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pennyocr-com/vocabulary/pennyocr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pennyocr-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pennyocr-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pennyocr-com/data-model/pennyocr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pennyocr-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pennyocr-com/errors/pennyocr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pennyocr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pennyocr-com/conformance/pennyocr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennyocr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pennyocr-com/llms/pennyocr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pennyocr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pennyocr-com/mcp/pennyocr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pennyocr-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pennyocr-com/hosts/pennyocr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pennyocr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pennyocr-com/vendors/pennyocr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pennyocr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pennyocr.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://pennyocr.com/status/
- group: auth
  href: https://artifacts.apis.io/pennyocr-com/authentication/pennyocr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pennyocr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pennyocr-com/security/pennyocr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennyocr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pennyocr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pennyocr.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.pennyocr.com/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://pennyocr.com/pricing.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pennyocr.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://pennyocr.com/blog/
created: '2026-11-20'
description: PennyOCR provides a high‑accuracy OCR API tailored for processing small‑scale documents such as receipts, invoices, and handwritten notes. The service boasts 99.5% character accuracy on public benchmarks, offers a free tier with 50 pages, and charges per‑thousand pages without minimum commitments. It supports multiple input formats (PDF, PNG, JPEG) and includes specialized endpoints for receipts, invoices, PDFs, images, handwriting, and cheap OCR options. The platform emphasizes transparent pricing, no sales calls, and easy integration for developers.
image: https://pennyocr.com/og.png
json_schemas:
- name: AutoReloadBody
  property_count: 3
  slug: pennyocr-com-auto-reload-body
- name: ChatCompletionRequest
  property_count: 7
  slug: pennyocr-com-chat-completion-request
- name: HealthResponse
  property_count: 3
  slug: pennyocr-com-health-response
- name: OCRResponse
  property_count: 6
  slug: pennyocr-com-ocrresponse
- name: UrlOCRRequest
  property_count: 5
  slug: pennyocr-com-url-ocrrequest
- name: Verify
  property_count: 3
  slug: pennyocr-com-verify
jsonld:
- class_count: 22
  name: Pennyocr Com Context
  property_count: 41
  slug: pennyocr-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pennyocr.com.
  name: PennyOCR MCP Server
  slug: pennyocr-com-mcp-yml
modified: '2026-11-20'
name: PennyOCR
nav: Providers
network: true
overview: 'PennyOCR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin API, Auth API, Balance API, and 10 more. Tagged areas include OCR, Software-as-a-Service, Document Processing, and Artificial Intelligence.


  The PennyOCR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PennyOCR''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: PennyOCR Plans Pricing
  plan_count: 1
  slug: pennyocr-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: PennyOCR API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 2
  slug: pennyocr-com-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.78
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 56.2
    developer_ergonomics: 32.0
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PennyOCR Authentication
  slug: pennyocr-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PennyOCR Domain Security
  slug: pennyocr-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: pennyocr-com-run-ocr-job
  slug: pennyocr-com-run-ocr-job
  url: https://artifacts.apis.io/pennyocr-com/skills/pennyocr-com-run-ocr-job.md
slug: pennyocr-com
tags:
- OCR
- Software-as-a-Service
- Document Processing
- Artificial Intelligence
website: https://pennyocr.com/
---
