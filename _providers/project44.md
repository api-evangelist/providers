---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: negotiable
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: project44 Agentic Access
  operation_count: 9
  slug: project44-agentic-access
  summary_line: 9 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://na12.api.project44.com/api/v4
  baseurl_source: declared
  description: Shipment tracking and management
  name: project44 Shipments API
  slug: project44-shipments-api
- baseURL: https://na12.api.project44.com/api/v4
  baseurl_source: declared
  description: Shipment status updates
  name: project44 Status API
  slug: project44-status-api
- baseURL: https://na12.api.project44.com/api/v4
  baseurl_source: declared
  description: Real-time position and event tracking
  name: project44 Tracking API
  slug: project44-tracking-api
- baseURL: https://na12.api.project44.com/api/v4
  baseurl_source: declared
  description: Webhook subscription management
  name: project44 Webhooks API
  slug: project44-webhooks-api
artifact_total: 36
asyncapis:
- description: project44 publishes real-time freight visibility events via webhooks. Events include shipment status updates, position changes, ETA revisions, and exception alerts across TL, LTL, ocean, air, and parc
  name: project44 Shipment Events API
  slug: project44-shipment-events-asyncapi
collections:
- collection_type: open
  name: project44 Tracking Shipments API
  slug: open-project44-shipments-api
- collection_type: open
  name: project44 Tracking Shipments Status API
  slug: open-project44-status-api
- collection_type: open
  name: project44 Shipments Tracking API
  slug: open-project44-tracking-api
- collection_type: open
  name: project44 Tracking API
  slug: open-project44-tracking
- collection_type: open
  name: project44 Tracking Shipments Webhooks API
  slug: open-project44-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/project44/capabilities/project44-capability-edges.yml
  title: project44 Business Capability Map
  type: CapabilityMap
  url: capabilities/project44-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/project44/agentic-access/project44-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/project44-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/project44/security/project44-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/project44-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/project44/security/project44-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/project44-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/project44/authentication/project44-authentication.yml
  title: ''
  type: Authentication
  url: authentication/project44-authentication.yml
- group: auth
  href: https://artifacts.apis.io/project44/scopes/project44-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/project44-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/project44
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/project-44
- group: company
  title: ''
  type: Website
  url: https://www.project44.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.project44.com/
- group: commercial
  href: https://artifacts.apis.io/project44/plans/project44-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/project44-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/project44/rate-limits/project44-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/project44-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/project44/finops/project44-finops.yml
  title: ''
  type: FinOps
  url: finops/project44-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.project44.com/feed/
- group: other
  href: https://artifacts.apis.io/project44/compliance/project44-compliance.yml
  title: ''
  type: Attestations
  url: compliance/project44-compliance.yml
created: '2026-05-08'
description: project44 is the supply chain visibility platform that connects, automates, and provides predictive analytics across multimodal shipments worldwide.
finops:
- has_sources: true
  method: generated
  name: project44 Finops
  primary_unit: ''
  service_category: Logistics
  slug: project44-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/project44.png
json_schemas:
- name: Error
  property_count: 3
  slug: project44-error
- name: ETAWindow
  property_count: 5
  slug: project44-etawindow
- name: PageInfo
  property_count: 4
  slug: project44-pageinfo
- name: Position
  property_count: 6
  slug: project44-position
- name: project44 Shipment
  property_count: 16
  slug: project44-shipment
- name: ShipmentCreate
  property_count: 4
  slug: project44-shipmentcreate
- name: ShipmentDetail
  property_count: 2
  slug: project44-shipmentdetail
- name: ShipmentException
  property_count: 5
  slug: project44-shipmentexception
- name: ShipmentStop
  property_count: 13
  slug: project44-shipmentstop
- name: ShipmentStopInput
  property_count: 7
  slug: project44-shipmentstopinput
- name: StatusUpdate
  property_count: 10
  slug: project44-statusupdate
- name: TimeWindow
  property_count: 2
  slug: project44-timewindow
- name: WebhookSubscription
  property_count: 5
  slug: project44-webhooksubscription
- name: WebhookSubscriptionCreate
  property_count: 3
  slug: project44-webhooksubscriptioncreate
json_structures:
- name: project44 Structure
  property_count: 0
  slug: project44-structure
jsonld:
- class_count: 0
  name: Project44 Context
  property_count: 28
  slug: project44-context
layout: provider
modified: '2026-05-19'
name: project44
nav: Providers
network: true
overview: 'project44 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Shipments API, Status API, Tracking API, and 1 more. Tagged areas include Logistics, Supply Chain Visibility, Tracking, Freight, and Multi-Modal.


  The project44 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  project44''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: project44 Plans Pricing
  plan_count: 1
  slug: project44-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: project44 Rate Limits
  slug: project44-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: project44 — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: project44-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: project44 — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: project44-jsonschema-spectral-rules
scopes:
- name: project44 Scopes
  scope_count: 3
  slug: project44-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 17.9
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 62.8
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/project44/project44-2026-06-20T192205.png
security:
- kind: authentication
  name: project44 Authentication
  slug: project44-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: project44 Domain Security
  slug: project44-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: project44 Trust Center
  slug: project44-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
slug: project44
tags:
- Logistics
- Supply Chain Visibility
- Tracking
- Freight
- Multi-Modal
website: https://www.project44.com/
---
