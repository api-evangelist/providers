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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 17.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'NeuLume batch OCR API v1 provides endpoints for batch image and video OCR, returning results in XLSX, JSONL, SRT, or WebVTT. Authentication uses Bearer tokens. Limits: up to 1,000 files per batch.'
  name: NeuLume OCR API
  slug: neulume-ocr-api
- description: NeuLume API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: NeuLume API
  slug: neulume-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/neulume-ai/plans/neulume-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neulume-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neulume-ai/rules/neulume-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/neulume-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/neulume-ai/json-ld/neulume-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neulume-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/neulume-ai/vocabulary/neulume-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neulume-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neulume-ai/data-model/neulume-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neulume-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/neulume-ai/conventions/neulume-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neulume-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/neulume-ai/authentication/neulume-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neulume-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/neulume-ai/conformance/neulume-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neulume-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neulume-ai/llms/neulume-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neulume-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/neulume-ai/hosts/neulume-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/neulume-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocr.neulume.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://ocr.neulume.ai/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocr.neulume.ai/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocr.neulume.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ocr.neulume.ai/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ocr.neulume.ai/developers/
- group: auth
  href: https://artifacts.apis.io/neulume-ai/security/neulume-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neulume-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocr.neulume.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ocr.neulume.ai/en/developers/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://ocr.neulume.ai/api/mcp
  - status: 200
    url: https://ocr.neulume.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: NeuLume provides a batch OCR service that processes up to 1,000 images or video screenshots per request, offering exports in XLSX or JSONL formats. It also extracts burned‑in subtitles from video, delivering results as SRT or WebVTT. The platform includes a free trial without login and pay‑as‑you‑go credit packs starting at $4.99. Documentation, API keys, and SDKs for Python and Node.js are available on the developer portal.
image: https://ocr.neulume.ai/og-neulume.png
json_schemas:
- name: GetBatchesIdResultsResponse
  property_count: 2
  slug: neulume-ai-get-batches-id-results-response
- name: GetBatchesIdStatusResponse
  property_count: 3
  slug: neulume-ai-get-batches-id-status-response
- name: PostApiV1BatchesRequest
  property_count: 4
  slug: neulume-ai-post-api-v1-batches-request
- name: PostApiV1Response
  property_count: 1
  slug: neulume-ai-post-api-v1-response
- name: PostBatchesRequest
  property_count: 4
  slug: neulume-ai-post-batches-request
- name: PostQuoteRequest
  property_count: 2
  slug: neulume-ai-post-quote-request
jsonld:
- class_count: 13
  name: Neulume Ai Context
  property_count: 13
  slug: neulume-ai-context
layout: provider
modified: '2026-12-25'
name: NeuLume
nav: Providers
network: true
overview: 'NeuLume is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include OCR.


  The NeuLume catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NeuLume''s developer surface includes authentication, support, pricing, documentation, and 15 more developer resources.'
plans:
- name: NeuLume Plans Pricing
  plan_count: 3
  slug: neulume-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: NeuLume API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: neulume-ai-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.5
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NeuLume Authentication
  slug: neulume-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NeuLume Domain Security
  slug: neulume-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neulume-ai
tags:
- OCR
website: https://ocr.neulume.ai/
---
