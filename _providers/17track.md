---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: 17TRACK Agentic Access
  operation_count: 9
  slug: 17track-agentic-access
  summary_line: 9 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.17track.net/track/v1
  baseurl_source: declared
  description: Core tracking operations for registering, retrieving, and managing shipment tracking numbers.
  name: 17TRACK Tracking API
  slug: 17track-tracking-api
- baseURL: https://api.17track.net/track/v1
  baseurl_source: declared
  description: Webhook push notification management for receiving automatic tracking updates.
  name: 17TRACK Webhooks API
  slug: 17track-webhooks-api
artifact_total: 35
collections:
- collection_type: open
  name: 17TRACK Tracking API
  slug: open-17track-tracking-api
- collection_type: open
  name: 17TRACK Tracking Webhooks API
  slug: open-17track-webhooks-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.17track.net/en/about/privacy
- group: commercial
  href: https://artifacts.apis.io/17track/plans/17track-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/17track-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/17track/rules/17track-rules.yml
  title: ''
  type: Spectral
  url: rules/17track-rules.yml
- group: design
  href: https://artifacts.apis.io/17track/rules/17track-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/17track-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/17track/json-ld/17track-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/17track-context.jsonld
- group: design
  href: https://artifacts.apis.io/17track/vocabulary/17track-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/17track-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/17track/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/17track/data-model/17track-data-model.yml
  title: ''
  type: DataModel
  url: data-model/17track-data-model.yml
- group: design
  href: https://artifacts.apis.io/17track/errors/17track-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/17track-problem-types.yml
- group: design
  href: https://artifacts.apis.io/17track/conformance/17track-conformance.yml
  title: ''
  type: Conformance
  url: conformance/17track-conformance.yml
- group: agent
  href: https://artifacts.apis.io/17track/llms/17track-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/17track-llms.txt
- group: agent
  href: https://artifacts.apis.io/17track/well-known/17track-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/17track-well-known.yml
- group: other
  href: https://artifacts.apis.io/17track/hosts/17track-hosts.yml
  title: ''
  type: Hosts
  url: hosts/17track-hosts.yml
- group: build
  href: https://artifacts.apis.io/17track/integrations/17track-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/17track-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/17track/vendors/17track-vendors.yml
  title: ''
  type: Vendors
  url: vendors/17track-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/17TRACK
- group: commercial
  href: https://artifacts.apis.io/17track/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/17track/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/17track/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.17track.net/en/blog
- group: other
  href: https://artifacts.apis.io/17track/capabilities/17track-capability-edges.yml
  title: 17TRACK Business Capability Map
  type: CapabilityMap
  url: capabilities/17track-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/17track/agentic-access/17track-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/17track-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/17track/security/17track-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/17track-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/17track/authentication/17track-authentication.yml
  title: ''
  type: Authentication
  url: authentication/17track-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.17track.net
- group: other
  title: ''
  type: Developer
  url: https://www.17track.net/en/api
- group: docs
  title: ''
  type: Documentation
  url: https://asset.17track.net/api/document/v1_en/index.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.17track.net
- group: commercial
  title: ''
  type: Pricing
  url: https://www.17track.net/en/api
- group: start
  title: ''
  type: Signup
  url: https://www.17track.net/en/api
coverage:
  checked: '2026-12-06'
  detail: The provider's developer portal page returns HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.17track.net/en/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: 17TRACK provides a global package tracking service that supports over 3,300 carriers worldwide, offering real-time shipment status, detailed tracking history, and webhook notifications for developers to integrate tracking into applications. The platform delivers accurate, up-to-date delivery information, multi-language support, and a user-friendly API designed for e‑commerce, logistics, and mobile apps.
examples:
- key_count: 4
  name: Get Track Info
  slug: get-track-info
- key_count: 4
  name: Register Tracking
  slug: register-tracking
- key_count: 4
  name: Stop Tracking
  slug: stop-tracking
- key_count: 4
  name: Webhook Push Payload
  slug: webhook-push-payload
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/17track.png
json_schemas:
- name: BatchResponse
  property_count: 2
  slug: 17track-batch-response
- name: ChangeCarrierRequest
  property_count: 2
  slug: 17track-change-carrier-request
- name: ChangeInfoRequest
  property_count: 2
  slug: 17track-change-info-request
- name: RegisterRequest
  property_count: 2
  slug: 17track-register-request
- name: TrackInfoResponse
  property_count: 2
  slug: 17track-track-info-response
- name: TrackListRequest
  property_count: 3
  slug: 17track-track-list-request
- name: TrackNumberRequest
  property_count: 1
  slug: 17track-track-number-request
- name: BatchResponse
  property_count: 2
  slug: BatchResponse
- name: ChangeCarrierRequest
  property_count: 2
  slug: ChangeCarrierRequest
- name: ChangeInfoRequest
  property_count: 2
  slug: ChangeInfoRequest
- name: RegisterRequest
  property_count: 2
  slug: RegisterRequest
- name: TrackInfoResponse
  property_count: 2
  slug: TrackInfoResponse
- name: TrackListRequest
  property_count: 3
  slug: TrackListRequest
- name: TrackNumberRequest
  property_count: 1
  slug: TrackNumberRequest
jsonld:
- class_count: 7
  name: 17Track Context
  property_count: 8
  slug: 17track-context
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 7
  name: context Context
  property_count: 18
  slug: context
layout: provider
modified: '2026-10-06'
name: 17TRACK
nav: Providers
network: true
overview: '17TRACK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Tracking API and Webhooks API. Tagged areas include Shipping, Package Tracking, Logistics, Carrier, and Delivery.


  The 17TRACK catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  17TRACK''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: 17TRACK Plans Pricing
  plan_count: 4
  slug: 17track-plans-pricing
- name: Plans
  plan_count: 6
  slug: plans
random_paper: 37
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 17TRACK — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 17track-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: 17TRACK API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: 17track-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 20.4
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.49
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/17track/17track-2026-06-20T162321.png
security:
- kind: authentication
  name: 17TRACK Authentication
  slug: 17track-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 17TRACK Domain Security
  slug: 17track-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: tracking
  slug: 17track-tracking
  url: https://artifacts.apis.io/17track/skills/17track-tracking.md
slug: 17track
tags:
- Shipping
- Package Tracking
- Logistics
- Carrier
- Delivery
- Webhook
website: https://www.17track.net
---
