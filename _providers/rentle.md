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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Rentle Agentic Access
  operation_count: 28
  slug: rentle-agentic-access
  summary_line: 28 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: API Key-related queries
  name: Rentle API Keys API
  slug: rentle-api-keys-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Category-related queries
  name: Rentle Categories API
  slug: rentle-categories-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Customer-related queries
  name: Rentle Customers API
  slug: rentle-customers-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Discount code-related queries
  name: Rentle Discount Codes API
  slug: rentle-discount-codes-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Inventory-related queries
  name: Rentle Inventory Articles API
  slug: rentle-inventory-articles-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: The Inventory SKUs API from Rentle — 2 operation(s) for inventory skus.
  name: Rentle Inventory SKUs API
  slug: rentle-inventory-skus-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Merchant-related queries
  name: Rentle Merchant API
  slug: rentle-merchant-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Order-related queries
  name: Rentle Orders API
  slug: rentle-orders-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Product-related queries
  name: Rentle Products API
  slug: rentle-products-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: Store-related queries
  name: Rentle Stores API
  slug: rentle-stores-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: 'This section describes API endpoints you can use to configure webhooks. Check the [webhook events section](#tag/WebhooksOverview) for more inforation regarding the webhooks events that Twice delivers '
  name: Rentle Webhooks API
  slug: rentle-webhooks-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: The Order API from Rentle — 0 operation(s) for order.
  name: Rentle Order API
  slug: rentle-order-api
- baseURL: https://api.twicecommerce.com/admin
  baseurl_source: declared
  description: The Product API from Rentle — 0 operation(s) for product.
  name: Rentle Product API
  slug: rentle-product-api
artifact_total: 34
asyncapis:
- description: ''
  name: Rentle Webhooks
  slug: rentle-webhooks
collections:
- collection_type: open
  name: Twice Admin API Keys API
  slug: open-rentle-api-keys-api
- collection_type: open
  name: Twice Admin API Keys Categories API
  slug: open-rentle-categories-api
- collection_type: open
  name: Twice Admin API Keys Customers API
  slug: open-rentle-customers-api
- collection_type: open
  name: Twice Admin API Keys Discount Codes API
  slug: open-rentle-discount-codes-api
- collection_type: open
  name: Twice Admin API Keys Inventory Articles API
  slug: open-rentle-inventory-articles-api
- collection_type: open
  name: Twice Admin API Keys Inventory SKUs API
  slug: open-rentle-inventory-skus-api
- collection_type: open
  name: Twice Admin API Keys Merchant API
  slug: open-rentle-merchant-api
- collection_type: open
  name: Twice Admin API Keys Orders API
  slug: open-rentle-orders-api
- collection_type: open
  name: Twice Admin API Keys Products API
  slug: open-rentle-products-api
- collection_type: open
  name: Twice Admin API Keys Stores API
  slug: open-rentle-stores-api
- collection_type: open
  name: Twice Admin API Keys Webhooks API
  slug: open-rentle-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/rentle/plans/rentle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentle-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rentle/capabilities/rentle-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/rentle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rentle/skills/rentle-create-order.md
  title: ''
  type: AgentSkill
  url: skills/rentle-create-order.md
- group: agent
  href: https://artifacts.apis.io/rentle/mcp/rentle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rentle-mcp.yml
- group: other
  href: https://artifacts.apis.io/rentle/overlays/rentle-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rentle-admin-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rentle/agentic-access/rentle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rentle/security/rentle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twicecommerce.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.twicecommerce.com/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://www.twicecommerce.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.rentle.io/admin/
- group: operate
  title: ''
  type: Support
  url: https://support.twicecommerce.com
- group: company
  title: ''
  type: Blog
  url: https://www.twicecommerce.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rentle
- group: commercial
  title: ''
  type: Pricing
  url: https://www.twicecommerce.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.twicecommerce.com/signup
- group: start
  title: ''
  type: Login
  url: https://admin.twicecommerce.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firebasestorage.googleapis.com/v0/b/rentle-prod.appspot.com/o/rentle-tos-pricing%2Ftos%2FTwice%20Commerce%20Terms%20and%20Conditions%20v.6.4.pdf?alt=media&token=eb7ee536-cb6c-4476-84fd-277e45e4a304
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twicecommerce.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.twicecommerce.com
- group: operate
  href: https://artifacts.apis.io/rentle/changelog/rentle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rentle-changelog.yml
- group: design
  href: https://artifacts.apis.io/rentle/lifecycle/rentle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rentle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rentle/components/rentle-components.yml
  title: ''
  type: Components
  url: components/rentle-components.yml
- group: agent
  href: https://artifacts.apis.io/rentle/llms/rentle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentle-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rentle/terms/rentle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rentle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rentle/eligibility/rentle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rentle-eligibility.yml
created: '2026-07-17'
description: Rentle, now operating as Twice Commerce, is a Helsinki-founded (2018) circular-commerce platform that lets merchants run rentals, resale, and subscriptions from one system. Its Twice Admin API (OpenAPI 3.0.0, date-based version 2023-02-01) exposes categories, customers, inventory articles, SKUs, products, orders, stores, merchant details, discount codes, API keys, and webhooks over a REST interface authenticated with HTTP Basic API keys. Outbound webhooks cover nine order and product lifecycle events. This profile was enriched by the API Evangelist pipeline from Rentle/Twice Commerce public developer surfaces.
finops:
- has_sources: true
  method: derived
  name: Rentle Finops
  primary_unit: onboarding
  service_category: ''
  slug: rentle-finops
  template: false
image: https://www.twicecommerce.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Rentle
nav: Providers
network: true
overview: 'Rentle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including API Keys API, Categories API, Customers API, and 10 more. Tagged areas include Company, Rentals, Commerce, E-Commerce, and Circular Economy.


  The Rentle catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rentle''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, changelog, and 19 more developer resources.'
plans:
- name: Rentle Plans Pricing
  plan_count: 9
  slug: rentle-plans-pricing
- name: Rentle Price Estimates
  plan_count: 0
  slug: rentle-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Rentle API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 9
  slug: rentle-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.13
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 58.4
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 84.6
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rentle/rentle-2026-08-17T081515.png
security:
- kind: authentication
  name: Rentle Authentication
  slug: rentle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rentle Domain Security
  slug: rentle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a rental order in Rentle (Twice Commerce)
  slug: rentle-create-order
- name: Subscribe to Rentle order and product webhooks
  slug: rentle-subscribe-webhooks
slug: rentle
tags:
- Company
- Rentals
- Commerce
- E-Commerce
- Circular Economy
- Resale
- Subscription
- Booking
- Webhook
- Software-as-a-Service
website: https://www.twicecommerce.com/
---
