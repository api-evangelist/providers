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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Server-side order-management endpoints for the Tiptop Direct integration: request capture, void (full or partial), and refund (full or partial) of orders created through the tiptop.js checkout, addres'
  name: Tiptop Direct Order Management API
  slug: tiptop-direct-order-management-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://tiptop.com
- group: auth
  href: https://artifacts.apis.io/tiptop/security/tiptop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiptop-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tiptop.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tiptop.com/direct/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tiptop.com/direct/order-management-apis/capture/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiptopxyz
- group: company
  title: ''
  type: Blog
  url: https://blog.tiptop.xyz/
- group: build
  href: https://artifacts.apis.io/tiptop/packages/tiptop-packages.yml
  title: ''
  type: Packages
  url: packages/tiptop-packages.yml
- group: build
  href: https://artifacts.apis.io/tiptop/packages/tiptop-packages.yml
  title: ''
  type: SDKs
  url: packages/tiptop-packages.yml
- group: design
  href: https://artifacts.apis.io/tiptop/components/tiptop-components.yml
  title: ''
  type: Components
  url: components/tiptop-components.yml
- group: auth
  href: https://artifacts.apis.io/tiptop/authentication/tiptop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiptop-authentication.yml
- group: start
  href: https://artifacts.apis.io/tiptop/sandbox/tiptop-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tiptop-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tiptop/conventions/tiptop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiptop-conventions.yml
- group: design
  href: https://artifacts.apis.io/tiptop/errors/tiptop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiptop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiptop/lifecycle/tiptop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiptop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiptop/conformance/tiptop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiptop-conformance.yml
- group: design
  href: https://artifacts.apis.io/tiptop/data-model/tiptop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiptop-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tiptop/mcp/tiptop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tiptop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tiptop/llms/tiptop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiptop-llms.txt
created: '2026-07-17'
description: 'Tiptop (Tiptop Labs) is the payments company founded by Postmates co-founder Bastian Lehmann that lets shoppers trade in items they already own for instant credit at checkout, alongside pay-over-time options. Merchants integrate through a Shopify payments app, a Salesforce Commerce Cloud cartridge, a Magento 2 module, or the Direct API — the tiptop.js browser library plus server-side order-management endpoints (capture, void, refund) authenticated with an api-key header. Backed by a16z ($23M Series A, 2022). Note: as of July 2026 tiptop.com redirects to mother.ai (Mother Computer Inc.) and its TLS certificate has expired, while docs.tiptop.com, api.tiptop.com, cdn.tiptop.com, and the first-party packages remain live.'
image: https://raw.githubusercontent.com/tiptopxyz/magento/master/view/adminhtml/web/images/tiptop-logo.svg
layout: provider
modified: '2026-09-16'
name: Tiptop
nav: Providers
network: true
overview: 'Tiptop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Trade-In, and Checkout.


  Tiptop''s developer surface includes documentation, getting-started guide, API reference, engineering blog, authentication, sandbox, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 17.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiptop/tiptop-2026-09-02T163815.png
security:
- kind: authentication
  name: Tiptop Authentication
  slug: tiptop-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tiptop Domain Security
  slug: tiptop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tiptop
tags:
- Company
- Payments
- Fintech
- Trade-In
- Checkout
- Commerce
- Pay Over Time
website: https://tiptop.com
---
