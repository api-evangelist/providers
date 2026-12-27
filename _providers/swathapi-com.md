---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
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
    cli: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: swathapi-com Agentic Access
  operation_count: 16
  slug: swathapi-com-agentic-access
  summary_line: 16 operations · 5 acting
api_count: 1
apis:
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Billing API from swathapi-com — 1 operation(s) for billing.
  name: swathapi-com Billing API
  phrasing_intents:
  - id: create_checkout
    intent: Upgrade to a paid billing plan
    question: How do I pay for a paid Swath plan through Stripe?
  phrasing_ops: 1
  slug: swathapi-com-billing-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Monitors API from swathapi-com — 1 operation(s) for monitors.
  name: swathapi-com Monitors API
  phrasing_intents:
  - id: list_monitors
    intent: List my storm monitors
    question: Which storm monitors have I set up?
  - id: create_monitor
    intent: Create a storm monitor
    question: How do I get email alerts when a hailstorm hits a region?
  phrasing_ops: 2
  slug: swathapi-com-monitors-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Property API from swathapi-com — 1 operation(s) for property.
  name: swathapi-com Property API
  phrasing_intents:
  - id: lookup_property
    intent: Look up a property record
    question: How do I get the property record for an address or parcel ID?
  phrasing_ops: 1
  slug: swathapi-com-property-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Signup API from swathapi-com — 1 operation(s) for signup.
  name: swathapi-com Signup API
  phrasing_intents:
  - id: create_account
    intent: Sign up for a free-tier account
    question: How do I get a free API key to try Swath?
  phrasing_ops: 1
  slug: swathapi-com-signup-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Storms API from swathapi-com — 3 operation(s) for storms.
  name: swathapi-com Storms API
  phrasing_intents:
  - id: storm_proof_document
    intent: Print a storm proof document for an address
    question: Can I embed a printable storm proof document in my own product?
  - id: storms_at_point
    intent: Get verified storm history at a coordinate
    question: Which verified storms hit a given latitude and longitude?
  - id: storms_at_points
    intent: Get storm history for many coordinates
    question: Can I look up storm history for every roof in a map box at once?
  - id: find_storms
    intent: List detected storms
    question: Which storms have been detected in a bounding box?
  phrasing_ops: 4
  slug: swathapi-com-storms-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Swaths API from swathapi-com — 6 operation(s) for swaths.
  name: swathapi-com Swaths API
  phrasing_intents:
  - id: swath_geometry_in_bbox
    intent: Draw verified storm footprints on a map
    question: Which hail and wind swaths cross a bounding box on my map?
  - id: get_swath
    intent: Get a storm summary by id
    question: What does a single storm summary contain?
  - id: get_swath_geometry
    intent: Get a storm's damage footprint as GeoJSON
    question: What shape did a storm's damage footprint take?
  - id: get_swath_report
    intent: List properties hit by a storm
    question: Which properties were hit by a storm, and how hard?
  - id: get_report_quote
    intent: Preview the cost of a storm report
    question: How many properties would a storm report return before I pay for it?
  - id: email_report
    intent: Email a storm report summary to my account
    question: Can I email a storm report summary to my account email?
  phrasing_ops: 6
  slug: swathapi-com-swaths-api
- baseURL: https://swathapi.com
  baseurl_source: declared
  description: The Usage API from swathapi-com — 1 operation(s) for usage.
  name: swathapi-com Usage API
  phrasing_intents:
  - id: get_usage
    intent: Check my current plan and credit usage
    question: How many credits have I used this month on the Swath API?
  phrasing_ops: 1
  slug: swathapi-com-usage-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/swathapi-com/capabilities/swathapi-com-capability-edges.yml
  title: swathapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/swathapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/swathapi-com/agentic-access/swathapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swathapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/swathapi-com/rate-limits/swathapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swathapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swathapi-com/plans/swathapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swathapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swathapi-com/rules/swathapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/swathapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/swathapi-com/json-ld/swathapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swathapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/swathapi-com/vocabulary/swathapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swathapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/swathapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swathapi-com/data-model/swathapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swathapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/swathapi-com/authentication/swathapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swathapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/swathapi-com/errors/swathapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swathapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swathapi-com/conformance/swathapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swathapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swathapi-com/well-known/swathapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swathapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/swathapi-com/hosts/swathapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swathapi-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://swathapi.com/status
