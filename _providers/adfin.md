---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 38.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Invoicing, payments and credit-control API — customers, invoices, payment requests, direct-debit mandates, payments and signed webhooks.
  name: Adfin API
  slug: adfin-api
artifact_total: 8
asyncapis:
- description: ''
  name: Adfin Webhooks
  slug: adfin-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/adfin/plans/adfin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adfin-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://adfin.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.adfin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adfin.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developer.adfin.com/reference/welcome-1
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adfin.com/products/direct-integration/guides/get-started/1_get-access
- group: operate
  title: ''
  type: Support
  url: https://support.adfin.com/en/
- group: company
  title: ''
  type: Blog
  url: https://adfin.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.adfin.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Adfin-Engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://adfin.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.adfin.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://console.adfin.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adfin.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adfin.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/adfin/authentication/adfin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adfin-authentication.yml
- group: design
  href: https://artifacts.apis.io/adfin/conventions/adfin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adfin-conventions.yml
- group: design
  href: https://artifacts.apis.io/adfin/conventions/adfin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adfin-conventions.yml
- group: design
  href: https://artifacts.apis.io/adfin/asyncapi/adfin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adfin-webhooks.yml
- group: build
  href: https://artifacts.apis.io/adfin/packages/adfin-packages.yml
  title: ''
  type: Packages
  url: packages/adfin-packages.yml
- group: build
  href: https://artifacts.apis.io/adfin/packages/adfin-packages.yml
  title: ''
  type: SDKs
  url: packages/adfin-packages.yml
- group: agent
  href: https://artifacts.apis.io/adfin/mcp/adfin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adfin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adfin/llms/adfin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adfin-llms.txt
- group: agent
  href: https://artifacts.apis.io/adfin/well-known/adfin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adfin-well-known.yml
- group: start
  href: https://artifacts.apis.io/adfin/sandbox/adfin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adfin-sandbox.yml
- group: design
  href: https://artifacts.apis.io/adfin/data-model/adfin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adfin-data-model.yml
- group: design
  href: https://artifacts.apis.io/adfin/conformance/adfin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adfin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adfin/security/adfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adfin-domain-security.yml
- group: other
  href: https://artifacts.apis.io/adfin/privacy/adfin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adfin-privacy-policy.yml
created: '2026-07-17'
description: Adfin is a London-based fintech that combines payment collection and AI-powered credit control so businesses get paid faster. Its developer platform exposes invoicing, payments and credit-control APIs — create and activate invoices, issue payment requests with hosted payment pages, set up direct-debit mandates, and reconcile payments — plus signed webhooks for real-time invoice, mandate and payment events. Authentication is OAuth 2.0 (client-credentials for platforms, authorization-code for biller authorization), with an official Node.js SDK and a first-party MCP server for agent-driven invoicing. Adfin is a portfolio company of Index Ventures.
finops:
- has_sources: true
  method: derived
  name: Adfin Finops
  primary_unit: card payment
  service_category: ''
  slug: adfin-finops
  template: false
image: https://assets.adfin.com/frontend-resources/favicon/web-app-manifest-512x512.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 3 tools listed.
  name: Adfin MCP Server
  slug: adfin
modified: '2026-07-17'
name: Adfin
nav: Providers
network: true
overview: 'Adfin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Invoicing, and Credit Control.


  The Adfin catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Adfin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 22 more developer resources.'
plans:
- name: Adfin Plans Pricing
  plan_count: 11
  slug: adfin-plans-pricing
- name: Adfin Price Estimates
  plan_count: 0
  slug: adfin-price-estimates
random_paper: 34
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    base: 45.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 46.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adfin/adfin-2026-07-25T181629.png
security:
- kind: authentication
  name: Adfin Authentication
  slug: adfin-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Adfin Domain Security
  slug: adfin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: adfin
tags:
- Company
- Fintech
- Payments
- Invoicing
- Credit Control
- Direct Debit
- Billing
- Accounts Receivable
- United Kingdom
website: https://adfin.com
---
