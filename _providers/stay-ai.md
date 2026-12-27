---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Stay AI Agentic Access
  operation_count: 23
  slug: stay-ai-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Account API from Stay AI — 1 operation(s) for account.
  name: Stay AI Account API
  phrasing_intents:
  - id: query-account-settings
    intent: Get account settings
    question: What settings does my Stay AI account have?
  phrasing_ops: 1
  slug: stay-ai-account-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Catalog API from Stay AI — 2 operation(s) for catalog.
  name: Stay AI Catalog API
  phrasing_intents:
  - id: get-catalog
    intent: List products in the catalog
    question: Which products are in my catalog?
  - id: get-catalog-product-by-id
    intent: Get one product from the catalog
    question: What are the details of a specific product in my catalog?
  phrasing_ops: 2
  slug: stay-ai-catalog-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Customer Portal API from Stay AI — 1 operation(s) for customer portal.
  name: Stay AI Customer Portal API
  phrasing_intents:
  - id: generate-portal-link
    intent: Generate a customer portal link
    question: How do I give a customer a link to manage their subscription?
  phrasing_ops: 1
  slug: stay-ai-customer-portal-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Data Export API from Stay AI — 1 operation(s) for data export.
  name: Stay AI Data Export API
  phrasing_intents:
  - id: export-data
    intent: Trigger a bulk data export
    question: How do I export all my subscription and order data at once?
  phrasing_ops: 1
  slug: stay-ai-data-export-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Orders API from Stay AI — 2 operation(s) for orders.
  name: Stay AI Orders API
  phrasing_intents:
  - id: create-subscription-order
    intent: Charge a subscription now
    question: How do I bill a subscription immediately instead of waiting for its next scheduled charge?
  - id: query-orders
    intent: List subscription orders
    question: Which orders have been placed on my subscriptions?
  phrasing_ops: 2
  slug: stay-ai-orders-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Selling Plans API from Stay AI — 2 operation(s) for selling plans.
  name: Stay AI Selling Plans API
  phrasing_intents:
  - id: query-selling-plan-groups
    intent: List selling plan groups
    question: Which selling plan groups exist in my store?
  - id: create-selling-plan-group
    intent: Create a selling plan group
    question: How do I add a new subscription plan group?
  - id: query-selling-plan-group-by-id
    intent: Get one selling plan group
    question: What plans are in a particular selling plan group?
  - id: update-selling-plan-group
    intent: Update a selling plan group
    question: How do I change the plans in an existing selling plan group?
  phrasing_ops: 4
  slug: stay-ai-selling-plans-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Subscriptions API from Stay AI — 9 operation(s) for subscriptions.
  name: Stay AI Subscriptions API
  phrasing_intents:
  - id: query-all-subscriptions
    intent: List customer subscriptions
    question: Which of my subscribers have paused or cancelled?
  - id: query-subscription-by-id
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: cancel-subscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: change-frequency
    intent: Change a subscription's frequency
    question: Can I switch a subscription to a different billing frequency?
  - id: update-line
    intent: Update a subscription line
    question: Can I change the product or quantity on a subscription line?
  - id: remove-lines
    intent: Remove lines from a subscription
    question: How do I remove items from a subscription?
  - id: update-order-notes
    intent: Update a subscription's order notes
    question: Can I add notes to a subscription's order?
  - id: add-meta-data
    intent: Add a meta data field to a subscription
    question: Can I attach custom metadata to a subscription?
  phrasing_ops: 9
  slug: stay-ai-subscriptions-api
- baseURL: https://api.retextion.com/api/v2/subscriptions
  baseurl_source: declared
  description: The Webhooks API from Stay AI — 2 operation(s) for webhooks.
  name: Stay AI Webhooks API
  phrasing_intents:
  - id: get-webhook-subscriptions
    intent: List webhook subscriptions
    question: Which events am I currently subscribed to with webhooks?
  - id: create-webhook-subscription
    intent: Subscribe a URL to an event
    question: How do I get a webhook sent to my server when a customer's subscription ends?
  - id: delete-webhook-subscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from being sent to my server?
  phrasing_ops: 3
  slug: stay-ai-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Stay AI Account API
  slug: open-stay-ai-account-api
- collection_type: open
  name: Stay AI Account Catalog API
  slug: open-stay-ai-catalog-api
- collection_type: open
  name: Stay AI Account Customer Portal API
  slug: open-stay-ai-customer-portal-api
- collection_type: open
  name: Stay AI Account Data Export API
  slug: open-stay-ai-data-export-api
- collection_type: open
  name: Stay AI Account Orders API
  slug: open-stay-ai-orders-api
- collection_type: open
  name: Stay AI Account Selling Plans API
  slug: open-stay-ai-selling-plans-api
- collection_type: open
  name: Stay AI Account Subscriptions API
  slug: open-stay-ai-subscriptions-api
- collection_type: open
  name: Stay AI Account Webhooks API
  slug: open-stay-ai-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://stay.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://stay.ai/blog/feed/
- group: other
  href: https://artifacts.apis.io/stay-ai/capabilities/stay-ai-capability-edges.yml
  title: Stay AI Business Capability Map
  type: CapabilityMap
  url: capabilities/stay-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stay-ai/agentic-access/stay-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stay-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stay-ai/security/stay-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stay-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stay-ai/security/stay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stay-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stay-ai/authentication/stay-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stay-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stayai
- group: company
  title: ''
  type: Website
  url: https://stay.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stay.ai
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/stayai-subscriptions
- group: commercial
  href: https://artifacts.apis.io/stay-ai/plans/stay-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stay-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stay-ai/rate-limits/stay-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stay-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stay-ai/finops/stay-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/stay-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://stay.ai/blog
- group: other
  href: https://artifacts.apis.io/stay-ai/compliance/stay-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stay-ai-compliance.yml
created: '2026-07-10'
description: Stay AI (formerly Retextion) is a subscription retention and growth platform for Shopify direct-to-consumer brands. It pairs a no-code customer portal with an ExperienceEngine for personalized promotions and upsells and a RetentionEngine for AI-driven churn prevention. Stay AI exposes a documented public REST API (base https://api.retextion.com/api/v2) authenticated with an X-RETEXTION-ACCESS-TOKEN header, covering subscriptions, recurring orders, selling plan groups, product catalog, the customer portal, account settings, bulk data export, and JWT-signed outbound webhooks.
finops:
- has_sources: true
  method: generated
  name: Stay AI Finops
  primary_unit: ''
  service_category: Ecommerce and Retail
  slug: stay-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stay-ai.png
layout: provider
modified: '2026-10-06'
name: Stay AI
nav: Providers
network: true
overview: 'Stay AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Catalog API, Customer Portal API, and 5 more. Tagged areas include Subscription, Retention, Churn, Shopify, and E-Commerce.


  The Stay AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Stay AI''s developer surface includes engineering blog, authentication, documentation, signup flow, and 12 more developer resources.'
plans:
- name: Stay AI Plans Pricing
  plan_count: 2
  slug: stay-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Stay AI Rate Limits
  slug: stay-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Stay AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: stay-ai-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stay-ai/stay-ai-2026-09-02T160823.png
security:
- kind: authentication
  name: Stay AI Authentication
  slug: stay-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stay AI Domain Security
  slug: stay-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stay AI Trust Center
  slug: stay-ai-trust-center
  summary_line: SOC 2
slug: stay-ai
tags:
- Subscription
- Retention
- Churn
- Shopify
- E-Commerce
- Direct to Consumer
website: https://stay.ai
---
