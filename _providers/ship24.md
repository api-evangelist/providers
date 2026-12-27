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
    agent_skills: verified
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Ship24 Agentic Access
  operation_count: 11
  slug: ship24-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.ship24.com
  baseurl_source: declared
  description: 'The **Tracking API (Per-call Plans)** is a specific product and associated endpoint on which usage is measured per API Call made. Each API call is synchronously fetching data from couriers which make '
  name: Ship24 ➕ API for per-call plans API
  phrasing_intents:
  - id: get-tracking
    intent: Track a shipment by tracking number
    question: How do I track a package when I only have its tracking number?
  phrasing_ops: 1
  slug: ship24-api-for-per-call-plans-api
- baseURL: https://api.ship24.com
  baseurl_source: declared
  description: The 🚚 Couriers API from Ship24 — 1 operation(s) for 🚚 couriers.
  name: Ship24 🚚 Couriers API
  phrasing_intents:
  - id: get-couriers
    intent: List all supported couriers
    question: Which courier codes can I track shipments with?
  phrasing_ops: 1
  slug: ship24-couriers-api
- baseURL: https://api.ship24.com
  baseurl_source: declared
  description: The 📦 Trackers API from Ship24 — 7 operation(s) for 📦 trackers.
  name: Ship24 📦 Trackers API
  phrasing_intents:
  - id: create-tracker
    intent: Create a tracking tracker
    question: How do I create a tracker for a tracking number?
  - id: list-trackers
    intent: List tracking trackers
    question: Which tracking trackers have I created?
  - id: bulk-create-trackers
    intent: Create up to 100 trackers at once
    question: Can I create many trackers in one request?
  - id: create-tracker-and-get-tracking-results
    intent: Create a tracker and get results
    question: Can I create a tracker and get tracking results in one call?
  - id: get-tracker-by-trackerId
    intent: Get a tracker by its ID
    question: What are the details of a tracker?
  - id: update-tracker-by-trackerId
    intent: Update a tracker
    question: Can I change the courier code on an existing tracker?
  - id: get-tracking-results-of-trackers-by-tracking-number
    intent: Get tracking results for a tracking number
    question: What tracking results exist for a tracking number?
  - id: get-tracking-results-of-tracker-by-trackerId
    intent: Get tracking results for a tracker
    question: What tracking events has a tracker seen?
  phrasing_ops: 9
  slug: ship24-trackers-api
- baseURL: https://api.ship24.com
  baseurl_source: declared
  description: The Ship24 Tracking API API from Ship24 — 0 operation(s) for ship24 tracking api.
  name: Ship24 Tracking API
  slug: ship24-ship24-tracking-api-api
artifact_total: 39
collections:
- collection_type: open
  name: Ship24 Tracking ➕ API for per-call plans ➕ API for per-call plans ➕ API for per-call plans API
  slug: open-ship24-api-for-per-call-plans-api
- collection_type: open
  name: Ship24 Tracking ➕ API for per-call plans ➕ API for per-call plans 🚚 Couriers API
  slug: open-ship24-couriers-api
- collection_type: open
  name: Ship24 Tracking ➕ API for per-call plans ➕ API for per-call plans 📦 Trackers API
  slug: open-ship24-trackers-api
- collection_type: open
  name: Ship24 Tracking API
  slug: open-ship24-tracking-api
common:
- group: commercial
  href: https://artifacts.apis.io/ship24/plans/ship24-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ship24-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ship24/finops/ship24-finops.yml
  title: ''
  type: FinOps
  url: finops/ship24-finops.yml
- group: other
  href: https://artifacts.apis.io/ship24/capabilities/ship24-capability-edges.yml
  title: Ship24 Business Capability Map
  type: CapabilityMap
  url: capabilities/ship24-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ship24/agentic-access/ship24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ship24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ship24/security/ship24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ship24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ship24/authentication/ship24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ship24-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ship24.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ship24.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ship24.com/tracking-api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ship24.com/getting-started
- group: design
  title: ''
  type: Webhooks
  url: https://docs.ship24.com/webhooks
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.ship24.com/rate-limiter
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ship24.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://dashboard.ship24.com/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.ship24.com/
- group: auth
  title: ''
  type: Authentication
  url: https://dashboard.ship24.com/integrations/api-keys
- group: operate
  title: ''
  type: Status
  url: https://status.ship24.com
