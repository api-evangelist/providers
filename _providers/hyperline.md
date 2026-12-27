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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Hyperline Agentic Access
  operation_count: 42
  slug: hyperline-agentic-access
  summary_line: 42 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Billable Events API from Hyperline — 2 operation(s) for billable events.
  name: Hyperline Billable Events API
  slug: hyperline-billable-events-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Customers API from Hyperline — 5 operation(s) for customers.
  name: Hyperline Customers API
  slug: hyperline-customers-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Invoices API from Hyperline — 6 operation(s) for invoices.
  name: Hyperline Invoices API
  slug: hyperline-invoices-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Payments API from Hyperline — 2 operation(s) for payments.
  name: Hyperline Payments API
  slug: hyperline-payments-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Products API from Hyperline — 3 operation(s) for products.
  name: Hyperline Products API
  slug: hyperline-products-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Subscriptions API from Hyperline — 6 operation(s) for subscriptions.
  name: Hyperline Subscriptions API
  slug: hyperline-subscriptions-api
- baseURL: https://api.hyperline.co/v1
  baseurl_source: declared
  description: The Webhooks API from Hyperline — 3 operation(s) for webhooks.
  name: Hyperline Webhooks API
  slug: hyperline-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Hyperline Billable Events API
  slug: open-hyperline-billable-events-api
- collection_type: open
  name: Hyperline Billable Events Customers API
  slug: open-hyperline-customers-api
- collection_type: open
  name: Hyperline Billable Events Invoices API
  slug: open-hyperline-invoices-api
- collection_type: open
  name: Hyperline Billable Events Payments API
  slug: open-hyperline-payments-api
- collection_type: open
  name: Hyperline Billable Events Products API
  slug: open-hyperline-products-api
- collection_type: open
  name: Hyperline Billable Events Subscriptions API
  slug: open-hyperline-subscriptions-api
- collection_type: open
  name: Hyperline Billable Events Webhooks API
  slug: open-hyperline-webhooks-api
- collection_type: open
  name: Hyperline API
  slug: open-hyperline
common:
- group: other
  href: https://artifacts.apis.io/hyperline/capabilities/hyperline-capability-edges.yml
  title: Hyperline Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperline-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hyperline/agentic-access/hyperline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperline-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperline/security/hyperline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hyperline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hyperline/security/hyperline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperline-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperline/authentication/hyperline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperline-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperline
- group: company
  title: ''
  type: Website
  url: https://www.hyperline.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperline.co
- group: commercial
  href: https://artifacts.apis.io/hyperline/plans/hyperline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperline/rate-limits/hyperline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperline/finops/hyperline-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperline-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://hyperline.co/resources/blog
- group: other
  href: https://artifacts.apis.io/hyperline/compliance/hyperline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hyperline-compliance.yml
created: '2026-06-20'
description: Hyperline is a usage-based billing and subscription platform that helps B2B SaaS companies manage their entire quote-to-cash workflow. Its REST API covers customers, a product and plan catalog, subscriptions, real-time usage and event ingestion, invoicing, payments, credit notes, and webhooks for hybrid pricing models combining subscription and metered charges.
finops:
- has_sources: true
  method: generated
  name: Hyperline Finops
  primary_unit: ''
  service_category: Billing and Revenue Management
  slug: hyperline-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperline.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hyperline.co over HTTP.
  name: Hyperline MCP Server
  slug: hyperline
modified: '2026-06-20'
name: Hyperline
nav: Providers
network: true
overview: 'Hyperline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billable Events API, Customers API, Invoices API, and 4 more. Tagged areas include Billing, Subscription, Usage-Based, Metering, and Payments.


  The Hyperline catalog on APIs.io includes 1 Spectral governance ruleset.


  Hyperline''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Hyperline Plans Pricing
  plan_count: 3
  slug: hyperline-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Hyperline Rate Limits
  slug: hyperline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Hyperline API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: hyperline-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/hyperline/hyperline-2026-06-20T183050.png
security:
- kind: authentication
  name: Hyperline Authentication
  slug: hyperline-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hyperline Domain Security
  slug: hyperline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hyperline Trust Center
  slug: hyperline-trust-center
  summary_line: ISO 27001
slug: hyperline
tags:
- Billing
- Subscription
- Usage-Based
- Metering
- Payments
- Invoicing
- FinOps
website: https://www.hyperline.co
---
