---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single JSON API for issuing, receiving, and archiving locally compliant invoices — e-invoicing, PEPPOL exchange, fiscalization, and real-time tax reporting across 30+ countries. Uses a custom IoT conn
  name: DDD Invoices EUeInvoices API
  slug: ddd-invoices-eueinvoices-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://dddinvoices.com
- group: docs
  title: ''
  type: Documentation
  url: https://dddinvoices.com/documentation-e-invoicing
- group: docs
  title: ''
  type: APIReference
  url: https://api.dddinvoices.com/public-api-playground
- group: start
  title: ''
  type: Quickstart
  url: https://dddinvoices.com/builders
- group: commercial
  title: ''
  type: Pricing
  url: https://dddinvoices.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dddinvoices.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.dddinvoices.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dddinvoices.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dddinvoices.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://dddinvoices.com/learn
- group: operate
  title: ''
  type: Support
  url: https://calendly.com/ddd-invoices/30min-intro
- group: operate
  title: ''
  type: SLA
  url: https://dddinvoices.com/service-support-level-agreements
- group: auth
  title: ''
  type: Compliance
  url: https://dddinvoices.com/data-processing
- group: agent
  href: https://artifacts.apis.io/ddd-invoices/llms/ddd-invoices-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ddd-invoices-llms.txt
- group: auth
  href: https://artifacts.apis.io/ddd-invoices/authentication/ddd-invoices-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ddd-invoices-authentication.yml
- group: design
  href: https://artifacts.apis.io/ddd-invoices/conventions/ddd-invoices-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ddd-invoices-conventions.yml
- group: start
  href: https://artifacts.apis.io/ddd-invoices/sandbox/ddd-invoices-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ddd-invoices-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ddd-invoices/mcp/ddd-invoices-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ddd-invoices-mcp.yml
- group: design
  href: https://artifacts.apis.io/ddd-invoices/conformance/ddd-invoices-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ddd-invoices-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ddd-invoices/security/ddd-invoices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ddd-invoices-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ddd-invoices/terms/ddd-invoices-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ddd-invoices-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ddd-invoices/privacy/ddd-invoices-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ddd-invoices-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ddd-invoices/eligibility/ddd-invoices-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ddd-invoices-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ddd-invoices/data-license/ddd-invoices-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ddd-invoices-data-license.yml
created: '2026-07-17'
description: DDD Invoices is a unified e-invoicing, fiscalization, and real-time tax reporting compliance platform delivered as a single API. It lets software companies, ERPs, SaaS platforms, e-commerce systems, marketplaces, payment providers, and POS vendors issue, receive, and archive locally compliant invoices across 30+ countries without building country-specific tax integrations. The platform handles B2B and B2G e-invoicing over the PEPPOL network, national real-time reporting and fiscalization mandates, AI-assisted invoice document processing, and long-term compliant archival, exposing it all through one JSON API with test and production connection keys. Backed by 500 Global, it raised a USD 1.3M seed round.
image: https://dddinvoices.com/og/default.png
layout: provider
modified: '2026-07-18'
name: DDD Invoices
nav: Providers
network: true
overview: 'DDD Invoices is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Invoicing, Fiscalization, Tax Compliance, and Real-Time Reporting.


  DDD Invoices'' developer surface includes documentation, API reference, quickstart, pricing, signup flow, engineering blog, support, and 17 more developer resources.'
random_paper: 9
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 31.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 33.3
  provenance:
    conformance: first-party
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ddd-invoices/ddd-invoices-2026-07-25T211507.png
security:
- kind: authentication
  name: DDD Invoices Authentication
  slug: ddd-invoices-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DDD Invoices Domain Security
  slug: ddd-invoices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ddd-invoices
tags:
- Company
- E-Invoicing
- Fiscalization
- Tax Compliance
- Real-Time Reporting
- Peppol
- Invoicing
website: https://dddinvoices.com
---
