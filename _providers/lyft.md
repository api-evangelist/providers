---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Lyft Agentic Access
  operation_count: 19
  slug: lyft-agentic-access
  summary_line: 19 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for creating, scheduling, tracking, and managing rides on behalf of passengers who may not have a Lyft account.
  name: lyft Concierge Rides API
  phrasing_intents:
  - id: listConciergeRides
    intent: List concierge rides
    question: Which rides have been created through our concierge program?
  - id: createConciergeRide
    intent: Request a concierge ride for a passenger
    question: How do I book a Lyft ride for a patient who doesn't have an account?
  - id: getConciergeRide
    intent: Get a concierge ride's details
    question: What is the current status and driver of a concierge ride?
  - id: cancelConciergeRide
    intent: Cancel a concierge ride
    question: Can I cancel a concierge ride that hasn't been completed yet?
  - id: getConciergeRideStatus
    intent: Track a concierge ride in real time
    question: Where is the driver for my concierge ride right now?
  phrasing_ops: 5
  slug: lyft-concierge-rides-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for estimating ride costs for concierge bookings.
  name: lyft Cost Estimates API
  phrasing_intents:
  - id: listConciergeCostEstimates
    intent: Estimate a concierge ride cost
    question: How much will a concierge ride cost from here to there?
  - id: listCostEstimates
    intent: Get price estimates for a standard Lyft ride
    question: What would a regular Lyft ride between two coordinates cost, with distance and duration?
  phrasing_ops: 2
  slug: lyft-cost-estimates-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for checking the availability and proximity of nearby Lyft drivers.
  name: lyft Drivers API
  phrasing_intents:
  - id: listNearbyDrivers
    intent: Find nearby drivers for each ride type
    question: Which drivers are available near a pickup location?
  phrasing_ops: 1
  slug: lyft-drivers-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for estimating the time for the nearest driver to reach a specified pickup location.
  name: lyft ETA API
  phrasing_intents:
  - id: listETAs
    intent: Get pickup ETAs for a location
    question: How long will it take for a Lyft to reach me at my pickup location?
  phrasing_ops: 1
  slug: lyft-eta-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for retrieving profile information for the authenticated Lyft user.
  name: lyft Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get my ride-share profile
    question: What name and verification status does Lyft have on file for me?
  phrasing_ops: 1
  slug: lyft-profile-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for retrieving available ride types for concierge bookings.
  name: lyft Ride Types API
  phrasing_intents:
  - id: listConciergeRideTypes
    intent: List concierge ride types
    question: Which ride types can I book through the concierge program at a location?
  - id: listRideTypes
    intent: List ride types at a location
    question: What ride types are available at a given location?
  phrasing_ops: 2
  slug: lyft-ride-types-api
- baseURL: https://api.lyft.com
  baseurl_source: declared
  description: Endpoints for requesting, tracking, canceling, and managing Lyft rides on behalf of an authenticated user.
  name: lyft Rides API
  phrasing_intents:
  - id: listRides
    intent: List my rides
    question: What rides have I taken recently?
  - id: createRide
    intent: Request a ride
    question: How do I book a Lyft ride from my location?
  - id: getRide
    intent: Get a ride's status and details
    question: Where is my ride right now?
  - id: cancelRide
    intent: Cancel a ride
    question: How do I cancel a ride I requested?
  - id: updateRideDestination
    intent: Change an active ride's destination
    question: Can I change the drop-off location of a ride I'm already in?
  - id: rateRide
    intent: Rate a completed ride
    question: How do I rate a ride I just finished?
  - id: getRideReceipt
    intent: Get a ride's receipt
    question: What did my ride cost and how was the fare broken down?
  phrasing_ops: 7
  slug: lyft-rides-api
- description: Live General Bikeshare Feed Specification (GBFS) feeds for the eight bikeshare and scooter systems Lyft operates — Citi Bike, Divvy, Bay Wheels, Bluebikes, Capital Bikeshare, Biketown, Lyft Scooters D
  name: Lyft Micromobility GBFS Feeds
  slug: lyft-gbfs-feeds
