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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: FastSpring Agentic Access
  operation_count: 51
  slug: fastspring-agentic-access
  summary_line: 51 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Accounts API from FastSpring — 3 operation(s) for accounts.
  name: FastSpring Accounts API
  slug: fastspring-accounts-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Coupons API from FastSpring — 3 operation(s) for coupons.
  name: FastSpring Coupons API
  slug: fastspring-coupons-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Data API from FastSpring — 4 operation(s) for data.
  name: FastSpring Data API
  slug: fastspring-data-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Events API from FastSpring — 2 operation(s) for events.
  name: FastSpring Events API
  slug: fastspring-events-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Invoices API from FastSpring — 2 operation(s) for invoices.
  name: FastSpring Invoices API
  slug: fastspring-invoices-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Orders API from FastSpring — 2 operation(s) for orders.
  name: FastSpring Orders API
  slug: fastspring-orders-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Products API from FastSpring — 3 operation(s) for products.
  name: FastSpring Products API
  slug: fastspring-products-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Quotes API from FastSpring — 3 operation(s) for quotes.
  name: FastSpring Quotes API
  slug: fastspring-quotes-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Returns API from FastSpring — 2 operation(s) for returns.
  name: FastSpring Returns API
  slug: fastspring-returns-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Sessions API from FastSpring — 5 operation(s) for sessions.
  name: FastSpring Sessions API
  slug: fastspring-sessions-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Subscriptions API from FastSpring — 7 operation(s) for subscriptions.
  name: FastSpring Subscriptions API
  slug: fastspring-subscriptions-api
- baseURL: https://api.fastspring.com
  baseurl_source: declared
  description: The Webhooks API from FastSpring — 1 operation(s) for webhooks.
  name: FastSpring Webhooks API
  slug: fastspring-webhooks-api
artifact_total: 31
asyncapis:
- description: AsyncAPI 2.6 description of FastSpring's outbound webhook surface. FastSpring delivers events to a seller-configured HTTPS endpoint as HTTP POSTs with a JSON envelope of one or more events. Each reque
  name: FastSpring Webhooks
  slug: fastspring-asyncapi
collections:
- collection_type: open
  name: FastSpring Accounts API
  slug: open-fastspring-accounts-api
- collection_type: open
  name: FastSpring Accounts Coupons API
  slug: open-fastspring-coupons-api
- collection_type: open
  name: FastSpring Accounts Data API
  slug: open-fastspring-data-api
- collection_type: open
  name: FastSpring Accounts Events API
  slug: open-fastspring-events-api
- collection_type: open
  name: FastSpring Accounts Invoices API
  slug: open-fastspring-invoices-api
- collection_type: open
  name: FastSpring Accounts Orders API
  slug: open-fastspring-orders-api
- collection_type: open
  name: FastSpring Accounts Products API
  slug: open-fastspring-products-api
- collection_type: open
  name: FastSpring Accounts Quotes API
  slug: open-fastspring-quotes-api
- collection_type: open
  name: FastSpring Accounts Returns API
  slug: open-fastspring-returns-api
- collection_type: open
  name: FastSpring Accounts Sessions API
  slug: open-fastspring-sessions-api
- collection_type: open
  name: FastSpring Accounts Subscriptions API
  slug: open-fastspring-subscriptions-api
- collection_type: open
  name: FastSpring Accounts Webhooks API
  slug: open-fastspring-webhooks-api
- collection_type: open
  name: FastSpring API
  slug: open-fastspring
common:
- group: other
  href: https://artifacts.apis.io/fastspring/capabilities/fastspring-capability-edges.yml
  title: FastSpring Business Capability Map
  type: CapabilityMap
  url: capabilities/fastspring-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastspring/agentic-access/fastspring-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastspring-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fastspring/security/fastspring-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fastspring-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fastspring/security/fastspring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastspring-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fastspring/authentication/fastspring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastspring-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FastSpring
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fastspring
- group: company
  title: ''
  type: Website
  url: https://fastspring.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fastspring.com
- group: commercial
  title: ''
  type: Pricing
  url: https://fastspring.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://fastspring.com/contact-sales
- group: other
  title: ''
  type: App Dashboard
  url: https://app.fastspring.com
- group: operate
  title: ''
  type: Support
  url: https://fastspring.com/support
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.fastspring.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://fastspring.com/blog/feed/
created: '2026-05-11'
description: FastSpring is a full-service ecommerce and merchant-of-record platform for SaaS, software, and digital product companies, handling global payments, tax compliance, subscription billing, checkout, and revenue management. The FastSpring API is a REST interface for managing orders, subscriptions, products, coupons, customers, and webhook events, secured via HTTP Basic Authentication using credentials issued from the FastSpring App Dashboard and with HMAC SHA-256 signing available for webhook payload verification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fastspring.png
layout: provider
modified: '2026-05-30'
name: FastSpring
nav: Providers
network: true
overview: 'FastSpring publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Coupons API, Data API, and 9 more. Tagged areas include E-Commerce, Merchant of Record, Subscription Billing, Payments, and SaaS Billing.


  The FastSpring catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FastSpring''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: FastSpring — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: fastspring-asyncapi-spectral-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 54.6
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 8.3
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fastspring/fastspring-2026-06-20T181053.png
security:
- kind: authentication
  name: FastSpring Authentication
  slug: fastspring-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FastSpring Domain Security
  slug: fastspring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FastSpring Trust Center
  slug: fastspring-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: fastspring
tags:
- E-Commerce
- Merchant of Record
- Subscription Billing
- Payments
- SaaS Billing
- Checkout
- Tax Compliance
website: https://fastspring.com
---
