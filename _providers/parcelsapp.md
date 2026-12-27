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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Parcels App Agentic Access
  operation_count: 4
  slug: parcelsapp-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 3
apis:
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  description: Callbacks sent to your `webhookUrl` when tracking progresses or completes. Pass `webhookUrl` in `POST /shipments/tracking`; Parcels sends JSON `POST` requests to that URL.
  name: Parcels App Webhooks API
  slug: parcelsapp-webhooks-api
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: Subscription usage and account limits
  name: Parcels App Account API
  slug: parcelsapp-account-api
- baseURL: https://parcelsapp.com/api/v4
  baseurl_source: declared
  description: Estimate total or remaining delivery time from completed journeys. Start with carrier, transport mode, origin country, and destination country; add route detail only when known. This does not start tr
  name: Parcels App Delivery Estimates API
  slug: parcelsapp-delivery-estimates-api
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Create tracking requests and read results
  name: Parcels App Tracking API
  slug: parcelsapp-tracking-api
artifact_total: 28
asyncapis:
- description: ''
  name: Parcelsapp Webhooks
  slug: parcelsapp-webhooks
collections:
- collection_type: open
  name: Parcels Account API
  slug: open-parcelsapp-account-api
- collection_type: open
  name: Parcels Account Tracking API
  slug: open-parcelsapp-tracking-api
- collection_type: open
  name: Parcels Account Webhooks API
  slug: open-parcelsapp-webhooks-api
- collection_type: open
  name: Parcels App Tracking API
  slug: open-parcelsapp
common:
- group: agent
  href: https://artifacts.apis.io/parcelsapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/rules/parcelsapp-rules.yml
  title: ''
  type: Spectral
  url: rules/parcelsapp-rules.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/json-ld/parcelsapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parcelsapp-context.jsonld
- group: design
  href: https://artifacts.apis.io/parcelsapp/vocabulary/parcelsapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parcelsapp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/asyncapi/parcelsapp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parcelsapp-webhooks.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/data-model/parcelsapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parcelsapp-data-model.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/errors/parcelsapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parcelsapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parcelsapp/conformance/parcelsapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcelsapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcelsapp/llms/parcelsapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcelsapp-llms.txt
- group: build
  href: https://artifacts.apis.io/parcelsapp/mcp/parcelsapp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/parcelsapp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parcelsapp/mcp/parcelsapp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parcelsapp-mcp.yml
- group: other
  href: https://artifacts.apis.io/parcelsapp/hosts/parcelsapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcelsapp-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parcelsapp.com/en/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://parcelsapp.com/api-docs
- group: auth
  href: https://artifacts.apis.io/parcelsapp/authentication/parcelsapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcelsapp-authentication.yml
- group: other
  href: https://artifacts.apis.io/parcelsapp/capabilities/parcelsapp-capability-edges.yml
  title: Parcels App Business Capability Map
  type: CapabilityMap
  url: capabilities/parcelsapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parcelsapp/agentic-access/parcelsapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcelsapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parcelsapp/security/parcelsapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelsapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcelsapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://parcelsapp.com/api-docs/
- group: start
  title: ''
  type: Portal
  url: https://parcelsapp.com/dashboard/
- group: commercial
  title: ''
  type: Pricing
  url: https://parcelsapp.com/pricing-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcelsapp.com/terms-api
- group: company
  title: ''
  type: Blog
  url: https://parcelsapp.com/blog
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/plans/parcelsapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcelsapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parcelsapp/rate-limits/parcelsapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parcelsapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/finops/parcelsapp-finops.yml
  title: ''
  type: FinOps
  url: finops/parcelsapp-finops.yml
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/terms/parcelsapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parcelsapp-terms-of-service.yml
created: '2026-07-11'
description: Parcels App (parcelsapp.com) is a universal parcel tracking service that tracks packages, air cargo (AWB), road freight (LTL/FTL), and sea freight across 1,540 postal operators, couriers, and logistics carriers worldwide - USPS, UPS, FedEx, DHL, Royal Mail, China Post, Cainiao, 4PX, and many more. The Parcels API v3 is an asynchronous shipment tracking API - create a tracking request, then poll by UUID or receive webhook callbacks until results are complete - with automatic carrier detection, localized tracking events, and cached results returned immediately.
finops:
- has_sources: true
  method: generated
  name: Parcels App Finops
  primary_unit: ''
  service_category: Integration
  slug: parcelsapp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parcelsapp.png
json_schemas:
- name: AccountInfo
  property_count: 4
  slug: parcelsapp-account-info
- name: CreateTrackingRequest
  property_count: 3
  slug: parcelsapp-create-tracking-request
- name: DeliveryEstimateCarrierSearchResponse
  property_count: 5
  slug: parcelsapp-delivery-estimate-carrier-search-response
- name: DeliveryEstimateRequest
  property_count: 1
  slug: parcelsapp-delivery-estimate-request
- name: ErrorResponse
  property_count: 5
  slug: parcelsapp-error-response
- name: TrackingCarrierCatalogResponse
  property_count: 7
  slug: parcelsapp-tracking-carrier-catalog-response
- name: TrackingResponse
  property_count: 7
  slug: parcelsapp-tracking-response
- name: WebhookPayload
  property_count: 7
  slug: parcelsapp-webhook-payload
jsonld:
- class_count: 40
  name: Parcelsapp Context
  property_count: 165
  slug: parcelsapp-context
layout: provider
mcp_servers:
- description: Remote MCP server at parcelsapp.com over HTTP; 3 tools listed.
  name: Parcels App MCP Server
  slug: parcelsapp
modified: '2026-07-11'
name: Parcels App
nav: Providers
network: true
overview: 'Parcels App publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Webhooks API, Account API, Delivery Estimates API, and 1 more. Tagged areas include Parcel Tracking, Shipment Status, Package Tracking, Logistics, and Shipping.


  The Parcels App catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Parcels App''s developer surface includes API reference, authentication, documentation, developer portal, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Parcels App Plans Pricing
  plan_count: 4
  slug: parcelsapp-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Parcels App Rate Limits
  slug: parcelsapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Parcels App API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: parcelsapp-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.81
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 41.3
    discoverability: 80.0
    operational_transparency: 14.3
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parcelsapp/parcelsapp-2026-08-07T191439.png
security:
- kind: authentication
  name: Parcels App Authentication
  slug: parcelsapp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parcels App Domain Security
  slug: parcelsapp-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 2
skills:
- name: parcelsapp-get-delivery-estimate
  slug: parcelsapp-get-delivery-estimate
  url: https://artifacts.apis.io/parcelsapp/skills/parcelsapp-get-delivery-estimate.md
- name: parcelsapp-tracking-request
  slug: parcelsapp-tracking-request
  url: https://artifacts.apis.io/parcelsapp/skills/parcelsapp-tracking-request.md
slug: parcelsapp
tags:
- Parcel Tracking
- Shipment Status
- Package Tracking
- Logistics
- Shipping
- Carrier
website: https://parcelsapp.com
---
