---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Shippeo Agentic Access
  operation_count: 11
  slug: shippeo-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.shippeo.com
  baseurl_source: declared
  conformant_ops: 0
  description: Retrieve predictive ETAs, statuses, and milestone events (Events-out, pull).
  name: Shippeo ETA and Status API
  slug: shippeo-eta-and-status-api
- baseURL: https://api.shippeo.com
  baseurl_source: declared
  description: Manage webhook subscriptions for real-time Events-out notifications.
  name: Shippeo Event Subscriptions API
  slug: shippeo-event-subscriptions-api
- baseURL: https://api.shippeo.com
  baseurl_source: declared
  description: Feed and retrieve geolocation positions for tracked transports.
  name: Shippeo Positions API
  slug: shippeo-positions-api
- baseURL: https://api.shippeo.com
  baseurl_source: declared
  description: Submit and manage transport orders (tours) for real-time tracking.
  name: Shippeo Transport Orders API
  slug: shippeo-transport-orders-api
artifact_total: 28
asyncapis:
- description: ''
  name: Shippeo Webhooks
  slug: shippeo-webhooks
collections:
- collection_type: open
  name: Shippeo Real-Time Transportation Visibility ETA and Status API
  slug: open-shippeo-eta-and-status-api
- collection_type: open
  name: Shippeo Real-Time Transportation Visibility ETA and Status Event Subscriptions API
  slug: open-shippeo-event-subscriptions-api
- collection_type: open
  name: Shippeo Real-Time Transportation Visibility ETA and Status Positions API
  slug: open-shippeo-positions-api
- collection_type: open
  name: Shippeo Real-Time Transportation Visibility ETA and Status Transport Orders API
  slug: open-shippeo-transport-orders-api
- collection_type: open
  name: Shippeo Real-Time Transportation Visibility API
  slug: open-shippeo
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shippeo.com/
- group: design
  href: https://artifacts.apis.io/shippeo/rules/shippeo-rules.yml
  title: ''
  type: Spectral
  url: rules/shippeo-rules.yml
- group: design
  href: https://artifacts.apis.io/shippeo/json-ld/shippeo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shippeo-context.jsonld
- group: design
  href: https://artifacts.apis.io/shippeo/vocabulary/shippeo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shippeo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shippeo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shippeo/asyncapi/shippeo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shippeo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shippeo/data-model/shippeo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shippeo-data-model.yml
- group: design
  href: https://artifacts.apis.io/shippeo/errors/shippeo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shippeo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shippeo/conformance/shippeo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shippeo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shippeo/llms/shippeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shippeo-llms.txt
- group: agent
  href: https://artifacts.apis.io/shippeo/well-known/shippeo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shippeo-well-known.yml
- group: other
  href: https://artifacts.apis.io/shippeo/hosts/shippeo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shippeo-hosts.yml
- group: build
  href: https://artifacts.apis.io/shippeo/integrations/shippeo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shippeo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shippeo/vendors/shippeo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shippeo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shippeo.com/legal-documents/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shippeo.com/legal-documents/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.shippeo.com/resources/newsroom/press-releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shippeo
- group: other
  href: https://artifacts.apis.io/shippeo/capabilities/shippeo-capability-edges.yml
  title: Shippeo Business Capability Map
  type: CapabilityMap
  url: capabilities/shippeo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shippeo/agentic-access/shippeo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shippeo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shippeo/security/shippeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippeo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shippeo/authentication/shippeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippeo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shippeo.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shippeo.com
- group: start
  title: ''
  type: SignUp
  url: https://developers.shippeo.com
- group: operate
  title: ''
  type: StatusPage
  url: https://shippeo.statuspage.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shippeo
- group: commercial
  href: https://artifacts.apis.io/shippeo/plans/shippeo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippeo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shippeo/rate-limits/shippeo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shippeo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shippeo/finops/shippeo-finops.yml
  title: ''
  type: FinOps
  url: finops/shippeo-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages render only via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.shippeo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-12'
description: Shippeo is a global leader in real-time multimodal transportation visibility, helping major shippers and logistics service providers deliver exceptional customer service and achieve operational excellence. The platform offers predictive and real-time information for deliveries across road, rail, sea, and air, with APIs and webhooks that enable TMS, ERP, and control‑tower systems to submit transport orders, feed GPS positions, retrieve ETAs, statuses, milestone events, and receive real‑time event notifications. API access is enterprise‑grade, with OAuth2 client IDs provisioned through the developer portal after contracting with Shippeo.
finops:
- has_sources: true
  method: generated
  name: Shippeo Finops
  primary_unit: ''
  service_category: Supply Chain Visibility
  slug: shippeo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippeo.png
json_schemas:
- name: Eta
  property_count: 5
  slug: shippeo-eta
- name: EventSubscriptionInput
  property_count: 2
  slug: shippeo-event-subscription-input
- name: EventSubscription
  property_count: 4
  slug: shippeo-event-subscription
- name: PositionInput
  property_count: 5
  slug: shippeo-position-input
- name: Position
  property_count: 6
  slug: shippeo-position
- name: TransportOrderInput
  property_count: 4
  slug: shippeo-transport-order-input
- name: TransportOrder
  property_count: 7
  slug: shippeo-transport-order
jsonld:
- class_count: 7
  name: Shippeo Context
  property_count: 25
  slug: shippeo-context
layout: provider
modified: '2026-07-12'
name: Shippeo
nav: Providers
network: true
overview: 'Shippeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ETA and Status API, Event Subscriptions API, Positions API, and 1 more. Tagged areas include Supply Chain, Transportation Visibility, Real-Time Visibility, Logistics, and Shipment Tracking.


  The Shippeo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shippeo''s developer surface includes authentication, documentation, signup flow, and 27 more developer resources.'
plans:
- name: Shippeo Plans Pricing
  plan_count: 1
  slug: shippeo-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Shippeo Rate Limits
  slug: shippeo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Shippeo API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: shippeo-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shippeo/shippeo-2026-09-02T155227.png
security:
- kind: authentication
  name: Shippeo Authentication
  slug: shippeo-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Shippeo Domain Security
  slug: shippeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: shippeo-manage-event-subscriptions
  slug: shippeo-manage-event-subscriptions
  url: https://artifacts.apis.io/shippeo/skills/shippeo-manage-event-subscriptions.md
- name: shippeo-positions-workflow
  slug: shippeo-positions-workflow
  url: https://artifacts.apis.io/shippeo/skills/shippeo-positions-workflow.md
- name: shippeo-transport-order-workflow
  slug: shippeo-transport-order-workflow
  url: https://artifacts.apis.io/shippeo/skills/shippeo-transport-order-workflow.md
slug: shippeo
tags:
- Supply Chain
- Transportation Visibility
- Real-Time Visibility
- Logistics
- Shipment Tracking
- ETA
- Freight
- Supply Chain Visibility
- Software-as-a-Service
website: https://www.shippeo.com
---
