---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PdfParse REST API for project-scoped tables, rows, documents, and jobs.
  name: PdfParse API
  slug: pdfparse-api
- baseURL: /v1
  baseurl_source: declared
  description: PdfParse REST API for project-scoped tables, rows, documents, and jobs.
  name: PdfParse API API
  slug: pdfparse-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/pdfparse-net/rules/pdfparse-net-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfparse-net-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfparse-net/vocabulary/pdfparse-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfparse-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfparse-net/conventions/pdfparse-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pdfparse-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/pdfparse-net/conventions/pdfparse-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pdfparse-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/pdfparse-net/conformance/pdfparse-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfparse-net-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/pdfparse-net/plans/pdfparse-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfparse-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdfparse-net/errors/pdfparse-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfparse-net-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pdfparse-net/llms/pdfparse-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfparse-net-llms.txt
- group: other
  href: https://artifacts.apis.io/pdfparse-net/hosts/pdfparse-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfparse-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfparse-net/vendors/pdfparse-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfparse-net-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pdfparse.net/
- group: start
  title: ''
  type: Login
  url: https://pdfparse.net/login
- group: company
  title: ''
  type: Blog
  url: https://pdfparse.net/blog
- group: auth
  href: https://artifacts.apis.io/pdfparse-net/security/pdfparse-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfparse-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfparse.net/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfparse.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pdfparse.net/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://pdfparse.net/getting-started/create-account?source=header
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfparse.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfparse.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfparse.net/terms-and-conditions
created: '2026-11-20'
description: PdfParse provides a cloud service that extracts data from PDF documents and outputs it as SQLite, JSON, or CSV. Users can define custom fields, upload PDFs via API or UI, and receive structured tables for downstream processing. The platform offers a free tier with 20 pages, various pricing plans, and integrations such as Zapier. It targets developers needing automated PDF data extraction for invoices, bank statements, receipts, and other documents.
image: https://pdfparse.net/table-view.png
layout: provider
modified: '2026-11-20'
name: PdfParse
nav: Providers
network: true
overview: 'PdfParse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Data Extraction, PDF, and Automation.


  The PdfParse catalog on APIs.io includes 1 Spectral governance ruleset.


  PdfParse''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: PdfParse Plans Pricing
  plan_count: 4
  slug: pdfparse-net-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PdfParse API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 8
  slug: pdfparse-net-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PdfParse Domain Security
  slug: pdfparse-net-domain-security
  summary_line: TLSv1.3
slug: pdfparse-net
tags:
- Data Extraction
- PDF
- Automation
website: https://pdfparse.net/
---
