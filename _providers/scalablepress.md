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
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Scalable Press Agentic Access
  operation_count: 24
  slug: scalablepress-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Invoices and payments.
  name: Scalable Press Billing API
  slug: scalablepress-billing-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Available customization options.
  name: Scalable Press Customization API
  slug: scalablepress-customization-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Reusable design objects describing artwork and placement.
  name: Scalable Press Design API
  slug: scalablepress-design-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Order and item lifecycle events (v3).
  name: Scalable Press Event API
  slug: scalablepress-event-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Product mockup rendering (v3).
  name: Scalable Press Mockup API
  slug: scalablepress-mockup-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Place and manage print-and-ship orders.
  name: Scalable Press Order API
  slug: scalablepress-order-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Product catalog, categories, availability, and item details.
  name: Scalable Press Product API
  slug: scalablepress-product-api
- baseURL: https://api.scalablepress.com/v2
  baseurl_source: declared
  description: Standard and bulk price quotes including shipping.
  name: Scalable Press Quote API
  slug: scalablepress-quote-api
artifact_total: 24
collections:
- collection_type: open
  name: Scalable Press Billing API
  slug: open-scalablepress-billing-api
- collection_type: open
  name: Scalable Press Billing Customization API
  slug: open-scalablepress-customization-api
- collection_type: open
  name: Scalable Press Billing Design API
  slug: open-scalablepress-design-api
- collection_type: open
  name: Scalable Press Billing Event API
  slug: open-scalablepress-event-api
- collection_type: open
  name: Scalable Press Billing Mockup API
  slug: open-scalablepress-mockup-api
- collection_type: open
  name: Scalable Press Billing Order API
  slug: open-scalablepress-order-api
- collection_type: open
  name: Scalable Press Billing Product API
  slug: open-scalablepress-product-api
- collection_type: open
  name: Scalable Press Billing Quote API
  slug: open-scalablepress-quote-api
- collection_type: open
  name: Scalable Press API
  slug: open-scalablepress
common:
- group: other
  href: https://artifacts.apis.io/scalablepress/capabilities/scalablepress-capability-edges.yml
  title: Scalable Press Business Capability Map
  type: CapabilityMap
  url: capabilities/scalablepress-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scalablepress/agentic-access/scalablepress-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scalablepress-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scalablepress/security/scalablepress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalablepress-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scalablepress/authentication/scalablepress-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalablepress-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scalablepress
- group: company
  title: ''
  type: Website
  url: https://scalablepress.com
- group: docs
  title: ''
  type: Documentation
  url: https://scalablepress.com/docs/
- group: start
  title: ''
  type: SignUp
  url: https://scalablepress.com/api
- group: commercial
  href: https://artifacts.apis.io/scalablepress/plans/scalablepress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalablepress-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scalablepress/rate-limits/scalablepress-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalablepress-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalablepress/finops/scalablepress-finops.yml
  title: ''
  type: FinOps
  url: finops/scalablepress-finops.yml
created: '2026-07-11'
description: Scalable Press is a technology-driven print-on-demand and fulfillment platform for custom apparel, accessories, and promotional products, offering DTG (direct-to-garment) and screen printing, embroidery, laser engraving, posters, and phone cases with worldwide shipping. Its public REST API lets developers browse a wholesale blank-and-printed product catalog, generate price quotes (including item, print, and shipping costs), place and manage print-and-ship orders, track fulfillment status through order events, create designs and product mockups, and retrieve billing invoices. The API uses HTTP Basic authentication with a private API key supplied as the password, spans v2 (product, quote, order, design, customization, billing) and v3 (event, mockup) surfaces, and operates on a pay-per-order model with no monthly subscription fee.
finops:
- has_sources: true
  method: generated
  name: Scalable Press Finops
  primary_unit: ''
  service_category: Print on Demand and Fulfillment
  slug: scalablepress-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalablepress.png
layout: provider
modified: '2026-07-11'
name: Scalable Press
nav: Providers
network: true
overview: 'Scalable Press publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Billing API, Customization API, Design API, and 5 more. Tagged areas include Print on Demand, Fulfillment, Apparel, Custom Printing, and E-Commerce.


  The Scalable Press catalog on APIs.io includes 1 Spectral governance ruleset.


  Scalable Press'' developer surface includes authentication, documentation, signup flow, and 8 more developer resources.'
plans:
- name: Scalable Press Plans Pricing
  plan_count: 2
  slug: scalablepress-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Scalable Press Rate Limits
  slug: scalablepress-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Scalable Press API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: scalablepress-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.7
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scalablepress/scalablepress-2026-09-02T154501.png
security:
- kind: authentication
  name: Scalable Press Authentication
  slug: scalablepress-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scalable Press Domain Security
  slug: scalablepress-domain-security
  summary_line: TLSv1.2 · DMARC
slug: scalablepress
tags:
- Print on Demand
- Fulfillment
- Apparel
- Custom Printing
- E-Commerce
- Wholesale
website: https://scalablepress.com
---
