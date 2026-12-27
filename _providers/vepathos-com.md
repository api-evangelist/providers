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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 4
  name: Vepathos Agentic Access
  operation_count: 45
  slug: vepathos-com-agentic-access
  summary_line: 45 operations · 29 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Stops with a destination, package details and optional time windows.
  name: Vepathos Deliveries API
  slug: vepathos-com-deliveries-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Driver records with schedules, start and end points and work areas.
  name: Vepathos Drivers API
  slug: vepathos-com-drivers-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: How many units of each vehicle type a run can use. The sum of `vehicles[].qty` counts against your plan's units per fleet.
  name: Vepathos Fleets API
  slug: vepathos-com-fleets-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Delivery lots, optimization runs and the routes they produce.
  name: Vepathos Lots API
  slug: vepathos-com-lots-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Depots, warehouses and the other fixed places routes start from.
  name: Vepathos Milestones API
  slug: vepathos-com-milestones-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Package and stop presets for the web planner. Accepts the web session, not API access tokens.
  name: Vepathos Templates API
  slug: vepathos-com-templates-api
- baseURL: https://api.vepathos.com
  baseurl_source: declared
  description: Vehicle types with the volume, weight and consumption the planner works with.
  name: Vepathos Vehicles API
  slug: vepathos-com-vehicles-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/vepathos-com/capabilities/vepathos-com-capability-edges.yml
  title: Vepathos Business Capability Map
  type: CapabilityMap
  url: capabilities/vepathos-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vepathos-com/agentic-access/vepathos-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vepathos-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vepathos-com/plans/vepathos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vepathos-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vepathos-com/rules/vepathos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vepathos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vepathos-com/json-ld/vepathos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vepathos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vepathos-com/vocabulary/vepathos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vepathos-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vepathos-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vepathos-com/data-model/vepathos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vepathos-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vepathos-com/errors/vepathos-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vepathos-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vepathos-com/conformance/vepathos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vepathos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vepathos-com/well-known/vepathos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vepathos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vepathos-com/hosts/vepathos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vepathos-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vepathos-com/authentication/vepathos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vepathos-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vepathos-com/security/vepathos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vepathos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vepathos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.vepathos.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vepathos.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://vepathos.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vepathos.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vepathos.com/terms
created: '2026-11-27'
description: Vepathos provides an online route planning platform for last‑mile delivery operations. It optimizes fleet routes, balances loads across trucks, vans and bikes, and integrates with existing store systems via chat or file uploads. The service offers a free tier for testing and multiple paid plans scaling to enterprise needs, with per‑stop pricing and unlimited API credentials for high‑volume fleets.
image: https://vepathos.com/opengraph-image
json_schemas:
- name: DeliveryCreate
  property_count: 17
  slug: vepathos-com-delivery-create
- name: DeliveryLotResponse
  property_count: 10
  slug: vepathos-com-delivery-lot-response
- name: DeliveryResponse
  property_count: 19
  slug: vepathos-com-delivery-response
- name: DeliveryUpdate
  property_count: 17
  slug: vepathos-com-delivery-update
- name: DriverResponse
  property_count: 8
  slug: vepathos-com-driver-response
- name: DriverUpdate
  property_count: 7
  slug: vepathos-com-driver-update
jsonld:
- class_count: 87
  name: Vepathos Com Context
  property_count: 180
  slug: vepathos-com-context
layout: provider
modified: '2026-11-27'
name: Vepathos
nav: Providers
network: true
overview: 'Vepathos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Deliveries API, Drivers API, Fleets API, and 4 more. Tagged areas include Company, Logistics, Route Optimization, Delivery, and Software-as-a-Service.


  The Vepathos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vepathos'' developer surface includes authentication, API reference, pricing, support, and 16 more developer resources.'
plans:
- name: Vepathos Plans Pricing
  plan_count: 5
  slug: vepathos-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Vepathos API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: vepathos-com-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vepathos Authentication
  slug: vepathos-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vepathos Domain Security
  slug: vepathos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: vepathos-com-create-and-retrieve-delivery
  slug: vepathos-com-create-and-retrieve-delivery
  url: https://artifacts.apis.io/vepathos-com/skills/vepathos-com-create-and-retrieve-delivery.md
- name: vepathos-com-driver-crud
  slug: vepathos-com-driver-crud
  url: https://artifacts.apis.io/vepathos-com/skills/vepathos-com-driver-crud.md
- name: vepathos-com-fleet-create-and-retrieve
  slug: vepathos-com-fleet-create-and-retrieve
  url: https://artifacts.apis.io/vepathos-com/skills/vepathos-com-fleet-create-and-retrieve.md
- name: vepathos-com-milestones-crud
  slug: vepathos-com-milestones-crud
  url: https://artifacts.apis.io/vepathos-com/skills/vepathos-com-milestones-crud.md
slug: vepathos-com
tags:
- Company
- Logistics
- Route Optimization
- Delivery
- Software-as-a-Service
website: https://vepathos.com/
---
