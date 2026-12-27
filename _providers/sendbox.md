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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for requesting shipping quotes, creating local and international shipments, calculating landed cost (taxes, duties and fees), tracking shipments with webhook callbacks, and reading a user's s
  name: Sendbox Shipping API
  slug: sendbox-shipping-api
- description: 'REST API for integrating Sendbox payments: read a payment profile and wallet balance and retrieve virtual accounts customers use to fund their wallet.'
  name: Sendbox Payments API
  slug: sendbox-payments-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/sendbox/conventions/sendbox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendbox-conventions.yml
- group: start
  href: https://artifacts.apis.io/sendbox/sandbox/sendbox-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendbox-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sendbox/authentication/sendbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendbox-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendbox/errors/sendbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendbox-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sendbox/llms/sendbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendbox-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendbox/mcp/sendbox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendbox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendbox/well-known/sendbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendbox/hosts/sendbox-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sendbox-hosts.yml
- group: build
  href: https://artifacts.apis.io/sendbox/integrations/sendbox-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sendbox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sendbox/vendors/sendbox-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sendbox-vendors.yml
- group: build
  href: https://artifacts.apis.io/sendbox/packages/sendbox-packages.yml
  title: ''
  type: SDKs
  url: packages/sendbox-packages.yml
- group: build
  href: https://artifacts.apis.io/sendbox/packages/sendbox-packages.yml
  title: ''
  type: Packages
  url: packages/sendbox-packages.yml
- group: auth
  href: https://artifacts.apis.io/sendbox/security/sendbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendbox.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendbox.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sendbox.co/api/basics
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sendbox.co/login
- group: start
  title: ''
  type: SignUp
  url: https://m.sendbox.co/signup
- group: start
  title: ''
  type: Login
  url: https://m.sendbox.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendbox.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendbox.co/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://sendbox.co/legal/privacy
created: '2026-12-23'
description: Sendbox is a Lagos, Nigeria based (Y Combinator backed) shipping and social-commerce platform for e-commerce and social sellers, offering local and international deliveries, payments and online shopping. Its developer program exposes a REST Shipping API (shipping quotes, shipment creation, tracking, landed-cost estimates, saved addresses) and a Payments API (payment profile, wallet and virtual accounts), authenticated with a permanent application access token, with a separate staging environment, plus WooCommerce, OpenCart and Magento shipping plugins.
layout: provider
mcp_servers:
- description: 'A GitBook-hosted documentation MCP server advertised by Sendbox in its llms.txt ("Agents can also search and read this documentation through its MCP server"). It exposes the Sendbox API documentation '
  name: Sendbox API Documentation MCP Server
  slug: docs-sendbox-co-gitbook-mcp
modified: '2026-12-23'
name: Sendbox
nav: Providers
network: true
overview: 'Sendbox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Logistics, E-Commerce, and Payments.


  Sendbox''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, and 17 more developer resources.'
plans:
- name: Sendbox Plans Pricing
  plan_count: 0
  slug: sendbox-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Sendbox Rate Limits
  slug: sendbox-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 19.5
      score: 15.3
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sendbox Authentication
  slug: sendbox-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sendbox Domain Security
  slug: sendbox-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendbox
tags:
- Company
- Shipping
- Logistics
- E-Commerce
- Payments
- Nigeria
- Africa
- Deliveries
website: https://sendbox.co
---
