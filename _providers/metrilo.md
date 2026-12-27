---
access_model:
  confidence: high
  label: 14-day free trial, then paid plans from $199/mo
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - authentication
  - https://www.metrilo.com/pricing
  trial: true
  try_now: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Metrilo Agentic Access
  operation_count: 10
  slug: metrilo-agentic-access
  summary_line: 10 operations · 10 acting
api_count: 2
apis:
- baseURL: https://trk.mtrl.me/v2
  baseurl_source: declared
  description: The Category API from Metrilo — 2 operation(s) for category.
  name: Metrilo Category API
  phrasing_intents:
  - id: categoryOperation
    intent: Add or update a category
    question: How do I add a new category to Metrilo?
  - id: categoryBatchOperation
    intent: Add or update several categories at once
    question: Can I add or update many categories in one request?
  phrasing_ops: 2
  slug: metrilo-category-api
- baseURL: https://trk.mtrl.me/v2
  baseurl_source: declared
  description: The Customer API from Metrilo — 4 operation(s) for customer.
  name: Metrilo Customer API
  phrasing_intents:
  - id: customerOperation
    intent: Add or update a customer
    question: How do I add a new customer or update an existing one in Metrilo?
  - id: customerTagOperation
    intent: Add tags to a customer
    question: How do I tag an existing customer?
  - id: customerUntagOperation
    intent: Remove tags from a customer
    question: How do I remove tags from a customer?
  - id: customerBatchOperation
    intent: Add or update many customers at once
    question: How do I bulk add or update customers?
  phrasing_ops: 4
  slug: metrilo-customer-api
- baseURL: https://trk.mtrl.me/v2
  baseurl_source: declared
  description: The Order API from Metrilo — 2 operation(s) for order.
  name: Metrilo Order API
  phrasing_intents:
  - id: orderOperation
    intent: Track a single order
    question: How do I send one order to Metrilo for tracking?
  - id: orderBatchOperation
    intent: Track multiple orders in one request
    question: Can I send several orders in a single request?
  phrasing_ops: 2
  slug: metrilo-order-api
- baseURL: https://trk.mtrl.me/v2
  baseurl_source: declared
  description: The Product API from Metrilo — 2 operation(s) for product.
  name: Metrilo Product API
  phrasing_intents:
  - id: productOperation
    intent: Add or update a product
    question: How do I add a new product to Metrilo?
  - id: productBatchOperation
    intent: Add or update several products at once
    question: Can I send a batch of product records in one request?
  phrasing_ops: 2
  slug: metrilo-product-api
artifact_total: 18
collections:
- collection_type: open
  name: Metrilo Tracking & CRM Categories API
  slug: open-metrilo-categories-api
- collection_type: open
  name: Metrilo Tracking & CRM Categories Customers API
  slug: open-metrilo-customers-api
- collection_type: open
  name: Metrilo Tracking & CRM Categories Orders API
  slug: open-metrilo-orders-api
- collection_type: open
  name: Metrilo Tracking & CRM Categories Products API
  slug: open-metrilo-products-api
common:
- group: operate
  href: https://artifacts.apis.io/metrilo/rate-limits/metrilo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metrilo-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/metrilo/capabilities/metrilo-capability-edges.yml
  title: Metrilo Business Capability Map
  type: CapabilityMap
  url: capabilities/metrilo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.metrilo.com/
- group: agent
  href: https://artifacts.apis.io/metrilo/agentic-access/metrilo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metrilo-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/metrilo/overlays/metrilo-tracking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metrilo-tracking-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/metrilo/security/metrilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metrilo-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/Metrilo/custom-integration
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metrilo.com
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/apis/metrilo/api/2.1.1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metrilo.com/en/collections/57629-getting-started-with-metrilo
- group: operate
  title: ''
  type: Support
  url: https://docs.metrilo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Metrilo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metrilo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.metrilo.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.metrilo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metrilo.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metrilo.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/metrilo/authentication/metrilo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metrilo-authentication.yml
- group: design
  href: https://artifacts.apis.io/metrilo/conventions/metrilo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metrilo-conventions.yml