- group: auth
  href: https://artifacts.apis.io/swathapi-com/security/swathapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swathapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swathapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://swathapi.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://swathapi.com/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://swathapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://swathapi.com/guide
- group: operate
  title: ''
  type: Support
  url: https://swathapi.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://swathapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://swathapi.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swathapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swathapi.com/
- group: commercial
  href: https://artifacts.apis.io/swathapi-com/terms/swathapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swathapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swathapi-com/eligibility/swathapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swathapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swathapi-com/ai-preferences/swathapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swathapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swathapi-com/data-license/swathapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swathapi-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://swathapi.com/openapi.json
  - status: 401
    url: https://swathapi.com/mcp
  - status: 200
    url: https://swathapi.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Swath API provides AI‑native storm intelligence by verifying hail and damaging wind events against NOAA radar and NWS storm reports. It offers a REST API that returns every affected property, enriched with parcel data, and can fire webhooks when storms cross a defined area. Free API keys are issued in seconds, and developers can explore the service via comprehensive documentation, a developer portal, and example guides.
finops:
- has_sources: true
  method: derived
  name: swathapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: swathapi-com-finops
  template: true
image: https://swathapi.com/icon-512.png
json_schemas:
- name: Monitor
  property_count: 8
  slug: swathapi-com-monitor
- name: Property
  property_count: 19
  slug: swathapi-com-property
- name: ReportQuote
  property_count: 6
  slug: swathapi-com-report-quote
- name: SignupResult
  property_count: 6
  slug: swathapi-com-signup-result
- name: StormSwath
  property_count: 11
  slug: swathapi-com-storm-swath
- name: SwathDetail
  property_count: 12
  slug: swathapi-com-swath-detail
- name: SwathReport
  property_count: 11
  slug: swathapi-com-swath-report
- name: Usage
  property_count: 5
  slug: swathapi-com-usage
jsonld:
- class_count: 14
  name: Swathapi Com Context
  property_count: 71
  slug: swathapi-com-context
layout: provider
modified: '2026-10-31'
name: swathapi-com
nav: Providers
network: true
overview: 'swathapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing API, Monitors API, Property API, and 4 more. Tagged areas include Company, Weather, Storm, Artificial Intelligence, and NOAA.


  The swathapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  swathapi-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 23 more developer resources.'
plans:
- name: swathapi-com Plans Pricing
  plan_count: 4
  slug: swathapi-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: swathapi-com Rate Limits
  slug: swathapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: swathapi-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: swathapi-com-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.02
  coverage:
    artifact_dirs: 43
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 59.8
    discoverability: 66.1
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swathapi-com/swathapi-com-2026-11-03T144143.png
security:
- kind: authentication
  name: swathapi-com Authentication
  slug: swathapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: swathapi-com Domain Security
  slug: swathapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: create-account
  slug: swathapi-com-create-account-skill
  url: https://artifacts.apis.io/swathapi-com/skills/swathapi-com-create-account-skill.md
- name: find-storms
  slug: swathapi-com-find-storms-skill
  url: https://artifacts.apis.io/swathapi-com/skills/swathapi-com-find-storms-skill.md
- name: get-swath-report
  slug: swathapi-com-get-swath-report-skill
  url: https://artifacts.apis.io/swathapi-com/skills/swathapi-com-get-swath-report-skill.md
- name: storms-at-point
  slug: swathapi-com-storms-at-point-skill
  url: https://artifacts.apis.io/swathapi-com/skills/swathapi-com-storms-at-point-skill.md
slug: swathapi-com
tags:
- Company
- Weather
- Storm
- Artificial Intelligence
- NOAA
website: https://swathapi.com/
---
