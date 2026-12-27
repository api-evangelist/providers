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
    event_surface_described: documented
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TrackingMore Agentic Access
  operation_count: 9
  slug: trackingmore-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.trackingmore.com/v4
  baseurl_source: spec
  description: Track air cargo using Master Air Waybill (MAWB) numbers
  name: TrackingMore Air Waybills API
  slug: trackingmore-air-waybills-api
- baseURL: https://api.trackingmore.com/v4
  baseurl_source: spec
  description: List available couriers and detect carrier from tracking number
  name: TrackingMore Couriers API
  slug: trackingmore-couriers-api
- baseURL: https://api.trackingmore.com/v4
  baseurl_source: spec
  description: Create, retrieve, update, and delete shipment trackings
  name: TrackingMore Trackings API
  slug: trackingmore-trackings-api
artifact_total: 55
collections:
- collection_type: open
  name: TrackingMore Air Waybills API
  slug: open-trackingmore-air-waybills-api
- collection_type: open
  name: TrackingMore Air Waybills Couriers API
  slug: open-trackingmore-couriers-api
- collection_type: open
  name: TrackingMore Air Waybills Trackings API
  slug: open-trackingmore-trackings-api
common:
- group: commercial
  href: https://artifacts.apis.io/trackingmore/plans/trackingmore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackingmore-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/rules/trackingmore-rules.yml
  title: ''
  type: Spectral
  url: rules/trackingmore-rules.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/rules/trackingmore-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trackingmore-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/json-ld/trackingmore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackingmore-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackingmore/vocabulary/trackingmore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackingmore-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trackingmore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/data-model/trackingmore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackingmore-data-model.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/errors/trackingmore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackingmore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trackingmore/conformance/trackingmore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackingmore-conformance.yml
- group: other
  href: https://artifacts.apis.io/trackingmore/hosts/trackingmore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackingmore-hosts.yml
- group: build
  href: https://artifacts.apis.io/trackingmore/integrations/trackingmore-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trackingmore-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trackingmore/vendors/trackingmore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trackingmore-vendors.yml
- group: build
  href: https://artifacts.apis.io/trackingmore/packages/trackingmore-packages.yml
  title: ''
  type: Packages
  url: packages/trackingmore-packages.yml
- group: commercial
  href: https://artifacts.apis.io/trackingmore/plans/trackingmore-plans.yml
  title: ''
  type: Plans
  url: plans/trackingmore-plans.yml
- group: commercial
  href: https://artifacts.apis.io/trackingmore/finops/trackingmore-finops.yml
  title: ''
  type: FinOps
  url: finops/trackingmore-finops.yml
- group: other
  href: https://artifacts.apis.io/trackingmore/capabilities/trackingmore-capability-edges.yml
  title: TrackingMore Business Capability Map
  type: CapabilityMap
  url: capabilities/trackingmore-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trackingmore/agentic-access/trackingmore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackingmore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trackingmore/security/trackingmore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackingmore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trackingmore/authentication/trackingmore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackingmore-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.trackingmore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trackingmore.com/docs/trackingmore/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trackingmore.com/docs/trackingmore/d5ac362fc3cda-api-quick-start-guide
- group: auth
  title: ''
  type: Authentication
  url: https://www.trackingmore.com/docs/trackingmore/zte58cee4mz0v-api-authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trackingmore.com/pricing
- group: design
  title: ''
  type: Webhooks
  url: https://www.trackingmore.com/webhook.html
- group: build
  title: ''
  type: SDKs
  url: https://github.com/trackingmore-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trackingmore-api
- group: operate
  title: ''
  type: Support
  url: https://support.trackingmore.com/
- group: operate
  title: ''
  type: RateLimits
  url: https://support.trackingmore.com/en/article/trackingmore-api-request-rate-limit-c0ye70/
- group: commercial
  title: ''
  type: Billing
  url: https://support.trackingmore.com/en/article/trackingmore-billing-explained-credits-and-sms-fees-hychoa/
- group: company
  title: ''
  type: Blog
  url: https://www.trackingmore.com/blog/
coverage:
  checked: '2026-12-11'
  detail: Docs are public but no machine-readable OpenAPI spec found at common endpoints.
  evidence:
  - status: 404
    url: https://www.trackingmore.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: TrackingMore is a multi-carrier shipment tracking platform offering a unified REST API that integrates with 1,300+ global carriers including USPS, UPS, FedEx, DHL, and regional logistics providers. The platform provides real-time tracking updates, automated carrier detection, webhook notifications using HMAC-SHA256 signatures, and delivery analytics. SDKs are available for Python, Node.js, PHP, Go, Ruby, Java, and .NET. TrackingMore serves D2C merchants, ecommerce platforms, and enterprise logistics operations with 99.99% API uptime SLA and 24/7 technical support.
