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
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PDFEndpoint Agentic Access
  operation_count: 5
  slug: pdfendpoint-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.pdfendpoint.com/v1
  baseurl_source: declared
  description: The Account API from PDFEndpoint — 2 operation(s) for account.
  name: PDFEndpoint Account API
  slug: pdfendpoint-account-api
- baseURL: https://api.pdfendpoint.com/v1
  baseurl_source: declared
  description: The Convert API from PDFEndpoint — 1 operation(s) for convert.
  name: PDFEndpoint Convert API
  slug: pdfendpoint-convert-api
- baseURL: https://api.pdfendpoint.com/v1
  baseurl_source: declared
  description: The Renders API from PDFEndpoint — 2 operation(s) for renders.
  name: PDFEndpoint Renders API
  slug: pdfendpoint-renders-api
artifact_total: 14
collections:
- collection_type: open
  name: PDFEndpoint Account API
  slug: open-pdfendpoint-account-api
- collection_type: open
  name: PDFEndpoint Account Convert API
  slug: open-pdfendpoint-convert-api
- collection_type: open
  name: PDFEndpoint Account Renders API
  slug: open-pdfendpoint-renders-api
- collection_type: open
  name: PDFEndpoint API
  slug: open-pdfendpoint
common:
- group: company
  title: ''
  type: Blog
  url: https://pdfendpoint.com/blog
- group: agent
  href: https://artifacts.apis.io/pdfendpoint/agentic-access/pdfendpoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfendpoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pdfendpoint/security/pdfendpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfendpoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pdfendpoint/authentication/pdfendpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfendpoint-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pdfendpoint.com
- group: docs
  title: ''
  type: Documentation
  url: https://pdfendpoint.com/docs
- group: commercial
  href: https://artifacts.apis.io/pdfendpoint/plans/pdfendpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfendpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdfendpoint/rate-limits/pdfendpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdfendpoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdfendpoint/finops/pdfendpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/pdfendpoint-finops.yml
created: '2026-06-25'
description: PDFEndpoint is a lightweight HTML and URL to PDF conversion API. A single REST endpoint renders raw HTML or a publicly accessible HTTPS URL into a PDF using a headless browser, with extensive options for page size, margins, orientation, headers and footers, encryption, and multiple delivery modes (JSON URL, base64, inline, webhook, S3, GCP). A sandbox mode watermarks output without consuming the monthly quota.
finops:
- has_sources: true
  method: generated
  name: PDFEndpoint Finops
  primary_unit: ''
  service_category: Document Generation
  slug: pdfendpoint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdfendpoint.png
layout: provider
modified: '2026-10-06'
name: PDFEndpoint
nav: Providers
network: true
overview: 'PDFEndpoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Convert API, and Renders API. Tagged areas include PDF, HTML to PDF, URL to PDF, Document Generation, and Conversion.


  The PDFEndpoint catalog on APIs.io includes 1 Spectral governance ruleset.


  PDFEndpoint''s developer surface includes engineering blog, authentication, documentation, and 6 more developer resources.'
plans:
- name: PDFEndpoint Plans Pricing
  plan_count: 2
  slug: pdfendpoint-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: PDFEndpoint Rate Limits
  slug: pdfendpoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: PDFEndpoint API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: pdfendpoint-rules
score:
  band: thin
  composite: 27.7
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
    base: 29.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/pdfendpoint/pdfendpoint-2026-08-07T191717.png
security:
- kind: authentication
  name: PDFEndpoint Authentication
  slug: pdfendpoint-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PDFEndpoint Domain Security
  slug: pdfendpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdfendpoint
tags:
- PDF
- HTML to PDF
- URL to PDF
- Document Generation
- Conversion
website: https://pdfendpoint.com
---
