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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'BrewMyPDF API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: BrewMyPDF API
  slug: brewmypdf-com-api
artifact_total: 11
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brewmypdf.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brewmypdf.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/brewmypdf-com/plans/brewmypdf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brewmypdf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brewmypdf-com/rules/brewmypdf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/brewmypdf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/brewmypdf-com/json-ld/brewmypdf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brewmypdf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/brewmypdf-com/vocabulary/brewmypdf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brewmypdf-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brewmypdf-com/data-model/brewmypdf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brewmypdf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/brewmypdf-com/conformance/brewmypdf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brewmypdf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brewmypdf-com/llms/brewmypdf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brewmypdf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/brewmypdf-com/hosts/brewmypdf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brewmypdf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brewmypdf-com/vendors/brewmypdf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brewmypdf-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brewmypdf-com/security/brewmypdf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brewmypdf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brewmypdf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://brewmypdf.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://brewmypdf.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://brewmypdf.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://brewmypdf.com/app/signup
- group: start
  title: ''
  type: Login
  url: https://brewmypdf.com/app/login
- group: operate
  title: ''
  type: Support
  url: https://brewmypdf.com/faq
- group: company
  title: ''
  type: Blog
  url: https://brewmypdf.com/gallery
- group: other
  title: ''
  type: Image
  url: https://brewmypdf.com/favicon.svg
- group: commercial
  href: https://artifacts.apis.io/brewmypdf-com/terms/brewmypdf-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brewmypdf-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brewmypdf-com/privacy/brewmypdf-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brewmypdf-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brewmypdf-com/eligibility/brewmypdf-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brewmypdf-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brewmypdf-com/ai-preferences/brewmypdf-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brewmypdf-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brewmypdf-com/data-license/brewmypdf-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brewmypdf-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages are JavaScript‑rendered single‑page apps with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://brewmypdf.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: BrewMyPDF provides a visual template editor and a REST API to generate pixel‑perfect PDFs from JSON in under a second. Users can design templates with images, tables, charts, barcodes and fillable form fields, then call the API to render documents. The service offers a free tier (50 documents/month) and paid plans, supports batch processing, webhooks, and MCP for AI agents. It aims to simplify PDF generation without writing code.
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: brewmypdf-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: brewmypdf-com-post-mcp-response
- name: PostV1EmbedSessionsRequest
  property_count: 3
  slug: brewmypdf-com-post-v1-embed-sessions-request
- name: PostV1IntakeRunsRequest
  property_count: 6
  slug: brewmypdf-com-post-v1-intake-runs-request
- name: PostV1PdfFieldsResponse
  property_count: 5
  slug: brewmypdf-com-post-v1-pdf-fields-response
- name: PostV1PdfStampRequest
  property_count: 9
  slug: brewmypdf-com-post-v1-pdf-stamp-request
jsonld:
- class_count: 31
  name: Brewmypdf Com Context
  property_count: 56
  slug: brewmypdf-com-context
layout: provider
modified: '2026-11-03'
name: BrewMyPDF
nav: Providers
network: true
overview: 'BrewMyPDF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF Generation, Visual Editor, Templates, MCP, and Embeddings.


  The BrewMyPDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BrewMyPDF''s developer surface includes documentation, API reference, pricing, signup flow, support, engineering blog, and 20 more developer resources.'
plans:
- name: BrewMyPDF Plans Pricing
  plan_count: 6
  slug: brewmypdf-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BrewMyPDF API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: brewmypdf-com-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrewMyPDF Domain Security
  slug: brewmypdf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brewmypdf-com
tags:
- PDF Generation
- Visual Editor
- Templates
- MCP
- Embeddings
website: https://brewmypdf.com/
---
