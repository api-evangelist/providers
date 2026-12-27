---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Polar Agentic Access
  operation_count: 41
  slug: polar-sh-agentic-access
  summary_line: 41 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Benefits (entitlements) attached to products.
  name: Polar Benefits API
  slug: polar-sh-benefits-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Hosted checkout sessions and reusable checkout links.
  name: Polar Checkouts API
  slug: polar-sh-checkouts-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Customer-facing portal endpoints (Customer Session token).
  name: Polar Customer Portal API
  slug: polar-sh-customer-portal-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Customers, external IDs, and aggregated customer state.
  name: Polar Customers API
  slug: polar-sh-customers-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Usage event ingestion for metered billing.
  name: Polar Events API
  slug: polar-sh-events-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: License key issuance, validation, and activation.
  name: Polar License Keys API
  slug: polar-sh-license-keys-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Usage meters aggregating ingested events.
  name: Polar Meters API
  slug: polar-sh-meters-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Orders, invoices, and receipts.
  name: Polar Orders API
  slug: polar-sh-orders-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Product catalog and embedded pricing.
  name: Polar Products API
  slug: polar-sh-products-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Recurring subscriptions.
  name: Polar Subscriptions API
  slug: polar-sh-subscriptions-api
- baseURL: https://api.polar.sh/v1
  baseurl_source: declared
  description: Webhook endpoint management and deliveries.
  name: Polar Webhooks API
  slug: polar-sh-webhooks-api
artifact_total: 31
collections:
- collection_type: open
  name: Polar benefits API
  slug: open-polar-sh-benefits-api
- collection_type: open
  name: Polar benefits checkouts API
  slug: open-polar-sh-checkouts-api
- collection_type: open
  name: Polar benefits customer_portal API
  slug: open-polar-sh-customer-portal-api
- collection_type: open
  name: Polar benefits customers API
  slug: open-polar-sh-customers-api
- collection_type: open
  name: Polar benefits events API
  slug: open-polar-sh-events-api
- collection_type: open
  name: Polar benefits license_keys API
  slug: open-polar-sh-license-keys-api
- collection_type: open
  name: Polar benefits meters API
  slug: open-polar-sh-meters-api
- collection_type: open
  name: Polar benefits orders API
  slug: open-polar-sh-orders-api
- collection_type: open
  name: Polar benefits products API
  slug: open-polar-sh-products-api
- collection_type: open
  name: Polar benefits subscriptions API
  slug: open-polar-sh-subscriptions-api
- collection_type: open
  name: Polar benefits webhooks API
  slug: open-polar-sh-webhooks-api
- collection_type: open
  name: Polar API
  slug: open-polar-sh
common:
- group: other
  href: https://artifacts.apis.io/polar-sh/capabilities/polar-sh-capability-edges.yml
  title: Polar Business Capability Map
  type: CapabilityMap
  url: capabilities/polar-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/polar-sh/agentic-access/polar-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polar-sh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polar-sh/security/polar-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polar-sh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polar-sh/authentication/polar-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polar-sh-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polarsource
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polar-software
- group: company
  title: ''
  type: Website
  url: https://polar.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://polar.sh/docs
- group: commercial
  href: https://artifacts.apis.io/polar-sh/plans/polar-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polar-sh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polar-sh/rate-limits/polar-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polar-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polar-sh/finops/polar-sh-finops.yml
  title: ''
  type: FinOps
  url: finops/polar-sh-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://polar.sh/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/polarsource/agent-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/polarsource/agent-toolkit-source
created: '2026-06-21'
description: Polar is an open-source, developer-first monetization platform that acts as a Merchant of Record (MoR), handling billing, payments, and global sales tax so software teams can sell digital products, subscriptions, usage-based billing, and license keys. The Polar API (https://api.polar.sh/v1) exposes products, prices, checkouts, customers, subscriptions, orders, benefits, license keys, a customer portal, usage meters/events, and webhooks behind Bearer organization access tokens. Not affiliated with Polar Electro (fitness wearables) or the Polaris design system.
finops:
- has_sources: true
  method: generated
  name: Polar Finops
  primary_unit: ''
  service_category: Billing and Payments
  slug: polar-sh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polar-sh.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.polar.sh over HTTP.
  name: Polar MCP Server
  slug: polar-sh
modified: '2026-06-21'
name: Polar
nav: Providers
network: true
overview: 'Polar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Benefits API, Checkouts API, Customer Portal API, and 8 more. Tagged areas include Billing, Payments, Merchant of Record, Monetization, and Subscription.


  The Polar catalog on APIs.io includes 1 Spectral governance ruleset.


  Polar''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Polar Plans Pricing
  plan_count: 6
  slug: polar-sh-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Polar Rate Limits
  slug: polar-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Polar API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: polar-sh-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.1
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polar-sh/polar-sh-2026-09-02T151641.png
security:
- kind: authentication
  name: Polar Authentication
  slug: polar-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Polar Domain Security
  slug: polar-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: polar-sh
tags:
- Billing
- Payments
- Merchant of Record
- Monetization
- Subscription
- Usage-Based Billing
website: https://polar.sh/
---