examples:
- key_count: 11
  name: Create Tracking Request
  slug: create-tracking-request
- key_count: 3
  name: Create Tracking Response
  slug: create-tracking-response
- key_count: 1
  name: Detect Courier Request
  slug: detect-courier-request
- key_count: 3
  name: Detect Courier Response
  slug: detect-courier-response
- key_count: 3
  name: Tracking In Transit
  slug: tracking-in-transit
features:
- 'Base URL: https://api.trackingmore.com/v4'
- 'Authentication: API key via Tracking-Api-Key header'
- Up to 4 API keys per account
- 1,300+ global carrier integrations
- 'Free plan: 50 shipments/month at $0/month'
- 'Basic plan: starting at $11/month for 200 shipments'
- 'Pro plan: $74/month for 2,000 shipments; includes tracking API and webhooks'
- 'Enterprise plan: custom pricing and custom rate limits'
- 'Overage rate: $0.04 per extra credit on Basic and Pro'
- 'Rate limit (Pro): 10 requests/second for most endpoints'
- 'Rate limit (create tracking): 3 requests/second'
- 429 error on rate limit exceeded; wait 120 seconds before retry
- 'Credit model: 1 credit per unique tracking number + courier code'
- 'Air cargo tracking (MAWB): 50 credits per track'
- 'Translation: 1 additional credit per translation'
- Webhook events via POST with HMAC-SHA256 signature verification
- 'SDKs: Python, Node.js, PHP, Go, Ruby, Java, .NET'
- 99.99% uptime SLA
- 24/7 live chat and email support
finops:
- has_sources: false
  method: generated
  name: TrackingMore Finops
  primary_unit: ''
  service_category: ''
  slug: trackingmore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trackingmore.png
json_schemas:
- name: AirWaybill
  property_count: 6
  slug: air-waybill
- name: Courier
  property_count: 6
  slug: courier
- name: Tracking
  property_count: 18
  slug: tracking
- name: AirWaybillRequest
  property_count: 1
  slug: trackingmore-air-waybill-request
- name: AirWaybillResponse
  property_count: 3
  slug: trackingmore-air-waybill-response
- name: ApiResponse
  property_count: 3
  slug: trackingmore-api-response
- name: BatchTrackingResponse
  property_count: 3
  slug: trackingmore-batch-tracking-response
- name: CourierListResponse
  property_count: 3
  slug: trackingmore-courier-list-response
- name: CreateTrackingRequest
  property_count: 11
  slug: trackingmore-create-tracking-request
- name: DetectCourierRequest
  property_count: 1
  slug: trackingmore-detect-courier-request
- name: DetectCourierResponse
  property_count: 3
  slug: trackingmore-detect-courier-response
- name: TrackingListResponse
  property_count: 3
  slug: trackingmore-tracking-list-response
- name: TrackingResponse
  property_count: 3
  slug: trackingmore-tracking-response
- name: UpdateTrackingRequest
  property_count: 6
  slug: trackingmore-update-tracking-request
jsonld:
- class_count: 32
  name: Trackingmore Context
  property_count: 0
  slug: trackingmore-context
layout: provider
modified: '2026-06-13'
name: TrackingMore
nav: Providers
network: true
overview: 'TrackingMore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Air Waybills API, Couriers API, and Trackings API. Tagged areas include Logistics, Shipping, Tracking, Parcel, and Webhook.


  The TrackingMore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TrackingMore''s developer surface includes authentication, documentation, getting-started guide, pricing, support, engineering blog, and 25 more developer resources.'
plans:
- name: TrackingMore Plans Pricing
  plan_count: 2
  slug: trackingmore-plans-pricing
- name: TrackingMore Plans
  plan_count: 4
  slug: trackingmore-plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: TrackingMore Rate Limits
  slug: trackingmore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TrackingMore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: trackingmore-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: TrackingMore API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: trackingmore-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.23
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 62.1
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trackingmore/trackingmore-2026-06-20T195521.png
security:
- kind: authentication
  name: TrackingMore Authentication
  slug: trackingmore-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TrackingMore Domain Security
  slug: trackingmore-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: trackingmore-create-and-retrieve-tracking
  slug: trackingmore-create-and-retrieve-tracking
  url: https://artifacts.apis.io/trackingmore/skills/trackingmore-create-and-retrieve-tracking.md
slug: trackingmore
tags:
- Logistics
- Shipping
- Tracking
- Parcel
- Webhook
- E-Commerce
website: https://www.trackingmore.com/
---
