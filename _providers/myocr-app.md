---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: MyOCR Agentic Access
  operation_count: 13
  slug: myocr-app-agentic-access
  summary_line: 13 operations · 7 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.myocr.app
  baseurl_source: declared
  description: Synchronous conversion (≤5MB, ≤10 pages)
  name: MyOCR Convert API
  slug: myocr-app-convert-api
- baseURL: https://api.myocr.app
  baseurl_source: declared
  description: Asynchronous conversion (up to 50MB, up to 500 pages per PDF, with webhook)
  name: MyOCR Jobs API
  slug: myocr-app-jobs-api
- baseURL: https://api.myocr.app
  baseurl_source: declared
  description: API key management (requires session login, not API key)
  name: MyOCR Keys API
  slug: myocr-app-keys-api
- baseURL: https://api.myocr.app
  baseurl_source: declared
  description: Public health check
  name: MyOCR Status API
  slug: myocr-app-status-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/myocr-app/capabilities/myocr-app-capability-edges.yml
  title: MyOCR Business Capability Map
  type: CapabilityMap
  url: capabilities/myocr-app-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/myocr-app/vendors/myocr-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myocr-app-vendors.yml
- group: agent
  href: https://artifacts.apis.io/myocr-app/agentic-access/myocr-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myocr-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myocr-app/plans/myocr-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myocr-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myocr-app/rules/myocr-app-rules.yml
  title: ''
  type: Spectral
  url: rules/myocr-app-rules.yml
- group: design
  href: https://artifacts.apis.io/myocr-app/json-ld/myocr-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myocr-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/myocr-app/vocabulary/myocr-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myocr-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myocr-app/data-model/myocr-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myocr-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/myocr-app/changelog/myocr-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/myocr-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/myocr-app/errors/myocr-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myocr-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myocr-app/conformance/myocr-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myocr-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myocr-app/llms/myocr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myocr-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/myocr-app/well-known/myocr-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myocr-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/myocr-app/hosts/myocr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myocr-app-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.myocr.app
- group: auth
  title: ''
  type: Security
  url: https://www.myocr.app/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myocr.app/pricing
- group: start
  title: ''
  type: Login
  url: https://www.myocr.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.myocr.app/docs/mcp?lang=en
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.myocr.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.myocr.app/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.myocr.app</b
- group: docs
  title: ''
  type: APIReference
  url: https://www.myocr.app/docs/api
- group: auth
  href: https://artifacts.apis.io/myocr-app/authentication/myocr-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myocr-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myocr-app/security/myocr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myocr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myocr.app/
created: '2026-11-18'
description: MyOCR provides an online OCR service that converts PDFs, scans, and images into clean Excel spreadsheets in seconds. The platform offers automatic table detection, separate sheets per table, and a balance check for bank statements. Users can try the first page for free without signing up, making it a convenient tool for quick data extraction and spreadsheet creation.
image: https://www.myocr.app/static/images/scan-to-excel-og.jpg
json_schemas:
- name: ApiKeyInfo
  property_count: 7
  slug: myocr-app-api-key-info
- name: JobCreatedResponse
  property_count: 3
  slug: myocr-app-job-created-response
- name: JobStateResponse
  property_count: 2
  slug: myocr-app-job-state-response
- name: KeyCreatedResponse
  property_count: 2
  slug: myocr-app-key-created-response
- name: StatusResponse
  property_count: 2
  slug: myocr-app-status-response
- name: SuccessResponse
  property_count: 4
  slug: myocr-app-success-response
jsonld:
- class_count: 8
  name: Myocr App Context
  property_count: 12
  slug: myocr-app-context
layout: provider
modified: '2026-11-18'
name: MyOCR
nav: Providers
network: true
overview: 'MyOCR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Convert API, Jobs API, Keys API, and 1 more. Tagged areas include OCR, Document Conversion, Excel Export, Finance, and Accounting.


  The MyOCR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyOCR''s developer surface includes changelog, pricing, documentation, engineering blog, API reference, authentication, and 20 more developer resources.'
plans:
- name: MyOCR Plans Pricing
  plan_count: 2
  slug: myocr-app-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MyOCR API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: myocr-app-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 73.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MyOCR Authentication
  slug: myocr-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MyOCR Domain Security
  slug: myocr-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myocr-app
tags:
- OCR
- Document Conversion
- Excel Export
- Finance
- Accounting
website: https://myocr.app/
---
