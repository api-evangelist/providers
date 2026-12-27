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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gigstack API v2 — REST API for CFDI 4.0 invoicing, payments, collections, clients, services, receipts, retentions, webhooks and SAT catalogs in Mexico. Bearer JWT authentication; cursor pagination; st
  name: Gigstack API
  slug: gigstack-api
artifact_total: 5
asyncapis:
- description: ''
  name: Gigstack Webhooks
  slug: gigstack-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.gigstack.pro/rss.xml
- group: auth
  href: https://artifacts.apis.io/gigstack/security/gigstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigstack.pro
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.gigstack.pro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gigstack.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gigstack.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gigstack.io/welcome-to-gigstack-api-1385870m0
- group: company
  title: ''
  type: Blog
  url: https://blog.gigstack.pro/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.gigstack.pro/
- group: operate
  title: ''
  type: Support
  url: mailto:hola@gigstack.pro
- group: start
  title: ''
  type: SignUp
  url: https://app.gigstack.pro/register
- group: start
  title: ''
  type: Login
  url: https://app.gigstack.pro/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pro-gigstack.s3.us-east-2.amazonaws.com/legal/terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pro-gigstack.s3.us-east-2.amazonaws.com/legal/privacy.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/disruptive-learning
- group: agent
  href: https://artifacts.apis.io/gigstack/llms/gigstack-llms.txt
  title: gigstack API llms.txt
  type: LLMsTxt
  url: llms/gigstack-llms.txt
- group: auth
  href: https://artifacts.apis.io/gigstack/authentication/gigstack-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/gigstack-authentication.yml
- group: design
  href: https://artifacts.apis.io/gigstack/conventions/gigstack-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/gigstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/gigstack/conventions/gigstack-conventions.yml
  title: Idempotency (idempotency_key on payments)
  type: Idempotency
  url: conventions/gigstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/gigstack/errors/gigstack-error-codes.yml
  title: Standardized error codes
  type: ErrorCatalog
  url: errors/gigstack-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gigstack/asyncapi/gigstack-webhooks.yml
  title: Webhook event catalog
  type: Webhooks
  url: asyncapi/gigstack-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gigstack/lifecycle/gigstack-lifecycle.yml
  title: API lifecycle
  type: Lifecycle
  url: lifecycle/gigstack-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gigstack/lifecycle/gigstack-lifecycle.yml
  title: v1 deprecation / migration policy
  type: Deprecation
  url: lifecycle/gigstack-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/gigstack/packages/gigstack-packages.yml
  title: Published packages
  type: Packages
  url: packages/gigstack-packages.yml
- group: agent
  href: https://artifacts.apis.io/gigstack/mcp/gigstack-mcp.yml
  title: Official gigstack MCP server
  type: MCPServer
  url: mcp/gigstack-mcp.yml
- group: build
  href: https://artifacts.apis.io/gigstack/cli/gigstack-cli.yml
  title: gigstack CLI
  type: CLI
  url: cli/gigstack-cli.yml
- group: start
  href: https://artifacts.apis.io/gigstack/sandbox/gigstack-sandbox.yml
  title: Test-mode / sandbox
  type: Sandbox
  url: sandbox/gigstack-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gigstack/conformance/gigstack-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/gigstack-conformance.yml
- group: design
  href: https://artifacts.apis.io/gigstack/components/gigstack-components.yml
  title: Hosted portals
  type: Components
  url: components/gigstack-components.yml
- group: other
  href: https://artifacts.apis.io/gigstack/privacy/gigstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gigstack-privacy-policy.yml
created: '2026-07-17'
description: Gigstack (gigstack.pro) is a Mexican fintech and revenue-automation platform that automates electronic invoicing and tax compliance for businesses operating in Mexico. It generates CFDI 4.0 fiscal invoices through the SAT/PAC stamping pipeline, runs collections (cobranza) and accounts-receivable workflows, offers self-invoicing (autofactura) and customer portals, and performs automated SAT reconciliation and bulk SAT downloads (descarga masiva). Its REST API (v2, https://api.gigstack.io/v2) exposes clients, services, invoices (income/egress/draft/payment-complement), payments, receipts, retentions, teams, users, webhooks and SAT catalogs, with an official CLI and MCP server for terminal and agent workflows. Backed by 500 Global.
image: https://gigstack.pro/images/webclip.png
layout: provider
mcp_servers:
- description: Official gigstack MCP server exposing the gigstack API (Mexican invoice and payment automation - CFDI, payments, clients, receipts) to MCP-capable agents. Published to npm by a gigstack.io maintainer.
  name: Official gigstack MCP server
  slug: mcp-gigstack
modified: '2026-10-06'
name: Gigstack
nav: Providers
network: true
overview: 'Gigstack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Invoicing, CFDI, and SAT.


  The Gigstack catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Gigstack''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 23 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 36.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 36.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigstack/gigstack-2026-07-25T215817.png
security:
- kind: authentication
  name: Gigstack Authentication
  slug: gigstack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gigstack Domain Security
  slug: gigstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigstack
tags:
- Company
- Fintech
- Invoicing
- CFDI
- SAT
- Tax Compliance
- Payments
- Billing
- Collection
- Mexico
- Accounts Receivable
website: https://gigstack.pro
---
