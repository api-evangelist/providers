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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JWT-authenticated REST API for collecting payments (bank payment initiation, cards, MobilePay, BLIK, BNPL / Hire-Purchase), creating and validating Orders, issuing Refunds, generating Payment Links, o
  name: Montonio Payments API (Stargate)
  slug: montonio-payments-api-stargate
- description: 'JWT-authenticated REST API for multi-carrier shipping: list carriers and shipping methods, fetch pickup points and courier services, calculate rates, create and update Shipments, generate and fetch La'
  name: Montonio Shipping API (v2)
  slug: montonio-shipping-api-v2
artifact_total: 11
asyncapis:
- description: ''
  name: Montonio Webhooks
  slug: montonio-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/montonio/plans/montonio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/montonio-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.montonio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.montonio.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.montonio.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.montonio.com/api/stargate/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.montonio.com/api/stargate/checklist
- group: auth
  href: https://artifacts.apis.io/montonio/authentication/montonio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/montonio-authentication.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.montonio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://partner.montonio.com/signup?locale=en_US
- group: start
  title: ''
  type: Login
  url: https://partner.montonio.com/login?locale=en_US
- group: operate
  title: ''
  type: Support
  url: https://help.montonio.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.montonio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.montonio.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.montonio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/montonio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.montonio.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.montonio.com/legal
- group: build
  href: https://artifacts.apis.io/montonio/packages/montonio-packages.yml
  title: ''
  type: Packages
  url: packages/montonio-packages.yml
- group: build
  href: https://artifacts.apis.io/montonio/packages/montonio-packages.yml
  title: ''
  type: SDKs
  url: packages/montonio-packages.yml
- group: design
  href: https://artifacts.apis.io/montonio/components/montonio-components.yml
  title: ''
  type: Components
  url: components/montonio-components.yml
- group: agent
  href: https://artifacts.apis.io/montonio/well-known/montonio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/montonio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/montonio/mcp/montonio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/montonio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/montonio/llms/montonio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/montonio-llms.txt
- group: design
  href: https://artifacts.apis.io/montonio/conformance/montonio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/montonio-conformance.yml
- group: design
  href: https://artifacts.apis.io/montonio/errors/montonio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/montonio-problem-types.yml
- group: build
  href: https://artifacts.apis.io/montonio/errors/montonio-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/montonio-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/montonio/lifecycle/montonio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/montonio-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/montonio/security/montonio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montonio-domain-security.yml
- group: start
  href: https://artifacts.apis.io/montonio/sandbox/montonio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/montonio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/montonio/conventions/montonio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/montonio-conventions.yml
- group: design
  href: https://artifacts.apis.io/montonio/conventions/montonio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/montonio-conventions.yml
- group: design
  href: https://artifacts.apis.io/montonio/data-model/montonio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/montonio-data-model.yml
- group: design
  href: https://artifacts.apis.io/montonio/asyncapi/montonio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/montonio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/montonio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Montonio is an Estonian fintech providing a unified payments and shipping platform for e-commerce merchants across the Baltics, Poland, and Finland. Its developer platform exposes two JWT-authenticated REST APIs: the Payments API (Stargate) for bank payment initiation, card payments, MobilePay, BLIK, and Buy-Now-Pay-Later / Hire-Purchase financing, together with orders, refunds, payment links, checkout sessions and payout reporting; and the Shipping API (v2) for multi-carrier label printing, parcel tracking, pickup points, and shipment management. Montonio serves over 8,000 businesses, ships ready-made plugins for WooCommerce, Magento and PrestaShop, and publishes a first-party JavaScript SDK with embeddable checkout UI components.'
finops:
- has_sources: true
  method: derived
  name: Montonio Finops
  primary_unit: monthly fee
  service_category: ''
  slug: montonio-finops
  template: false
image: https://cdn.prod.website-files.com/6745c818f143d246f266b299/68b9ab2dc787d1c75659148a_Frame%201%20(3).png
layout: provider
modified: '2026-07-20'
name: Montonio
nav: Providers
network: true
overview: 'Montonio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Payment Processing, and Open Banking.


  The Montonio catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Montonio''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Montonio Plans Pricing
  plan_count: 8
  slug: montonio-plans-pricing
- name: Montonio Price Estimates
  plan_count: 0
  slug: montonio-price-estimates
random_paper: 3
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    base: 46.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/montonio/montonio-2026-08-07T184221.png
security:
- kind: authentication
  name: Montonio Authentication
  slug: montonio-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Montonio Domain Security
  slug: montonio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create and validate a Montonio Order
  slug: montonio-create-and-validate-order
  url: https://artifacts.apis.io/montonio/skills/montonio-create-and-validate-order.md
- name: Create a shipment and print a label
  slug: montonio-create-shipment-and-label
  url: https://artifacts.apis.io/montonio/skills/montonio-create-shipment-and-label.md
- name: Refund a Montonio Order idempotently
  slug: montonio-refund-order
  url: https://artifacts.apis.io/montonio/skills/montonio-refund-order.md
slug: montonio
tags:
- Company
- Fintech
- Payments
- Payment Processing
- Open Banking
- E-Commerce
- Shipping
- Logistics
- Financing
- Baltics
- Webhook
- SDK
website: https://www.montonio.com
---
