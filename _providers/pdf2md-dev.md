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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 3
  name: PDF2MD Agentic Access
  operation_count: 45
  slug: pdf2md-dev-agentic-access
  summary_line: 45 operations · 25 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: The Config API from PDF2MD — 1 operation(s) for config.
  name: PDF2MD Config API
  slug: pdf2md-dev-config-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: Device registration and token issuance
  name: PDF2MD Identity API
  slug: pdf2md-dev-identity-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: Creating, retrieving, and deleting conversion jobs
  name: PDF2MD Jobs API
  slug: pdf2md-dev-jobs-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: Device conversion settings
  name: PDF2MD Settings API
  slug: pdf2md-dev-settings-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: 'v2 (EP-023): account, limits, usage'
  name: PDF2MD v2 Account API
  slug: pdf2md-dev-v2-account-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: The v2 Admin API from PDF2MD — 2 operation(s) for v2 admin.
  name: PDF2MD v2 Admin API
  slug: pdf2md-dev-v2-admin-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: 'v2 (EP-023): API key lifecycle'
  name: PDF2MD v2 API Keys API
  slug: pdf2md-dev-v2-api-keys-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: The v2 Auth API from PDF2MD — 3 operation(s) for v2 auth.
  name: PDF2MD v2 Auth API
  slug: pdf2md-dev-v2-auth-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: 'v2 (EP-023): monetize.software, proxied through our domain (v2.0.0-billing-monetize.md)'
  name: PDF2MD v2 Billing API
  slug: pdf2md-dev-v2-billing-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: 'v2 (EP-023): jobs for agents/integrations (API key or session)'
  name: PDF2MD v2 Jobs API
  slug: pdf2md-dev-v2-jobs-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: The v2 MCP API from PDF2MD — 1 operation(s) for v2 mcp.
  name: PDF2MD v2 MCP API
  slug: pdf2md-dev-v2-mcp-api
- baseURL: https://pdf2md.dev
  baseurl_source: declared
  description: 'v2 (EP-023): registered webhooks (§6.8)'
  name: PDF2MD v2 Webhooks API
  slug: pdf2md-dev-v2-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Pdf2Md Dev Webhooks
  slug: pdf2md-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pdf2md-dev/capabilities/pdf2md-dev-capability-edges.yml
  title: PDF2MD Business Capability Map
  type: CapabilityMap
  url: capabilities/pdf2md-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pdf2md-dev/agentic-access/pdf2md-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdf2md-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pdf2md-dev/plans/pdf2md-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf2md-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/rules/pdf2md-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pdf2md-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/json-ld/pdf2md-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdf2md-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/vocabulary/pdf2md-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdf2md-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/asyncapi/pdf2md-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pdf2md-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/data-model/pdf2md-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdf2md-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/conventions/pdf2md-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pdf2md-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/conventions/pdf2md-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pdf2md-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/errors/pdf2md-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdf2md-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdf2md-dev/conformance/pdf2md-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdf2md-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdf2md-dev/llms/pdf2md-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdf2md-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pdf2md-dev/hosts/pdf2md-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdf2md-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdf2md-dev/vendors/pdf2md-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdf2md-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdf2md.dev/terms/
- group: operate
  title: ''
  type: Support
  url: https://pdf2md.dev/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdf2md.dev/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdf2md.dev/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://pdf2md.dev/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdf2md.dev/changelog/
- group: company
  title: ''
  type: Blog
  url: https://pdf2md.dev/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://pdf2md.dev/developers/
- group: auth
  href: https://artifacts.apis.io/pdf2md-dev/authentication/pdf2md-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdf2md-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pdf2md-dev/security/pdf2md-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf2md-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdf2md.dev/
created: '2026-11-20'
description: PDF2MD provides an online service that converts PDF documents into clean, structured Markdown. It offers a web interface, a Chrome extension, and a REST API with bearer token authentication. Features include OCR for scanned PDFs, support for tables, formulas, and images, and tiered pricing with free and paid plans offering different slot limits and retention periods. The service emphasizes privacy, deleting converted data after a short retention window, and provides webhook support for paid tiers.
image: https://pdf2md.dev/assets/brand/og-1200x630.png
json_schemas:
- name: JobResource
  property_count: 13
  slug: pdf2md-dev-job-resource
- name: V2AccountStatus
  property_count: 10
  slug: pdf2md-dev-v2-account-status
- name: V2CheckoutRequest
  property_count: 8
  slug: pdf2md-dev-v2-checkout-request
- name: V2Job
  property_count: 13
  slug: pdf2md-dev-v2-job
- name: V2Limits
  property_count: 14
  slug: pdf2md-dev-v2-limits
- name: V2WebhookDelivery
  property_count: 12
  slug: pdf2md-dev-v2-webhook-delivery
jsonld:
- class_count: 37
  name: Pdf2Md Dev Context
  property_count: 108
  slug: pdf2md-dev-context
layout: provider
modified: '2026-11-20'
name: PDF2MD
nav: Providers
network: true
overview: 'PDF2MD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Config API, Identity API, Jobs API, and 9 more. Tagged areas include PDF, Conversion, Markdown, and OCR.


  The PDF2MD catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PDF2MD''s developer surface includes support, pricing, documentation, changelog, engineering blog, API reference, authentication, and 19 more developer resources.'
plans:
- name: PDF2MD Plans Pricing
  plan_count: 3
  slug: pdf2md-dev-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: PDF2MD API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 8
  slug: pdf2md-dev-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PDF2MD Authentication
  slug: pdf2md-dev-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PDF2MD Domain Security
  slug: pdf2md-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdf2md-dev
tags:
- PDF
- Conversion
- Markdown
- OCR
website: https://pdf2md.dev/
---
