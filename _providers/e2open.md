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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: E2open Agentic Access
  operation_count: 9
  slug: e2open-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: E2open supply chain platform APIs enable supply chain event management, transportation management, customs compliance, and end-to-end shipment visibility. The platform supports REST/JSON, XML, and EDI
  name: E2open Supply Chain Platform API
  slug: e2open-supply-chain-api
- description: E2open Transportation Management API provides appointment scheduling, carrier integration, and real-time rating capabilities. REST endpoints allow carriers to POST documents, retrieve current rates, m
  name: E2open Transportation Management API
  slug: e2open-transportation-management-api
- baseURL: https://api.e2open.com
  baseurl_source: declared
  description: Ocean shipping booking management
  name: e2open Bookings API
  slug: e2open-bookings-api
- baseURL: https://api.e2open.com
  baseurl_source: declared
  description: Ocean carrier schedule lookup
  name: e2open Schedules API
  slug: e2open-schedules-api
- baseURL: https://api.e2open.com
  baseurl_source: declared
  description: Bill of lading shipping instructions
  name: e2open Shipping Instructions API
  slug: e2open-shipping-instructions-api
- baseURL: https://api.e2open.com
  baseurl_source: declared
  description: Container and shipment tracking
  name: e2open Tracking API
  slug: e2open-tracking-api
artifact_total: 31
collections:
- collection_type: open
  name: INTTRA Ocean Execution API (e2open) Bookings API
  slug: open-e2open-bookings-api
- collection_type: open
  name: INTTRA Ocean Execution API (e2open) Bookings Schedules API
  slug: open-e2open-schedules-api
- collection_type: open
  name: INTTRA Ocean Execution API (e2open) Bookings Shipping Instructions API
  slug: open-e2open-shipping-instructions-api
- collection_type: open
  name: INTTRA Ocean Execution API (e2open) Bookings Tracking API
  slug: open-e2open-tracking-api
- collection_type: open
  name: INTTRA Ocean Execution API (e2open)
  slug: open-inttra-ocean-execution
common:
- group: agent
  href: https://artifacts.apis.io/e2open/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/e2open/rules/e2open-rules.yml
  title: ''
  type: Spectral
  url: rules/e2open-rules.yml
- group: design
  href: https://artifacts.apis.io/e2open/rules/e2open-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/e2open-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/e2open/json-ld/e2open-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/e2open-context.jsonld
- group: design
  href: https://artifacts.apis.io/e2open/vocabulary/e2open-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/e2open-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/e2open/data-model/e2open-data-model.yml
  title: ''
  type: DataModel
  url: data-model/e2open-data-model.yml
- group: auth
  href: https://artifacts.apis.io/e2open/security/e2open-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/e2open-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/e2open/errors/e2open-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/e2open-problem-types.yml
- group: design
  href: https://artifacts.apis.io/e2open/conformance/e2open-conformance.yml
  title: ''
  type: Conformance
  url: conformance/e2open-conformance.yml
- group: auth
  href: https://artifacts.apis.io/e2open/well-known/e2open-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/e2open-www-security.txt
- group: auth
  href: https://artifacts.apis.io/e2open/well-known/e2open-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/e2open-security.txt
- group: agent
  href: https://artifacts.apis.io/e2open/well-known/e2open-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/e2open-well-known.yml
- group: other
  href: https://artifacts.apis.io/e2open/hosts/e2open-hosts.yml
  title: ''
  type: Hosts
  url: hosts/e2open-hosts.yml
- group: other
  href: https://artifacts.apis.io/e2open/vendors/e2open-vendors.yml
  title: ''
  type: Vendors
  url: vendors/e2open-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.e2open.com/news/
- group: start
  title: ''
  type: Login
  url: https://my.e2open.com/login/
- group: commercial
  href: https://artifacts.apis.io/e2open/plans/e2open-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/e2open-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/e2open/rate-limits/e2open-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/e2open-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/e2open/finops/e2open-finops.yml
  title: ''
  type: FinOps
  url: finops/e2open-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.e2open.com/blog/
