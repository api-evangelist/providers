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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 171
  human_in_the_loop: 2
  name: PaperOffice AI Agentic Access
  operation_count: 324
  slug: paperoffice-ai-agentic-access
  summary_line: 324 operations · 171 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Analytics over documents and workspaces: overviews, trends, activity, financial flows, due dates, meta-field analysis, audit findings and embedding clusters.'
  name: PaperOffice AI Analytics AI — Analytics & BI API
  slug: paperoffice-ai-analytics-ai-analytics-bi-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Knowledge graph built from documents: entities, business partners, publishers, relations, topics, reference numbers and timelines.'
  name: PaperOffice AI Analytics AI — Knowledge Graph API
  slug: paperoffice-ai-analytics-ai-knowledge-graph-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: ISO 4217 convert/rates. Unknown or unsupported codes return HTTP 400 (`INVALID_CURRENCY_CODE` or `CURRENCY_NOT_AVAILABLE`), not HTTP 500.
  name: PaperOffice AI Data AI — Currency Exchange API
  slug: paperoffice-ai-data-ai-currency-exchange-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Address and place lookup (`/geocoding/*`). Distinct from IP geolocation (`/ip2location/*`) and from weather. Reverse: `lat` −90…90 and `lng` −180…180; out-of-range values return HTTP 400 `INVALID_COOR'
  name: PaperOffice AI Data AI — Geocoding API
  slug: paperoffice-ai-data-ai-geocoding-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: IP-derived location. **IP-based weather** is `/ip2location/weather`. City/GPS weather lives under **Data AI — Weather** (`/weather`, `/location2weather`).
  name: PaperOffice AI Data AI — IP Geolocation API
  slug: paperoffice-ai-data-ai-ip-geolocation-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: Map tiles, style JSON and static maps by coordinates or IP address.
  name: PaperOffice AI Data AI — Map Tiles API
  slug: paperoffice-ai-data-ai-map-tiles-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: Validation of e-mail addresses, phone numbers and websites, EU VAT IDs and rates, and global tax quotes.
  name: PaperOffice AI Data AI — Validation & VAT API
  slug: paperoffice-ai-data-ai-validation-vat-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: City/GPS weather (`/weather`, `/location2weather`). IP-derived weather is under **Data AI — IP Geolocation** (`/ip2location/weather`).
  name: PaperOffice AI Data AI — Weather API
  slug: paperoffice-ai-data-ai-weather-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'AI data of stored documents: metadata, summaries, canonical entities, vision data and embeddings (read and search).'
  name: PaperOffice AI Document AI — AI Document Operations API
  slug: paperoffice-ai-document-ai-ai-document-operations-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: PII detection, redaction preview and anonymized PDF output, either single-step or preview followed by apply.
  name: PaperOffice AI Document AI — Anonymization API
  slug: paperoffice-ai-document-ai-anonymization-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Document management: workspaces, documents, folders, tags, notes, versions, sharing, retention and trash. Documents are addressed by `pofid`.'
  name: PaperOffice AI Document AI — DMS API
  slug: paperoffice-ai-document-ai-dms-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Electronic signatures: signature requests (eSignatures API), signing links with OTP, reminders, status checks and signed-document downloads.'
  name: PaperOffice AI Document AI — E-Signatures API
  slug: paperoffice-ai-document-ai-e-signatures-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Human-in-the-loop review: configurations, review queue, claim, approve or reject review tasks.'
  name: PaperOffice AI Document AI — HITL API
  slug: paperoffice-ai-document-ai-hitl-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Bulk import of existing archives: upload or scan a source, then create, start and monitor import jobs.'
  name: PaperOffice AI Document AI — Import & Migration API
  slug: paperoffice-ai-document-ai-import-migration-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: OCR, handwriting and form recognition, plus structured IDP extraction (invoices, receipts, IDs, contracts, payroll and more). OCR runs on `POST /job/add/paperoffice_aiocr___generate`; structured IDP r
  name: PaperOffice AI Document AI — OCR & IDP API
  slug: paperoffice-ai-document-ai-ocr-idp-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'PDF Studio jobs. `image_to_pdf`: `merge=false`/`0` = one PDF per image; `fit_to_a4` = A4 MediaBox (~595×842 pt). `pdf_to_jpg` default `max_size=2000`. `pdf_to_pdfa` level `pdfa-1b`/`pdfa-2b`/`pdfa-3b`'
  name: PaperOffice AI Document AI — PDF API
  slug: paperoffice-ai-document-ai-pdf-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'External storage mounts (NAS, cloud, file systems): connect, test, browse, create directories and mirror into workspaces.'
  name: PaperOffice AI Document AI — Storage Mounts API
  slug: paperoffice-ai-document-ai-storage-mounts-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Workflow tasks for users: list, claim, complete, reject, escalate and resolve.'
  name: PaperOffice AI Document AI — Tasks & Substitutes API
  slug: paperoffice-ai-document-ai-tasks-substitutes-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Webhook subscriptions for document and job events: create, update, test and delete.'
  name: PaperOffice AI Document AI — Webhooks API
  slug: paperoffice-ai-document-ai-webhooks-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: Workflow templates and workflow agents that run multi-step document processing.
  name: PaperOffice AI Document AI — Workflow Orchestration API
  slug: paperoffice-ai-document-ai-workflow-orchestration-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Machine-readable documentation exports: Postman collection and MCP server integration info.'
  name: PaperOffice AI Documentation & Discovery API
  slug: paperoffice-ai-documentation-discovery-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Image Studio jobs: image generation and background removal.'
  name: PaperOffice AI Media AI — Image Studio API
  slug: paperoffice-ai-media-ai-image-studio-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: JSON `text` as string, string[], or object. `preserve_terms` (all tiers) keeps names verbatim. `client_wait=false` returns `async=true` + `job_id`; poll `GET /job/get/{job_id}` until `job_status` is `
  name: PaperOffice AI Media AI — Translation API
  slug: paperoffice-ai-media-ai-translation-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: STT `audio_duration_seconds` and character counts apply to `json` and `srt` alike. Poll `GET /job/get/{job_id}` until `job_status` is `completed`.
  name: PaperOffice AI Media AI — Voice API
  slug: paperoffice-ai-media-ai-voice-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'CRM signals derived from documents: account insights, upsell opportunities, at-risk accounts, sentiment history and linked documents.'
  name: PaperOffice AI Relations AI — CRM API
  slug: paperoffice-ai-relations-ai-crm-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: Detection of disposable and fake e-mail addresses, single or batch.
  name: PaperOffice AI Security AI — Fake Email API
  slug: paperoffice-ai-security-ai-fake-email-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Device fingerprinting: identify and verify devices, find similar or linked devices.'
  name: PaperOffice AI Security AI — Fingerprint API
  slug: paperoffice-ai-security-ai-fingerprint-api