artifact_total: 34
asyncapis:
- description: ''
  name: Lyft Webhooks
  slug: lyft-webhooks
collections:
- collection_type: open
  name: Lyft Concierge Concierge Rides API
  slug: open-lyft-concierge-rides-api
- collection_type: open
  name: Lyft Concierge API
  slug: open-lyft-concierge
- collection_type: open
  name: Lyft Concierge Concierge Rides Cost Estimates API
  slug: open-lyft-cost-estimates-api
- collection_type: open
  name: Lyft Concierge Concierge Rides Drivers API
  slug: open-lyft-drivers-api
- collection_type: open
  name: Lyft Concierge Concierge Rides ETA API
  slug: open-lyft-eta-api
- collection_type: open
  name: Lyft Concierge Concierge Rides Profile API
  slug: open-lyft-profile-api
- collection_type: open
  name: Lyft Ride-Sharing API
  slug: open-lyft-ride-sharing
- collection_type: open
  name: Lyft Concierge Concierge Rides Ride Types API
  slug: open-lyft-ride-types-api
- collection_type: open
  name: Lyft Concierge Concierge Rides API
  slug: open-lyft-rides-api
common:
- group: auth
  href: https://artifacts.apis.io/lyft/security/lyft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lyft-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://lyft.com
- group: other
  href: https://artifacts.apis.io/lyft/capabilities/lyft-capability-edges.yml
  title: lyft Business Capability Map
  type: CapabilityMap
  url: capabilities/lyft-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lyft/agentic-access/lyft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lyft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lyft/security/lyft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lyft/authentication/lyft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lyft-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lyft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lyft
- group: design
  href: https://artifacts.apis.io/lyft/json-ld/lyft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lyft-context.jsonld
- group: docs
  href: https://artifacts.apis.io/lyft/json-schema/lyft-ride-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/lyft-ride-schema.json
- group: docs
  href: https://artifacts.apis.io/lyft/json-schema/lyft-ride-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/lyft-ride-type-schema.json
- group: docs
  href: https://artifacts.apis.io/lyft/json-schema/lyft-cost-estimate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/lyft-cost-estimate-schema.json
- group: company
  title: ''
  type: Blog
  url: https://www.lyft.com/blog
- group: agent
  href: https://artifacts.apis.io/lyft/well-known/lyft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyft-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lyft/scopes/lyft-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lyft-scopes.yml
- group: build
  href: https://artifacts.apis.io/lyft/packages/lyft-packages.yml
  title: ''
  type: Packages
  url: packages/lyft-packages.yml
- group: build
  href: https://artifacts.apis.io/lyft/packages/lyft-packages.yml
  title: Four first-party SDKs (Node, Android, iOS, Go) — all dormant
  type: SDKs
  url: packages/lyft-packages.yml
- group: design
  href: https://artifacts.apis.io/lyft/conformance/lyft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lyft-conformance.yml
- group: design
  href: https://artifacts.apis.io/lyft/errors/lyft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lyft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lyft/lifecycle/lyft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lyft-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lyft/conventions/lyft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lyft-conventions.yml
- group: design
  href: https://artifacts.apis.io/lyft/data-model/lyft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lyft-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lyft/mcp/lyft-mcp.yml
  title: Derived candidate — Lyft ships no reachable MCP server
  type: X-MCPServerCandidate
  url: mcp/lyft-mcp.yml
- group: design
  href: https://artifacts.apis.io/lyft/asyncapi/lyft-webhooks.yml
  title: Subscription scopes published; no event catalogue
  type: Webhooks
  url: asyncapi/lyft-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lyft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lyft/llms/lyft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyft-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lyft/plans/lyft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lyft/rate-limits/lyft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lyft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lyft/finops/lyft-finops.yml
  title: ''
  type: FinOps
  url: finops/lyft-finops.yml
- group: other
  href: https://artifacts.apis.io/lyft/gbfs/lyft-gbfs.yml
  title: 8 systems, 96 anonymous feed endpoints
  type: GBFS
  url: gbfs/lyft-gbfs.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lyft.com/security
- group: start
  title: Requires sign-in
  type: DeveloperPortal
  url: https://www.lyft.com/developers
