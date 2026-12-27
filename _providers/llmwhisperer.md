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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LLMWhisperer Agentic Access
  operation_count: 8
  slug: llmwhisperer-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://llmwhisperer-api.us-central.unstract.com/api/v2
  baseurl_source: declared
  description: The Extraction API from LLMWhisperer — 1 operation(s) for extraction.
  name: LLMWhisperer Extraction API
  slug: llmwhisperer-extraction-api
- baseURL: https://llmwhisperer-api.us-central.unstract.com/api/v2
  baseurl_source: declared
  description: The Highlights API from LLMWhisperer — 1 operation(s) for highlights.
  name: LLMWhisperer Highlights API
  slug: llmwhisperer-highlights-api
- baseURL: https://llmwhisperer-api.us-central.unstract.com/api/v2
  baseurl_source: declared
  description: The Retrieve API from LLMWhisperer — 1 operation(s) for retrieve.
  name: LLMWhisperer Retrieve API
  slug: llmwhisperer-retrieve-api
- baseURL: https://llmwhisperer-api.us-central.unstract.com/api/v2
  baseurl_source: declared
  description: The Status API from LLMWhisperer — 1 operation(s) for status.
  name: LLMWhisperer Status API
  slug: llmwhisperer-status-api
- baseURL: https://llmwhisperer-api.us-central.unstract.com/api/v2
  baseurl_source: declared
  description: The Webhooks API from LLMWhisperer — 1 operation(s) for webhooks.
  name: LLMWhisperer Webhooks API
  slug: llmwhisperer-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: LLMWhisperer Extraction API
  slug: open-llmwhisperer-extraction-api
- collection_type: open
  name: LLMWhisperer Extraction Highlights API
  slug: open-llmwhisperer-highlights-api
- collection_type: open
  name: LLMWhisperer Extraction Retrieve API
  slug: open-llmwhisperer-retrieve-api
- collection_type: open
  name: LLMWhisperer Extraction Status API
  slug: open-llmwhisperer-status-api
- collection_type: open
  name: LLMWhisperer Extraction Webhooks API
  slug: open-llmwhisperer-webhooks-api
- collection_type: open
  name: LLMWhisperer API
  slug: open-llmwhisperer
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://unstract.com/pricing/
- group: agent
  href: https://artifacts.apis.io/llmwhisperer/agentic-access/llmwhisperer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llmwhisperer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/llmwhisperer/security/llmwhisperer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmwhisperer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/llmwhisperer/authentication/llmwhisperer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llmwhisperer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zipstack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unstract
- group: company
  title: ''
  type: Website
  url: https://unstract.com/llmwhisperer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unstract.com/llmwhisperer/
- group: commercial
  href: https://artifacts.apis.io/llmwhisperer/plans/llmwhisperer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llmwhisperer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llmwhisperer/rate-limits/llmwhisperer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llmwhisperer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llmwhisperer/finops/llmwhisperer-finops.yml
  title: ''
  type: FinOps
  url: finops/llmwhisperer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://unstract.com/feed/
created: '2026-06-20'
description: LLMWhisperer is a document-to-text extraction API from Unstract (Zipstack) that turns complex PDFs, scanned documents, and images into clean, layout-preserving text ready for large language models. It exposes an asynchronous REST API (v2) - submit a document to /whisper, poll /whisper-status, then retrieve the extracted text via /whisper-retrieve - plus line-level highlight coordinates and webhook callbacks. Authentication is via the unstract-key header.
finops:
- has_sources: true
  method: generated
  name: LLMWhisperer Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: llmwhisperer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llmwhisperer.png
layout: provider
modified: '2026-06-20'
name: LLMWhisperer
nav: Providers
network: true
overview: 'LLMWhisperer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Extraction API, Highlights API, Retrieve API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Document Extraction, OCR, and Text Extraction.


  The LLMWhisperer catalog on APIs.io includes 1 Spectral governance ruleset.


  LLMWhisperer''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: LLMWhisperer Plans Pricing
  plan_count: 12
  slug: llmwhisperer-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: LLMWhisperer Rate Limits
  slug: llmwhisperer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: LLMWhisperer API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: llmwhisperer-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.8
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/llmwhisperer/llmwhisperer-2026-06-20T184627.png
security:
- kind: authentication
  name: LLMWhisperer Authentication
  slug: llmwhisperer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LLMWhisperer Domain Security
  slug: llmwhisperer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: llmwhisperer
tags:
- Artificial Intelligence
- LLM
- Document Extraction
- OCR
- Text Extraction
website: https://unstract.com/llmwhisperer/
---
