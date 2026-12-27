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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SamCart Agentic Access
  operation_count: 16
  slug: samcart-agentic-access
  summary_line: 16 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Individual charges, including failed charges.
  name: SamCart Charges API
  slug: samcart-charges-api
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Customers who have purchased in a marketplace.
  name: SamCart Customers API
  slug: samcart-customers-api
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Orders placed in a SamCart marketplace.
  name: SamCart Orders API
  slug: samcart-orders-api
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Products sold through SamCart checkout pages.
  name: SamCart Products API
  slug: samcart-products-api
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Refunds issued against charges.
  name: SamCart Refunds API
  slug: samcart-refunds-api
- baseURL: https://api.samcart.com/v1
  baseurl_source: declared
  description: Recurring subscriptions and payment plans.
  name: SamCart Subscriptions API
  slug: samcart-subscriptions-api
artifact_total: 21
collections:
- collection_type: open
  name: SamCart Public Charges API
  slug: open-samcart-charges-api
- collection_type: open
  name: SamCart Public Charges Customers API
  slug: open-samcart-customers-api
- collection_type: open
  name: SamCart Public Charges Orders API
  slug: open-samcart-orders-api
- collection_type: open
  name: SamCart Public Charges Products API
  slug: open-samcart-products-api
- collection_type: open
  name: SamCart Public Charges Refunds API
  slug: open-samcart-refunds-api
- collection_type: open
  name: SamCart Public Charges Subscriptions API
  slug: open-samcart-subscriptions-api
- collection_type: open
  name: SamCart Public API
  slug: open-samcart
common:
- group: other
  href: https://artifacts.apis.io/samcart/capabilities/samcart-capability-edges.yml
  title: SamCart Business Capability Map
  type: CapabilityMap
  url: capabilities/samcart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/samcart/agentic-access/samcart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samcart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/samcart/security/samcart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samcart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/samcart/authentication/samcart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samcart-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/samcart
- group: company
  title: ''
  type: Website
  url: https://www.samcart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.samcart.com/
- group: commercial
  href: https://artifacts.apis.io/samcart/plans/samcart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samcart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/samcart/rate-limits/samcart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samcart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/samcart/finops/samcart-finops.yml
  title: ''
  type: FinOps
  url: finops/samcart-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.samcart.com/blog
created: '2026-07-05'
description: SamCart is a checkout and e-commerce platform for selling digital products, courses, memberships, and physical goods directly to customers, built around a high-converting CheckoutOS checkout, one-click upsells, subscriptions, and a courses/members area. The SamCart Public API (v1) is a REST API at https://api.samcart.com/v1 that gives programmatic read access to a marketplace's orders, products, customers, subscriptions, charges, and refunds, plus write actions to cancel or schedule cancellation of subscriptions, refund charges, and update order custom fields. Authentication is via an sc-api API key header, and API access is provisioned by the SamCart Support team rather than fully self-serve.
finops:
- has_sources: true
  method: generated
  name: SamCart Finops
  primary_unit: ''
  service_category: E-Commerce and Checkout
  slug: samcart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/samcart.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.samcart.com over HTTP.
  name: SamCart MCP Server
  slug: samcart
modified: '2026-07-05'
name: SamCart
nav: Providers
network: true
overview: 'SamCart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Charges API, Customers API, Orders API, and 3 more. Tagged areas include E-Commerce, Checkout, Payments, Subscription, and Digital Products.


  The SamCart catalog on APIs.io includes 1 Spectral governance ruleset.


  SamCart''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: SamCart Plans Pricing
  plan_count: 6
  slug: samcart-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: SamCart Rate Limits
  slug: samcart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SamCart API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: samcart-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/samcart/samcart-2026-09-02T154341.png
security:
- kind: authentication
  name: SamCart Authentication
  slug: samcart-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SamCart Domain Security
  slug: samcart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: samcart
tags:
- E-Commerce
- Checkout
- Payments
- Subscription
- Digital Products
- Courses
website: https://www.samcart.com/
---