- group: company
  title: ''
  type: Blog
  url: https://www.ship24.com/blog
- group: operate
  title: ''
  type: ContactUs
  url: https://www.ship24.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ship24.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ship24.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ship24/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ship24
- group: other
  title: ''
  type: ShopifyApp
  url: https://apps.shopify.com/ship24
- group: build
  title: ''
  type: Integrations
  url: https://www.ship24.com/integrations
- group: agent
  title: n8n nodes
  type: AgentSkills
  url: https://github.com/Ship24/n8n-nodes-ship24
- group: other
  href: https://artifacts.apis.io/ship24/privacy/ship24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ship24-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ship24/ship24-ai-plugin
created: '2026-05-25'
description: Ship24 is a universal shipment tracking platform that consolidates 1,500+ couriers and marketplaces into a single API, dashboard, and post-purchase customer experience. It is operated as an enterprise tracking aggregator with reported coverage of over a billion shipments tracked, a Shopify app, branded tracking pages, email and SMS delivery notifications, a tracking widget, and an IOSS fiscal intermediary service for EU VAT compliance on inbound parcels. The developer surface is a single REST tracking API delivering normalized status codes and webhook events designed to reduce WISMO ("where is my order?") support load for ecommerce, 3PL, and marketplace operators.
examples:
- key_count: 2
  name: Ship24 Create Tracker Example
  slug: ship24-create-tracker-example
- key_count: 2
  name: Ship24 Tracking Result Example
  slug: ship24-tracking-result-example
features:
- 1,500+ couriers worldwide (USPS, UPS, FedEx, DHL, Royal Mail, La Poste, China Post, Japan Post, India Post, Correios, Yodel, Hermes, GLS, Canada Post, Australia Post, etc.)
- Universal tracking REST API at api.ship24.com over HTTPS
- Bearer token (API key) authentication issued from the Ship24 dashboard
- Automatic courier auto-detection from tracking number patterns
- Bulk tracker creation in a single request
- Normalized shipment status codes across heterogeneous courier feeds
- Webhook delivery of tracking events with signed payloads
- Webhook resend / replay endpoint for missed events
- Branded customer tracking pages on custom domain (Pro plan and above)
- Email and SMS delivery notifications
- Tracking widget embeddable in storefronts
- Shopify app integration with automated post-purchase workflows
- Per-shipment and per-API-call commercial plans
- 99.9% uptime SLA target
- GDPR-compliant data processing
- IOSS fiscal intermediary service for EU VAT compliance on cross-border ecommerce parcels
finops:
- has_sources: true
  method: derived
  name: Ship24 Finops
  primary_unit: add-on
  service_category: ''
  slug: ship24-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ship24.png
json_schemas:
- name: Ship24 Tracker
  property_count: 10
  slug: ship24-tracker
- name: Ship24 Tracking Result
  property_count: 4
  slug: ship24-tracking-result
json_structures:
- name: Ship24 Tracker Structure
  property_count: 0
  slug: ship24-tracker-structure
jsonld:
- class_count: 22
  name: Ship24 Context
  property_count: 2
  slug: ship24-context
layout: provider
modified: '2026-09-16'
name: Ship24
nav: Providers
network: true
overview: 'Ship24 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ➕ API for per-call plans API, 🚚 Couriers API, 📦 Trackers API, and 1 more. Tagged areas include Tracking, Logistics, Shipping, Couriers, and Parcel.


  The Ship24 catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ship24''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, status page, and 21 more developer resources.'
plans:
- name: Ship24 Plans Pricing
  plan_count: 7
  slug: ship24-plans-pricing
- name: Ship24 Price Estimates
  plan_count: 0
  slug: ship24-price-estimates
random_paper: 18
rate_limits:
- limit_count: 11
  name: Ship24 Rate Limits
  slug: ship24-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ship24 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ship24-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Ship24 API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: ship24-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.8
  coverage:
    artifact_dirs: 28
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 27.3
    contract_quality: 67.0
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ship24/ship24-2026-06-20T193813.png
security:
- kind: authentication
  name: Ship24 Authentication
  slug: ship24-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ship24 Domain Security
  slug: ship24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ship24
tags:
- Tracking
- Logistics
- Shipping
- Couriers
- Parcel
- Webhook
- E-Commerce
- Post-Purchase
website: https://www.ship24.com
---
