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
    error_semantics: derived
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for merchants to originate Aplazo installment loans at checkout, retrieve loan status, and process refunds and cancellations. Credentials (apiToken + merchantId) are exchanged at POST /api/au
  name: Aplazo Merchant Payment API
  slug: aplazo-merchant-payment-api
artifact_total: 6
asyncapis:
- description: ''
  name: Aplazo Webhooks
  slug: aplazo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/aplazo/hosts/aplazo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aplazo-hosts.yml
- group: build
  href: https://artifacts.apis.io/aplazo/integrations/aplazo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aplazo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aplazo/vendors/aplazo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aplazo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aplazo.mx/newsroom
- group: company
  title: ''
  type: Blog
  url: https://aplazo.mx/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aplazo/php.aplazo-magento-2-payment-gateway/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aplazo/php.aplazo-magento-2-payment-gateway/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/aplazo/php.aplazo-magento-2-payment-gateway/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://aplazo.mx/pages/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aplazo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aplazo.mx/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aplazo.mx/privacy-and-policy
- group: operate
  title: ''
  type: Support
  url: mailto:soporte@aplazo.mx
- group: build
  href: https://artifacts.apis.io/aplazo/packages/aplazo-packages.yml
  title: ''
  type: Packages
  url: packages/aplazo-packages.yml
- group: build
  href: https://artifacts.apis.io/aplazo/packages/aplazo-packages.yml
  title: ''
  type: SDKs
  url: packages/aplazo-packages.yml
- group: auth
  href: https://artifacts.apis.io/aplazo/authentication/aplazo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aplazo-authentication.yml
- group: design
  href: https://artifacts.apis.io/aplazo/conventions/aplazo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aplazo-conventions.yml
- group: design
  href: https://artifacts.apis.io/aplazo/conventions/aplazo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aplazo-conventions.yml
- group: agent
  href: https://artifacts.apis.io/aplazo/mcp/aplazo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aplazo-mcp.yml
- group: design
  href: https://artifacts.apis.io/aplazo/errors/aplazo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aplazo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aplazo/lifecycle/aplazo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aplazo-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/aplazo/sandbox/aplazo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aplazo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/aplazo/data-model/aplazo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aplazo-data-model.yml
- group: design
  href: https://artifacts.apis.io/aplazo/asyncapi/aplazo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aplazo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/aplazo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aplazo/security/aplazo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aplazo-domain-security.yml
coverage:
  checked: '2026-12-12'
  detail: Provider's documentation site renders via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://aplazo.mx/pages/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Aplazo is a Mexican buy now, pay later (BNPL) payment platform that lets shoppers split online and in-store purchases into installments without a credit card, paying over time directly from their bank account. For merchants, Aplazo exposes a REST payment API (api.aplazo.mx) and official e-commerce plugins (Magento 2, VTEX, Shopify, PrestaShop, Tiendanube) to originate loans at checkout, retrieve loan status, and process refunds and cancellations. Merchants authenticate with an apiToken and merchantId to obtain a short-lived JWT bearer token, then create loans that redirect the customer to Aplazo to complete financing. Aplazo is backed by QED Investors and operates in Mexico, settling in Mexican pesos (MXN).
image: https://aplazoassets.s3.us-west-2.amazonaws.com/icons/aplazo/favicon.ico
layout: provider
modified: '2026-10-06'
name: Aplazo
nav: Providers
network: true
overview: 'Aplazo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Buy Now Pay Later, Installments, and Fintech.


  The Aplazo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Aplazo''s developer surface includes engineering blog, support, authentication, sandbox, and 22 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 19.5
      score: 7.6
      weight: 0.15
    - against: base
      contribution: -0.25
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  open_source:
    applies: true
    score: 25.0
  previous_composite: 25.4
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aplazo/aplazo-2026-07-25T200637.png
security:
- kind: authentication
  name: Aplazo Authentication
  slug: aplazo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Aplazo Domain Security
  slug: aplazo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: offer-aplazo-buy-now-pay-later-at-checkout
  slug: aplazo-checkout-loan
  url: https://artifacts.apis.io/aplazo/skills/aplazo-checkout-loan.md
- name: refund-or-cancel-an-aplazo-loan
  slug: aplazo-refund-loan
  url: https://artifacts.apis.io/aplazo/skills/aplazo-refund-loan.md
slug: aplazo
tags:
- Company
- Payments
- Buy Now Pay Later
- Installments
- Fintech
- Lending
- Mexico
- Checkout
- E-Commerce
website: https://aplazo.mx/pages/home
---
