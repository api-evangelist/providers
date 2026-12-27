---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Revvo Agentic Access
  operation_count: 15
  slug: revvo-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: Api key management (requires admin access)
  name: Revvo Api-keys API
  slug: revvo-api-keys-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: Get authorization token using an API key
  name: Revvo Auth API
  slug: revvo-auth-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: The Device API
  name: Revvo Device API
  slug: revvo-device-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: The Event API
  name: Revvo Event API
  slug: revvo-event-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: The Fleet API
  name: Revvo Fleet API
  slug: revvo-fleet-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: The Tire Operation API
  name: Revvo Tire Operation API
  slug: revvo-tire-operation-api
- baseURL: https://api.revvo.ai/v0
  baseurl_source: declared
  description: The Vehicle API
  name: Revvo Vehicle API
  slug: revvo-vehicle-api
arazzos:
- description: Authenticate, create a vehicle, register its gateway and sensors, then verify.
  name: Onboard a vehicle and its tire sensors
  slug: revvo-onboard-vehicle
- description: Authenticate and read tire events/alerts for a fleet over a time window.
  name: Pull tire events for a fleet
  slug: revvo-pull-tire-events
artifact_total: 23
collections:
- collection_type: open
  name: revvo-api Api-keys API
  slug: open-revvo-api-keys-api
- collection_type: open
  name: revvo-api Api-keys Auth API
  slug: open-revvo-auth-api
- collection_type: open
  name: revvo-api Api-keys Device API
  slug: open-revvo-device-api
- collection_type: open
  name: revvo-api Api-keys Event API
  slug: open-revvo-event-api
- collection_type: open
  name: revvo-api Api-keys Fleet API
  slug: open-revvo-fleet-api
- collection_type: open
  name: revvo-api Api-keys Tire Operation API
  slug: open-revvo-tire-operation-api
- collection_type: open
  name: revvo-api Api-keys Vehicle API
  slug: open-revvo-vehicle-api
common:
- group: other
  href: https://artifacts.apis.io/revvo/capabilities/revvo-capability-edges.yml
  title: Revvo Business Capability Map
  type: CapabilityMap
  url: capabilities/revvo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.revvo.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.revvo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.revvo.ai/product/revvo-api/
- group: docs
  title: ''
  type: APIReference
  url: https://api.revvo.ai/v0/swagger-ui
- group: company
  title: ''
  type: Blog
  url: https://www.revvo.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.revvo.ai/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.revvo.ai/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revvo.ai/product/revvo-api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revvo.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revvo.ai/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revvo.ai
- group: auth
  href: https://artifacts.apis.io/revvo/authentication/revvo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revvo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/revvo/agentic-access/revvo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revvo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/revvo/security/revvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revvo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/revvo/errors/revvo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revvo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revvo/lifecycle/revvo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revvo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/revvo/conventions/revvo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revvo-conventions.yml
- group: design
  href: https://artifacts.apis.io/revvo/conformance/revvo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revvo-conformance.yml
- group: design
  href: https://artifacts.apis.io/revvo/data-model/revvo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revvo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/revvo/mcp/revvo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/revvo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/revvo/llms/revvo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revvo-llms.txt
- group: other
  href: https://artifacts.apis.io/revvo/overlays/revvo-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revvo-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/revvo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/revvo/arazzo/revvo-onboard-vehicle.yml
  title: Onboard a vehicle and its tire sensors
  type: Arazzo
  url: arazzo/revvo-onboard-vehicle.yml
- group: design
  href: https://artifacts.apis.io/revvo/arazzo/revvo-pull-tire-events.yml
  title: Pull tire events for a fleet
  type: Arazzo
  url: arazzo/revvo-pull-tire-events.yml
- group: commercial
  href: https://artifacts.apis.io/revvo/terms/revvo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revvo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revvo/privacy/revvo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revvo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revvo/eligibility/revvo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revvo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revvo/ai-preferences/revvo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revvo-ai-preferences.yml
created: '2026-07-17'
description: 'Revvo is an AI-powered tire and fleet management platform. Its TireIQ engine connects to OEM and aftermarket TPMS sensors and turns raw tire data into real-time pressure, temperature, tread-wear, puncture and vehicle-off alerts delivered by SMS, email or API. The Revvo API is a v0 REST interface that lets fleets register gateways and sensors, manage vehicles and tires, and pull tire events, all scoped to a fleet. Authentication is a two-step exchange: a fleet API key is presented to POST /auth to mint a short-lived JWT, which is then sent as a bearer token on every operation. Revvo integrates with Geotab, Samsara, Motive, Fleetio, Lytx, Azuga and Zapier, and serves fleets across logistics, waste, food and beverage, oil and gas, and passenger transit.'
image: https://www.revvo.ai/wp-content/uploads/2023/11/cropped-Revvo_Icon_Black.png
layout: provider
modified: '2026-07-21'
name: Revvo
nav: Providers
network: true
overview: 'Revvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Api-keys API, Auth API, Device API, and 4 more. Tagged areas include Company, Fleet Management, Transportation, Tire Management, and TPMS.


  The Revvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Revvo''s developer surface includes documentation, API reference, engineering blog, support, signup flow, pricing, authentication, and 23 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Revvo API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 8
  slug: revvo-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.96
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/revvo/revvo-2026-09-02T153731.png
security:
- kind: authentication
  name: Revvo Authentication
  slug: revvo-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Revvo Domain Security
  slug: revvo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Authenticate and check fleet tire status
  slug: revvo-authenticate-and-check-fleet
  url: https://artifacts.apis.io/revvo/skills/revvo-authenticate-and-check-fleet.md
- name: Onboard a vehicle and its tire sensors
  slug: revvo-onboard-vehicle-and-sensors
  url: https://artifacts.apis.io/revvo/skills/revvo-onboard-vehicle-and-sensors.md
- name: Pull tire events and alerts for a fleet
  slug: revvo-pull-tire-events
  url: https://artifacts.apis.io/revvo/skills/revvo-pull-tire-events.md
slug: revvo
tags:
- Company
- Fleet Management
- Transportation
- Tire Management
- TPMS
- Telematics
- IoT
- Logistics
website: https://www.revvo.ai
---