- group: design
  href: https://artifacts.apis.io/metrilo/errors/metrilo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metrilo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metrilo/data-model/metrilo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metrilo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/metrilo/mcp/metrilo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metrilo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metrilo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/metrilo/packages/metrilo-packages.yml
  title: ''
  type: Packages
  url: packages/metrilo-packages.yml
- group: build
  href: https://artifacts.apis.io/metrilo/packages/metrilo-packages.yml
  title: ''
  type: SDKs
  url: packages/metrilo-packages.yml
- group: design
  href: https://artifacts.apis.io/metrilo/components/metrilo-components.yml
  title: ''
  type: Components
  url: components/metrilo-components.yml
- group: design
  href: https://artifacts.apis.io/metrilo/lifecycle/metrilo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metrilo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/metrilo/conformance/metrilo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metrilo-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.metrilo.com/en/articles/1613060-metrilo-and-gdpr
- group: agent
  href: https://artifacts.apis.io/metrilo/llms/metrilo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metrilo-llms.txt
- group: other
  href: https://artifacts.apis.io/metrilo/overlays/metrilo-tracking-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metrilo-tracking-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/metrilo/mcp/metrilo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/metrilo-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/metrilo/plans/metrilo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metrilo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metrilo/changelog/metrilo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/metrilo-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/metrilo/terms/metrilo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metrilo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metrilo/privacy/metrilo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metrilo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metrilo/compliance/metrilo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metrilo-compliance.yml
- group: other
  href: https://artifacts.apis.io/metrilo/eligibility/metrilo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metrilo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/metrilo/ai-preferences/metrilo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/metrilo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/metrilo/data-license/metrilo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metrilo-data-license.yml
created: '2026-07-17'
description: Metrilo is a plug-and-play ecommerce growth platform that combines real-time analytics, an ecommerce CRM, and email marketing for online brands. Founded in 2014 and acquired by Brevo (formerly Sendinblue) in 2021, Metrilo tracks visitor and customer behavior, builds rich customer profiles with 30+ segmentation filters, and powers retention-focused email campaigns. Developers integrate via official plugins for WooCommerce, Magento, and OpenCart, a client-side JavaScript tracking library (window.metrilo), and a server-side ingestion API at trk.mtrl.me/v2 that pushes customers, categories, products, and orders using an API Token plus an HMAC-SHA256 X-Digest request signature.
finops:
- has_sources: true
  method: derived
  name: Metrilo Finops
  primary_unit: subscription
  service_category: ''
  slug: metrilo-finops
  template: false
image: https://www.metrilo.com/images/metrilo-1200x628.png
layout: provider
modified: '2026-08-13'
name: Metrilo
nav: Providers
network: true
overview: 'Metrilo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Category API, Customer API, Order API, and 1 more. Tagged areas include Company, E-Commerce, Analytics, CRM, and Email Marketing.


  The Metrilo catalog on APIs.io includes 1 Spectral governance ruleset.


  Metrilo''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Metrilo Plans Pricing
  plan_count: 6
  slug: metrilo-plans-pricing
- name: Metrilo Price Estimates
  plan_count: 0
  slug: metrilo-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: Metrilo Rate Limits
  slug: metrilo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Metrilo API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: metrilo-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.0
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 54.3
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/metrilo/metrilo-2026-08-07T172735.png
security:
- kind: authentication
  name: Metrilo Authentication
  slug: metrilo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Metrilo Domain Security
  slug: metrilo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Import a store catalog and order history into Metrilo
  slug: metrilo-import-catalog-and-orders
  url: https://artifacts.apis.io/metrilo/skills/metrilo-import-catalog-and-orders.md
- name: Sync a customer and apply CRM tags
  slug: metrilo-sync-and-tag-customer
  url: https://artifacts.apis.io/metrilo/skills/metrilo-sync-and-tag-customer.md
slug: metrilo
tags:
- Company
- E-Commerce
- Analytics
- CRM
- Email Marketing
- Customer Retention
- Tracking
- Marketing
website: https://www.metrilo.com/
---
