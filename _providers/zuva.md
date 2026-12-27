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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Zuva Agentic Access
  operation_count: 22
  slug: zuva-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://us.app.zuva.ai/api/v2
  baseurl_source: declared
  description: Multi-level document classification.
  name: Zuva Classification API
  slug: zuva-classification-api
- baseURL: https://us.app.zuva.ai/api/v2
  baseurl_source: declared
  description: Extract field values from documents.
  name: Zuva Field Extraction API
  slug: zuva-field-extraction-api
- baseURL: https://us.app.zuva.ai/api/v2
  baseurl_source: declared
  description: Field catalog management.
  name: Zuva Fields API
  slug: zuva-fields-api
- baseURL: https://us.app.zuva.ai/api/v2
  baseurl_source: declared
  description: Upload and manage document files.
  name: Zuva Files API
  slug: zuva-files-api
- baseURL: https://us.app.zuva.ai/api/v2
  baseurl_source: declared
  description: Optical character recognition.
  name: Zuva OCR API
  slug: zuva-ocr-api
artifact_total: 18
collections:
- collection_type: open
  name: Zuva DocAI Classification API
  slug: open-zuva-classification-api
- collection_type: open
  name: Zuva DocAI Classification Field Extraction API
  slug: open-zuva-field-extraction-api
- collection_type: open
  name: Zuva DocAI Classification Fields API
  slug: open-zuva-fields-api
- collection_type: open
  name: Zuva DocAI Classification Files API
  slug: open-zuva-files-api
- collection_type: open
  name: Zuva DocAI Classification OCR API
  slug: open-zuva-ocr-api
- collection_type: open
  name: Zuva DocAI API
  slug: open-zuva
common:
- group: agent
  href: https://artifacts.apis.io/zuva/agentic-access/zuva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zuva-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zuva/security/zuva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zuva/authentication/zuva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zuva-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zuvaai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zuva-inc
- group: company
  title: ''
  type: Website
  url: https://zuva.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://zuva.ai/documentation/
- group: commercial
  href: https://artifacts.apis.io/zuva/plans/zuva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zuva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zuva/rate-limits/zuva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zuva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zuva/finops/zuva-finops.yml
  title: ''
  type: FinOps
  url: finops/zuva-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://zuva.ai/blog/
created: '2026-06-21'
description: Zuva (by Kira Systems) provides a contract and document AI REST API for extracting structured data from unstructured documents. The Zuva DocAI API offers asynchronous OCR, field extraction across 1,400+ pre-built fields, multi-level document classification across 220+ document types, language detection, and a searchable fields catalog, secured with Bearer API tokens across US and EU regions.
finops:
- has_sources: true
  method: generated
  name: Zuva Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: zuva-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zuva.png
layout: provider
modified: '2026-06-21'
name: Zuva
nav: Providers
network: true
overview: 'Zuva publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Classification API, Field Extraction API, Fields API, and 2 more. Tagged areas include Artificial Intelligence, Document AI, Contract Analysis, Field-Extraction, and Classification.


  The Zuva catalog on APIs.io includes 1 Spectral governance ruleset.


  Zuva''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Zuva Plans Pricing
  plan_count: 3
  slug: zuva-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 6
  name: Zuva Rate Limits
  slug: zuva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Zuva API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 2
  slug: zuva-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.2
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
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zuva/zuva-2026-09-02T171913.png
security:
- kind: authentication
  name: Zuva Authentication
  slug: zuva-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zuva Domain Security
  slug: zuva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zuva
tags:
- Artificial Intelligence
- Document AI
- Contract Analysis
- Field-Extraction
- Classification
- OCR
website: https://zuva.ai/
---
