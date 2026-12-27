---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Carbone Agentic Access
  operation_count: 10
  slug: carbone-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: Cloud-hosted Carbone API. Two flows — upload-once via POST /template then render with a template ID; or single-request inline-base64 render. Bearer-token auth (Authorization header). Sync and async vi
  name: Carbone Cloud HTTP API
  slug: cloud
- description: Self-hosted Carbone deployment exposing the same HTTP API. Auth disabled by default; enable via configuration. 30-day free trial of paid features.
  name: Carbone On-Premises
  slug: on-prem
- description: Open-source Node.js library that powers the rendering engine. Embed directly in your application; render templates with JSON data without hitting the cloud API.
  name: Carbone Render Engine (Open Source)
  slug: js
- baseURL: https://api.carbone.io
  baseurl_source: declared
  description: The Render API from Carbone — 3 operation(s) for render.
  name: Carbone Render API
  phrasing_intents:
  - id: renderTemplate
    intent: Render a document from a stored template
    question: How do I generate a PDF from a template I already stored?
  - id: renderInline
    intent: Render a document from an inline template
    question: Can I send the template as base64 in the same request that renders it?
  - id: downloadRender
    intent: Download a rendered document
    question: How do I fetch a document I rendered earlier?
  phrasing_ops: 3
  slug: carbone-render-api
- baseURL: https://api.carbone.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from Carbone — 1 operation(s) for status.
  name: Carbone Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the API status
    question: Is the Carbone API up right now?
  phrasing_ops: 1
  slug: carbone-status-api
- baseURL: https://api.carbone.io
  baseurl_source: declared
  description: The Template API from Carbone — 2 operation(s) for template.
  name: Carbone Template API
  phrasing_intents:
  - id: uploadTemplate
    intent: Upload a template
    question: How do I upload a Word or Excel template to Carbone for later rendering?
  - id: getTemplate
    intent: Download a template
    question: How do I download a template I uploaded earlier?
  - id: deleteTemplate
    intent: Delete a template
    question: How do I delete a template I no longer need?
  phrasing_ops: 3
  slug: carbone-template-api
- baseURL: https://api.carbone.io
  baseurl_source: declared
  description: Generate Documents
  name: Carbone Document API
  phrasing_intents:
  - id: postRenderByTemplateIdOrVersionId
    intent: Render a document from a template
    question: How do I generate a PDF from a Carbone template with my data?
  phrasing_ops: 1
  slug: carbone-document-api
- baseURL: https://api.carbone.io
  baseurl_source: declared
  description: Convert Documents
  name: Carbone Convert API
  phrasing_intents:
  - id: postRenderTemplate
    intent: Convert a document template to another format
    question: How do I turn a Word or Excel template into a PDF?
  phrasing_ops: 1
  slug: carbone-convert-api
artifact_total: 19
collections:
- collection_type: open
  name: Carbone Cloud HTTP Render API
  slug: open-carbone-render-api
- collection_type: open
  name: Carbone Cloud HTTP Render Status API
  slug: open-carbone-status-api
- collection_type: open
  name: Carbone Cloud HTTP Render Template API
  slug: open-carbone-template-api
- collection_type: open
  name: Carbone Cloud HTTP API
  slug: open-carbone
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/carboneio/carbone/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/carboneio/carbone/blob/master/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/carbone/agentic-access/carbone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carbone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/carbone/security/carbone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/carbone/authentication/carbone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carbone-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carboneio
- group: company
  title: ''
  type: Website
  url: https://carbone.io/
- group: docs
  title: ''
  type: Documentation
  url: https://carbone.io/documentation.html
- group: commercial
  title: ''
  type: Pricing
  url: https://carbone.io/pricing.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/carboneio
- group: commercial
  href: https://artifacts.apis.io/carbone/plans/carbone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carbone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carbone/rate-limits/carbone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carbone/finops/carbone-finops.yml
  title: ''
  type: FinOps
  url: finops/carbone-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://carbone.io/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/carboneio/carbone-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/carboneio/carbone-mcp
created: '2026-05-08'
description: Carbone is a document generation engine that uses Word, Excel, PowerPoint and ODF templates with JSON data to produce PDFs or office documents. The Carbone HTTP API offers a template-then-render workflow with both cloud (api.carbone.io) and on-prem deployments. The Carbone JS rendering engine is open-source and embeddable.
finops:
- has_sources: true
  method: generated
  name: Carbone Finops
  primary_unit: plan-month / document
  service_category: Document Generation
  slug: carbone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbone.png
layout: provider
modified: '2026-05-08'
name: Carbone
nav: Providers
network: true
overview: 'Carbone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Render API, Status API, Template API, and 5 more. Tagged areas include Document Generation, PDF, Templates, Open Source, and Office.


  The Carbone catalog on APIs.io includes 1 Spectral governance ruleset.


  Carbone''s developer surface includes authentication, documentation, pricing, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Carbone Plans Pricing
  plan_count: 11
  slug: carbone-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Carbone Rate Limits
  slug: carbone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Carbone API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: carbone-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 61.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/carbone/carbone-2026-06-20T173951.png
security:
- kind: authentication
  name: Carbone Authentication
  slug: carbone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Carbone Domain Security
  slug: carbone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbone
tags:
- Document Generation
- PDF
- Templates
- Open Source
- Office
- DOCX
- XLSX
website: https://carbone.io/
---
