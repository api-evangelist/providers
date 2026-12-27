---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://www.converted.in/pricing
  - https://app.converted.in/register
  - https://developer.converted.in/api-1/getting-started
  trial: true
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The one API surface Convertedin hosts itself. A merchant''s storefront (Magento, Salla, or a custom platform) POSTs commerce events into Convertedin — orders, customers, products, collections, and app '
  name: Convertedin Webhook Ingest API
  slug: convertedin-webhook-ingest-api
- description: The contract a merchant on a custom e-commerce platform IMPLEMENTS so that Convertedin can pull its catalogue and customer data. Convertedin is the client here, not the server, which is why the base U
  name: Convertedin Store Connector API
  slug: convertedin-store-connector-api
- description: A second merchant-implemented contract, aimed at loyalty and point-of-sale vendors. GET endpoints for /api/store-info, /api/products, /api/orders and /api/customers on the vendor's own host, authentic
  name: Convertedin Loyalty & POS Integration API
  slug: convertedin-loyalty-pos-integration-api
artifact_total: 9
asyncapis:
- description: ''
  name: Pinoffer Webhooks
  slug: pinoffer-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://convertedin.com
- group: company
  title: ''
  type: About
  url: https://convertedin.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convertedin.com/archive/Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convertedin.com/archive/Privacy-Policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/convertedin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.converted.in
- group: docs
  title: ''
  type: Documentation
  url: https://developer.converted.in
- group: docs
  title: ''
  type: APIReference
  url: https://developer.converted.in/api-1/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.converted.in/api-1/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.converted.in/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.converted.in/register
- group: start
  title: ''
  type: Login
  url: https://app.converted.in/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.converted.in/
- group: design
  href: https://artifacts.apis.io/pinoffer/lifecycle/pinoffer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinoffer-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pinoffer/authentication/pinoffer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinoffer-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinoffer/conventions/pinoffer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinoffer-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinoffer/errors/pinoffer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinoffer-problem-types.yml
- group: build
  href: https://artifacts.apis.io/pinoffer/packages/pinoffer-packages.yml
  title: ''
  type: Packages
  url: packages/pinoffer-packages.yml
- group: build
  href: https://artifacts.apis.io/pinoffer/packages/pinoffer-packages.yml
  title: ''
  type: SDKs
  url: packages/pinoffer-packages.yml
- group: design
  href: https://artifacts.apis.io/pinoffer/asyncapi/pinoffer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pinoffer-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pinoffer/llms/pinoffer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinoffer-llms.txt
- group: design
  href: https://artifacts.apis.io/pinoffer/conformance/pinoffer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinoffer-conformance.yml
- group: design
  href: https://artifacts.apis.io/pinoffer/data-model/pinoffer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinoffer-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinoffer/components/pinoffer-components.yml
  title: ''
  type: Components
  url: components/pinoffer-components.yml
- group: commercial
  href: https://artifacts.apis.io/pinoffer/plans/pinoffer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinoffer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pinoffer/rate-limits/pinoffer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinoffer-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/pinoffer/security/pinoffer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinoffer-domain-security.yml
created: '2026-07-17'
description: 'Pinoffer is the API Evangelist network profile for Convertedin (converted.in / convertedin.com), the MENA-focused marketing operating system for e-commerce founded in Cairo in 2019 by Mohamed Fergany, Mohamed Atef and Mustafa Raslan. "PinOffer" is the company''s former name and is still the identifier used by 500 Global, Crunchbase, MAGNiTT and LinkedIn, which is why the network entry carries it. Backed by Merak Capital, 500 Global and MSAS, Convertedin operates across Egypt, Saudi Arabia, the UAE and Brazil, and sells a unified growth platform covering store analytics, a commerce pixel, segmentation, SMS and email automation, and multi-channel ad buying on Meta, TikTok, Snapchat and Google — plus the Converted Pay, Flyerz, Leads and Orders products. Convertedin DOES run a public developer program at developer.converted.in, contrary to the earlier enrichment pass on this repo: it publishes an llms.txt-indexed documentation set covering a live webhook ingest API at app.converted.in,
  two merchant-implemented data-sync contracts (Store Connector and Loyalty/POS), a browser pixel SDK, first-party Android and iOS SDKs, and a Flyerz DSP iframe embed. What it does not publish is any machine-readable contract — no OpenAPI, AsyncAPI, GraphQL schema, MCP server or agent card exists on any Convertedin host.'
finops:
- has_sources: true
  method: derived
  name: Pinoffer Finops
  primary_unit: ''
  service_category: ''
  slug: pinoffer-finops
  template: true
image: https://framerusercontent.com/images/mru1tCz0BzvuFna3W9s3gStqS5A.png
layout: provider
modified: '2026-08-12'
name: Pinoffer
nav: Providers
network: true
overview: 'Pinoffer is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Marketing Technology, E-Commerce, and Marketing Automation.


  The Pinoffer catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Pinoffer''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, authentication, and 21 more developer resources.'
plans:
- name: Pinoffer Plans Pricing
  plan_count: 3
  slug: pinoffer-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Pinoffer Rate Limits
  slug: pinoffer-rate-limits
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 40.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 39.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pinoffer/pinoffer-2026-08-17T081239.png
security:
- kind: authentication
  name: Pinoffer Authentication
  slug: pinoffer-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Pinoffer Domain Security
  slug: pinoffer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pinoffer
tags:
- Company
- AdTech
- Marketing Technology
- E-Commerce
- Marketing Automation
- Customer Data
- Lead Generation
- Payments
- Emerging Markets
- MENA
- Advertising
- Webhook
website: https://convertedin.com
---