- group: other
  href: https://artifacts.apis.io/e2open/capabilities/e2open-capability-edges.yml
  title: e2open Business Capability Map
  type: CapabilityMap
  url: capabilities/e2open-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/e2open/agentic-access/e2open-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/e2open-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/e2open/security/e2open-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/e2open-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/e2open/security/e2open-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/e2open-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/e2open/authentication/e2open-authentication.yml
  title: ''
  type: Authentication
  url: authentication/e2open-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/e2open
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/e2open
- group: company
  title: ''
  type: Website
  url: https://www.e2open.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/e2open/refs/heads/main/openapi/inttra-ocean-execution-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/e2open/refs/heads/main/json-schema/e2open-shipment-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/e2open/refs/heads/main/json-ld/e2open-context.jsonld
- group: start
  title: ''
  type: Portal
  url: https://apidocs.inttra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.e2open.com/e2open-network-connectivity/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.e2open.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inttra.com/legal/
- group: start
  title: ''
  type: GettingStarted
  url: https://marketplace.e2open.com/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.e2open.com/knowledgecenter/inttra-resources/
- group: other
  href: https://artifacts.apis.io/e2open/privacy/e2open-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/e2open-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: The API documentation is hosted on a Postman portal (apidocs.inttra.com) that returns HTML only and provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://apidocs.inttra.com/
  reason: js-rendered-docs
  state: unreadable
description: E2open provides a comprehensive supply chain software platform that connects manufacturers, logistics providers, carriers, and retailers through a cloud‑based SaaS solution. The network enables real‑time visibility of shipments, predictive analytics to anticipate disruptions, automated customs compliance, and collaborative planning tools. By integrating with ERP, TMS, and WMS systems, it helps enterprises improve efficiency, reduce costs, and enhance sustainability across global trade operations.
finops:
- has_sources: true
  method: generated
  name: E2open Finops
  primary_unit: ''
  service_category: Supply Chain
  slug: e2open-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/e2open.png
json_schemas:
- name: BookingAmendment
  property_count: 3
  slug: e2open-booking-amendment
- name: BookingList
  property_count: 3
  slug: e2open-booking-list
- name: BookingRequest
  property_count: 9
  slug: e2open-booking-request
- name: Booking
  property_count: 17
  slug: e2open-booking
- name: ContainerTracking
  property_count: 6
  slug: e2open-container-tracking
- name: ScheduleList
  property_count: 2
  slug: e2open-schedule-list
- name: e2open / INTTRA Ocean Shipment
  property_count: 19
  slug: e2open-shipment
- name: ShippingInstructionsRequest
  property_count: 11
  slug: e2open-shipping-instructions-request
- name: ShippingInstructions
  property_count: 14
  slug: e2open-shipping-instructions
jsonld:
- class_count: 4
  name: E2Open Context
  property_count: 28
  slug: e2open-context
layout: provider
modified: '2026-10-06'
name: E2open
nav: Providers
network: true
overview: 'E2open publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bookings API, Schedules API, Shipping Instructions API, and 3 more. Tagged areas include Logistics, Supply Chain, Transportation, Booking, and Visibility.


  The E2open catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  E2open''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, support, and 32 more developer resources.'
plans:
- name: E2open Plans Pricing
  plan_count: 3
  slug: e2open-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: E2open Rate Limits
  slug: e2open-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: E2open — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: e2open-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: E2open API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: e2open-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 51.7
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/e2open/e2open-2026-06-20T180355.png
security:
- kind: authentication
  name: E2open Authentication
  slug: e2open-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: E2open Domain Security
  slug: e2open-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: E2open Vulnerability Disclosure
  slug: e2open-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: e2open-create-and-retrieve-booking
  slug: e2open-create-and-retrieve-booking
  url: https://artifacts.apis.io/e2open/skills/e2open-create-and-retrieve-booking.md
slug: e2open
tags:
- Logistics
- Supply Chain
- Transportation
- Booking
- Visibility
website: https://www.e2open.com/
---
