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
    dry_run_mode: true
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DocRaptor Agentic Access
  operation_count: 4
  slug: docraptor-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: REST API for generating PDF, XLS, XLSX from HTML/CSS or URL. HTTP Basic auth using API key as username. Sync POST /docs and async POST /async_docs with status polling. Test documents are unlimited and
  name: DocRaptor REST API
  slug: rest
- baseURL: https://api.docraptor.com
  baseurl_source: declared
  description: The Async Documents API from DocRaptor — 2 operation(s) for async documents.
  name: DocRaptor Async Documents API
  slug: docraptor-async-documents-api
- baseURL: https://api.docraptor.com
  baseurl_source: declared
  description: The Documents API from DocRaptor — 2 operation(s) for documents.
  name: DocRaptor Documents API
  slug: docraptor-documents-api
artifact_total: 13
collections:
- collection_type: open
  name: DocRaptor Async Documents API
  slug: open-docraptor-async-documents-api
- collection_type: open
  name: DocRaptor Async Documents API
  slug: open-docraptor-documents-api
- collection_type: open
  name: DocRaptor API
  slug: open-docraptor
common:
- group: agent
  href: https://artifacts.apis.io/docraptor/agentic-access/docraptor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docraptor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/docraptor/security/docraptor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docraptor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docraptor/authentication/docraptor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docraptor-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/docraptor
- group: company
  title: ''
  type: Website
  url: https://docraptor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docraptor.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://docraptor.com/plans
- group: build
  title: ''
  type: GitHub
  url: https://github.com/DocRaptor
- group: commercial
  href: https://artifacts.apis.io/docraptor/plans/docraptor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docraptor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docraptor/rate-limits/docraptor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docraptor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docraptor/finops/docraptor-finops.yml
  title: ''
  type: FinOps
  url: finops/docraptor-finops.yml
created: '2026-05-08'
description: DocRaptor is an HTML-to-PDF / HTML-to-Excel document generation API powered by Prince XML. Strong CSS-paged-media support including headers/footers, page breaks, watermarks, accessibility tags. Synchronous and asynchronous document creation; status polling; document hosting.
finops:
- has_sources: true
  method: generated
  name: DocRaptor Finops
  primary_unit: document
  service_category: Document Generation
  slug: docraptor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docraptor.png
layout: provider
modified: '2026-05-08'
name: DocRaptor
nav: Providers
network: true
overview: 'DocRaptor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Async Documents API, Documents API, and 1 more. Tagged areas include Document Generation, PDF, HTML, Excel, and Prince.


  The DocRaptor catalog on APIs.io includes 1 Spectral governance ruleset.


  DocRaptor''s developer surface includes authentication, documentation, pricing, GitHub presence, and 7 more developer resources.'
plans:
- name: DocRaptor Plans Pricing
  plan_count: 9
  slug: docraptor-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: DocRaptor Rate Limits
  slug: docraptor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: DocRaptor API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: docraptor-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.4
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docraptor/docraptor-2026-06-20T180113.png
security:
- kind: authentication
  name: DocRaptor Authentication
  slug: docraptor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DocRaptor Domain Security
  slug: docraptor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: docraptor
tags:
- Document Generation
- PDF
- HTML
- Excel
- Prince
website: https://docraptor.com/
---