- baseURL: https://api.paperoffice.ai/latest
  baseurl_source: declared
  description: 'Job lifecycle after submission: poll `GET /job/get/{job_id}` until `job_status` is `completed`, read `result ?? job_result`, and download result files. Also the job pricelist and a health ping.'
  name: PaperOffice AI Workflow AI — Job Management API
  slug: paperoffice-ai-workflow-ai-job-management-api
artifact_total: 39
asyncapis:
- description: ''
  name: Paperoffice Ai Webhooks
  slug: paperoffice-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/paperoffice-ai/capabilities/paperoffice-ai-capability-edges.yml
  title: PaperOffice AI Business Capability Map
  type: CapabilityMap
  url: capabilities/paperoffice-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paperoffice-ai/agentic-access/paperoffice-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paperoffice-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/paperoffice-ai/plans/paperoffice-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperoffice-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/rules/paperoffice-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/paperoffice-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/json-ld/paperoffice-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paperoffice-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/vocabulary/paperoffice-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paperoffice-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paperoffice-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/asyncapi/paperoffice-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paperoffice-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/data-model/paperoffice-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paperoffice-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/conventions/paperoffice-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paperoffice-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/conventions/paperoffice-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paperoffice-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/lifecycle/paperoffice-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paperoffice-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/errors/paperoffice-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paperoffice-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paperoffice-ai/conformance/paperoffice-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paperoffice-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paperoffice-ai/llms/paperoffice-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperoffice-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/paperoffice-ai/well-known/paperoffice-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paperoffice-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/paperoffice-ai/well-known/paperoffice-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperoffice-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/paperoffice-ai/hosts/paperoffice-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperoffice-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperoffice-ai/vendors/paperoffice-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperoffice-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paperoffice.ai/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://paperoffice.ai/en/support/
