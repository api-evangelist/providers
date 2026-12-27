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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Doctly Agentic Access
  operation_count: 9
  slug: doctly-ai-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.doctly.ai/api/v1
  baseurl_source: declared
  description: Upload documents for Markdown conversion and retrieve results.
  name: Doctly Documents API
  slug: doctly-ai-documents-api
- baseURL: https://api.doctly.ai/api/v1
  baseurl_source: declared
  description: Manage and run custom structured-data extractors.
  name: Doctly Extractors API
  slug: doctly-ai-extractors-api
artifact_total: 12
collections:
- collection_type: open
  name: Doctly Documents API
  slug: open-doctly-ai-documents-api
- collection_type: open
  name: Doctly Documents Extractors API
  slug: open-doctly-ai-extractors-api
- collection_type: open
  name: Doctly API
  slug: open-doctly-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://doctly.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://doctly.ai/blog/
- group: agent
  href: https://artifacts.apis.io/doctly-ai/agentic-access/doctly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doctly-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doctly-ai/security/doctly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctly-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doctly-ai/authentication/doctly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doctly-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doctly-ai
- group: company
  title: ''
  type: Website
  url: https://doctly.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.doctly.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doctly
- group: commercial
  href: https://artifacts.apis.io/doctly-ai/plans/doctly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doctly-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doctly-ai/rate-limits/doctly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doctly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doctly-ai/finops/doctly-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/doctly-ai-finops.yml
created: '2026-06-21'
description: Doctly is an AI document-to-Markdown and structured-data extraction API. It converts PDFs, DOCX, and image files into clean Markdown or JSON via an asynchronous submit-then-poll REST API, with LITE and ULTRA accuracy levels, optional custom extractors for structured extraction, and webhook callbacks on completion.
finops:
- has_sources: true
  method: generated
  name: Doctly Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: doctly-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doctly-ai.png
layout: provider
modified: '2026-10-06'
name: Doctly
nav: Providers
network: true
overview: 'Doctly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Documents API and Extractors API. Tagged areas include Artificial Intelligence, Document Parsing, PDF, Markdown, and Data Extraction.


  The Doctly catalog on APIs.io includes 1 Spectral governance ruleset.


  Doctly''s developer surface includes pricing, engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Doctly Plans Pricing
  plan_count: 3
  slug: doctly-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Doctly Rate Limits
  slug: doctly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Doctly API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: doctly-ai-rules
score:
  band: thin
  composite: 33.3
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
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/doctly-ai/doctly-ai-2026-07-25T212214.png
security:
- kind: authentication
  name: Doctly Authentication
  slug: doctly-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Doctly Domain Security
  slug: doctly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doctly-ai
tags:
- Artificial Intelligence
- Document Parsing
- PDF
- Markdown
- Data Extraction
- OCR
website: https://doctly.ai
---
