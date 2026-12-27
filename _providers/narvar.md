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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Narvar Agentic Access
  operation_count: 3
  slug: narvar-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Submit and update shipment records with carrier, tracking number, and destination data to enable real-time order tracking and delivery notifications.
  name: Narvar Shipment API
  slug: narvar-shipment-api
- description: Initiate and manage returns and exchanges, generate return labels, and receive webhook notifications for return status updates.
  name: Narvar Returns API
  slug: narvar-returns-api
- baseURL: https://api.narvar.com
  baseurl_source: declared
  description: The Orders API from Narvar — 3 operation(s) for orders.
  name: Narvar Orders API
  slug: narvar-orders-api
artifact_total: 15
collections:
- collection_type: open
  name: Narvar Orders API
  slug: open-narvar-orders-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/narvar/overview
- group: other
  href: https://artifacts.apis.io/narvar/capabilities/narvar-capability-edges.yml
  title: Narvar Business Capability Map
  type: CapabilityMap
  url: capabilities/narvar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/narvar/agentic-access/narvar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/narvar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/narvar/security/narvar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/narvar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/narvar/security/narvar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narvar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/narvar/authentication/narvar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narvar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://corp.narvar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.narvar.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/narvar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/narvar
- group: other
  title: ''
  type: X
  url: https://twitter.com/narvarinc
- group: company
  title: ''
  type: Blog
  url: https://corp.narvar.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.narvar.com/
- group: commercial
  href: https://artifacts.apis.io/narvar/plans/narvar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/narvar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/narvar/rate-limits/narvar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/narvar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/narvar/finops/narvar-finops.yml
  title: ''
  type: FinOps
  url: finops/narvar-finops.yml
- group: design
  href: https://artifacts.apis.io/narvar/vocabulary/narvar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/narvar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/narvar/json-ld/narvar-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/narvar-context.jsonld
- group: company
  title: ''
  type: BlogRSS
  url: https://corp.narvar.com/blog/rss.xml
- group: company
  href: https://artifacts.apis.io/narvar/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
created: '2026-06-12'
description: Narvar is a post-purchase commerce platform serving 1,500+ global retail brands with intelligent personalization and automation across delivery, returns, and customer engagement. The platform provides APIs for order creation and updates, shipment tracking, returns and exchange management, and proactive multi-channel customer notifications. Narvar's IRIS AI engine is trained on 74 billion+ annual interactions to deliver predictive post-purchase intelligence. Integrations span 1,000+ carriers and major commerce platforms including Shopify, Salesforce, Magento, and BigCommerce.
examples:
- key_count: 1
  name: Narvar Create Order Example
  slug: narvar-create-order-example
finops:
- has_sources: false
  method: generated
  name: Narvar Finops
  primary_unit: ''
  service_category: ''
  slug: narvar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/narvar.png
json_schemas:
- name: NarvarOrder
  property_count: 1
  slug: narvar-order
jsonld:
- class_count: 7
  name: Narvar Context
  property_count: 42
  slug: narvar-context
layout: provider
modified: '2026-06-12'
name: Narvar
nav: Providers
network: true
overview: 'Narvar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Orders API, and 2 more. Tagged areas include Post-Purchase, Order Tracking, Delivery Notifications, Returns, and E-Commerce.


  The Narvar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Narvar''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Narvar Plans Pricing
  plan_count: 3
  slug: narvar-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Narvar Rate Limits
  slug: narvar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Narvar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: narvar-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.93
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 70.4
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/narvar/narvar-2026-06-20T185948.png
security:
- kind: authentication
  name: Narvar Authentication
  slug: narvar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Narvar Domain Security
  slug: narvar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Narvar Trust Center
  slug: narvar-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: narvar
tags:
- Post-Purchase
- Order Tracking
- Delivery Notifications
- Returns
- E-Commerce
- Shipments
- Customer Experience
website: https://corp.narvar.com/
---