- group: auth
  title: ''
  type: Security
  url: https://paperoffice.ai/en/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paperoffice.ai/en/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://paperoffice.ai/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://paperoffice.ai/en/company/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paperoffice-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.paperoffice.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://paperoffice.ai/en/developer/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paperoffice.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://paperoffice.ai/en/guides/ai-document-management-synology-qnap-nas/
- group: auth
  href: https://artifacts.apis.io/paperoffice-ai/authentication/paperoffice-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperoffice-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paperoffice-ai/security/paperoffice-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paperoffice-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paperoffice-ai/security/paperoffice-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperoffice-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paperoffice.ai/
created: '2026-11-20'
description: PaperOffice AI provides API‑first, enterprise‑grade document AI, intelligent document processing and automation. Founded in Germany in 2002 and now operating as PAPEROFFICE ENTERPRISE OPERATIONS, S.L.U. in Pamplona, Spain, it offers a data‑center hosted in the EU, 40+ enterprise solutions, REST APIs, webhooks, MCP tools for Claude and ChatGPT, and integrations via Zapier, Make, n8n. The platform supports OCR in 120+ languages, knowledge‑base AI, AI agents for phone and chat, and a no‑seat‑license pricing model with monthly plans starting at €49.
image: https://paperoffice.ai/images/og/paperoffice-og-default.jpg
json_schemas:
- name: SuccessEnvelope
  property_count: 3
  slug: paperoffice-ai-success-envelope
jsonld:
- class_count: 3
  name: Paperoffice Ai Context
  property_count: 10
  slug: paperoffice-ai-context
layout: provider
modified: '2026-11-20'
name: PaperOffice AI
nav: Providers
network: true
overview: 'PaperOffice AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Analytics AI — Analytics & BI API, Analytics AI — Knowledge Graph API, Data AI — Currency Exchange API, and 25 more. Tagged areas include Company, Artificial Intelligence, Document Processing, Enterprise, and Automation.


  The PaperOffice AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PaperOffice AI''s developer surface includes support, pricing, getting-started guide, documentation, API reference, authentication, and 28 more developer resources.'
plans:
- name: PaperOffice AI Plans Pricing
  plan_count: 6
  slug: paperoffice-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PaperOffice AI API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: paperoffice-ai-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 53.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 65.2
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: PaperOffice AI Authentication
  slug: paperoffice-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PaperOffice AI Domain Security
  slug: paperoffice-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PaperOffice AI Vulnerability Disclosure
  slug: paperoffice-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: paperoffice-ai-create-and-send-document
  slug: paperoffice-ai-create-and-send-document
  url: https://artifacts.apis.io/paperoffice-ai/skills/paperoffice-ai-create-and-send-document.md
- name: paperoffice-ai-manage-webhook-subscription
  slug: paperoffice-ai-manage-webhook-subscription
  url: https://artifacts.apis.io/paperoffice-ai/skills/paperoffice-ai-manage-webhook-subscription.md
slug: paperoffice-ai
tags:
- Company
- Artificial Intelligence
- Document Processing
- Enterprise
- Automation
website: https://paperoffice.ai/
---