- group: docs
  title: Concierge API overview (public help centre)
  type: Documentation
  url: https://help.lyft.com/business/hc/en-us/articles/360001599667-Concierge-API-overview
- group: start
  title: Managing your API client and program connections
  type: GettingStarted
  url: https://help.lyft.com/business/hc/en-us/articles/8587470351891-Managing-your-API-client-and-program-connections
- group: operate
  title: ''
  type: Support
  url: https://help.lyft.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lyft.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lyft.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.lyft.com/signup
- group: commercial
  href: https://artifacts.apis.io/lyft/terms/lyft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lyft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lyft/privacy/lyft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lyft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lyft/eligibility/lyft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lyft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lyft/ai-preferences/lyft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lyft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lyft/data-license/lyft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lyft-data-license.yml
created: '2026-05-03'
description: 'Lyft is a transportation network company operating ride-hailing, bikeshare, scooter-share and related mobility services across the United States and Canada. Its API surface has two halves that behave very differently. The ride-hailing developer program — the Rides and Concierge APIs on api.lyft.com, used for patient transport, employee transit and customer-service ride booking — is gated: www.lyft.com/developers redirects to a sign-in, access is granted through a Lyft Business relationship, and the old documentation host developer.lyft.com no longer resolves. The micromobility side is wide open: Lyft serves live GBFS feeds for eight bikeshare and scooter systems (Citi Bike, Divvy, Bay Wheels, Bluebikes, Capital Bikeshare, Biketown, and its own DC and Denver fleets) anonymously from gbfs.lyft.com, alongside a public RFC 8414 OAuth metadata document that publishes the platform''s full 47-scope vocabulary.'
finops:
- has_sources: true
  method: derived
  name: Lyft Finops
  primary_unit: ''
  service_category: ''
  slug: lyft-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lyft.png
json_schemas:
- name: Lyft Cost Estimate
  property_count: 9
  slug: lyft-cost-estimate
- name: Lyft Ride
  property_count: 16
  slug: lyft-ride
- name: Lyft Ride Type
  property_count: 5
  slug: lyft-ride-type
jsonld:
- class_count: 0
  name: Lyft Context
  property_count: 9
  slug: lyft-context
layout: provider
modified: '2026-09-17'
name: Lyft
nav: Providers
network: true
overview: 'Lyft publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Concierge Rides API, Cost Estimates API, Drivers API, and 5 more. Tagged areas include Transportation, Mobility, Ride Hailing, Micromobility, and Bike Share.


  The Lyft catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lyft''s developer surface includes authentication, engineering blog, documentation, getting-started guide, support, signup flow, and 37 more developer resources.'
plans:
- name: Lyft Plans Pricing
  plan_count: 0
  slug: lyft-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Lyft Rate Limits
  slug: lyft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Lyft — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: lyft-jsonschema-spectral-rules
scopes:
- name: Lyft Scopes
  scope_count: 47
  slug: lyft-scopes
  summary_line: 47 scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.68
  coverage:
    artifact_dirs: 41
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 28.0
    contract_quality: 63.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lyft/lyft-2026-06-20T184816.png
security:
- kind: authentication
  name: Lyft Authentication
  slug: lyft-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Lyft Domain Security
  slug: lyft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lyft Vulnerability Disclosure
  slug: lyft-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: lyft-concierge-ride-for-a-passenger
  slug: lyft-concierge-ride-for-a-passenger
  url: https://artifacts.apis.io/lyft/skills/lyft-concierge-ride-for-a-passenger.md
- name: lyft-read-micromobility-feeds
  slug: lyft-read-micromobility-feeds
  url: https://artifacts.apis.io/lyft/skills/lyft-read-micromobility-feeds.md
- name: lyft-request-a-ride
  slug: lyft-request-a-ride
  url: https://artifacts.apis.io/lyft/skills/lyft-request-a-ride.md
slug: lyft
tags:
- Transportation
- Mobility
- Ride Hailing
- Micromobility
- Bike Share
- Scooters
- GBFS
- Logistics
- Travel
website: https://lyft.com
---
