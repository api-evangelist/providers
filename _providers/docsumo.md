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
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Docsumo Agentic Access
  operation_count: 10
  slug: docsumo-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: Account-configured webhook callbacks that POST a JSON payload to your endpoint when a document changes processing status (uploaded, processed, reviewed), carrying document identifiers and status for d
  name: Docsumo Webhooks API
  slug: docsumo-webhooks-api
- baseURL: https://app.docsumo.com/api/v1
  baseurl_source: declared
  description: Enabled document types and account detail.
  name: Docsumo Document Types API
  slug: docsumo-document-types-api
- baseURL: https://app.docsumo.com/api/v1
  baseurl_source: declared
  description: Upload, list, summarize, and delete documents.
  name: Docsumo Documents API
  slug: docsumo-documents-api
- baseURL: https://app.docsumo.com/api/v1
  baseurl_source: declared
  description: Retrieve AI-extracted data for a processed document.
  name: Docsumo Extraction API
  slug: docsumo-extraction-api
- baseURL: https://app.docsumo.com/api/v1
  baseurl_source: declared
  description: Human-in-the-loop review URLs and review status.
  name: Docsumo Review API
  slug: docsumo-review-api
artifact_total: 17
collections:
- collection_type: open
  name: Docsumo Document Types API
  slug: open-docsumo-document-types-api
- collection_type: open
  name: Docsumo Document Types Documents API
  slug: open-docsumo-documents-api
- collection_type: open
  name: Docsumo Document Types Extraction API
  slug: open-docsumo-extraction-api
- collection_type: open
  name: Docsumo API
  slug: open-docsumo
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docsumo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.docsumo.com/blog
- group: agent
  href: https://artifacts.apis.io/docsumo/agentic-access/docsumo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docsumo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docsumo/security/docsumo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docsumo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docsumo/authentication/docsumo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docsumo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docsumo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docsumo
- group: company
  title: ''
  type: Website
  url: https://www.docsumo.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.docsumo.com/reference/getting-started-with-your-api
- group: commercial
  href: https://artifacts.apis.io/docsumo/plans/docsumo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docsumo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docsumo/rate-limits/docsumo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docsumo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docsumo/finops/docsumo-finops.yml
  title: ''
  type: FinOps
  url: finops/docsumo-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/docsumo/docsumo-agent-plugin
created: '2026-06-21'
description: Docsumo is an intelligent document processing (IDP) platform that uses OCR, computer vision, and machine learning to convert unstructured documents - invoices, bank statements, pay stubs, receipts, tax forms - into structured, validated data. The REST API at https://app.docsumo.com/api/v1 uploads documents, retrieves AI-extracted data, supports human-in-the-loop review, and emits webhooks as documents finish processing.
finops:
- has_sources: true
  method: generated
  name: Docsumo Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: docsumo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docsumo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.docsumo.com over HTTP; 17 tools listed.
  name: Docsumo MCP Server
  slug: docsumo
modified: '2026-10-06'
name: Docsumo
nav: Providers
network: true
overview: 'Docsumo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Document Types API, Documents API, Extraction API, and 2 more. Tagged areas include Document Processing, Intelligent Document Processing, OCR, Data Extraction, and Artificial Intelligence.


  The Docsumo catalog on APIs.io includes 1 Spectral governance ruleset.


  Docsumo''s developer surface includes pricing, engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Docsumo Plans Pricing
  plan_count: 3
  slug: docsumo-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Docsumo Rate Limits
  slug: docsumo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Docsumo API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: docsumo-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docsumo/docsumo-2026-07-25T212211.png
security:
- kind: authentication
  name: Docsumo Authentication
  slug: docsumo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Docsumo Domain Security
  slug: docsumo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: docsumo
tags:
- Document Processing
- Intelligent Document Processing
- OCR
- Data Extraction
- Artificial Intelligence
website: https://www.docsumo.com
---
