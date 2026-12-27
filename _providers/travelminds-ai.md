---
access_model:
  confidence: high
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
  - rate-limits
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
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 6
  name: TravelMindsAI Agentic Access
  operation_count: 106
  slug: travelminds-ai-agentic-access
  summary_line: 106 operations · 30 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: Account, API keys, usage. Session-authenticated.
  name: TravelMindsAI Account API
  slug: travelminds-ai-account-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: The agent API from TravelMindsAI — 3 operation(s) for agent.
  name: TravelMindsAI Agent API
  slug: travelminds-ai-agent-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: Signup, login, email verification, refresh.
  name: TravelMindsAI Auth API
  slug: travelminds-ai-auth-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: Hosted checkout via Paddle or Razorpay.
  name: TravelMindsAI Billing API
  slug: travelminds-ai-billing-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: The dataset itself. API-key-authenticated.
  name: TravelMindsAI Data API
  slug: travelminds-ai-data-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: The freshness API from TravelMindsAI — 1 operation(s) for freshness.
  name: TravelMindsAI Freshness API
  slug: travelminds-ai-freshness-api
- baseURL: https://api.travelminds.ai
  baseurl_source: declared
  description: No authentication required.
  name: TravelMindsAI Public API
  slug: travelminds-ai-public-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/travelminds-ai/capabilities/travelminds-ai-capability-edges.yml
  title: TravelMindsAI Business Capability Map
  type: CapabilityMap
  url: capabilities/travelminds-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/travelminds-ai/agentic-access/travelminds-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travelminds-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/travelminds-ai/rate-limits/travelminds-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travelminds-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travelminds-ai/plans/travelminds-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travelminds-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/travelminds-ai/rules/travelminds-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/travelminds-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/travelminds-ai/json-ld/travelminds-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travelminds-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/travelminds-ai/vocabulary/travelminds-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travelminds-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/travelminds-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/travelminds-ai/data-model/travelminds-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travelminds-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/travelminds-ai/errors/travelminds-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/travelminds-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/travelminds-ai/conformance/travelminds-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travelminds-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/travelminds-ai/well-known/travelminds-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/travelminds-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/travelminds-ai/well-known/travelminds-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/travelminds-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/travelminds-ai/hosts/travelminds-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travelminds-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/travelminds-ai/vendors/travelminds-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travelminds-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://travelminds.ai/security
- group: start
  title: ''
  type: Login
  url: https://travelminds.ai/app/login
- group: auth
  href: https://artifacts.apis.io/travelminds-ai/authentication/travelminds-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travelminds-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/travelminds-ai/security/travelminds-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/travelminds-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/travelminds-ai/security/travelminds-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelminds-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelminds.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://travelminds.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://travelminds.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://travelminds.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://travelminds.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelminds.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelminds.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://travelminds.ai/status/runbook
created: '2026-11-26'
description: TravelMindsAI provides a comprehensive travel data API delivering cities, places, hotels, restaurants, and visa rules as structured JSON. The service offers free trial access with 5,000 data calls, no credit card required, and tiered paid plans for higher volume. Data is licensed with clear attribution requirements, supporting developers, OTAs, DMO, and enterprise customers. The platform includes tools for coverage, pricing, documentation, and a blog, emphasizing grounded, license‑tagged travel information.
image: https://travelminds.ai/og-image-default.png
json_schemas:
- name: CircuitOut
  property_count: 12
  slug: travelminds-ai-circuit-out
- name: CityOut
  property_count: 13
  slug: travelminds-ai-city-out
- name: HeritageMonumentOut
  property_count: 14
  slug: travelminds-ai-heritage-monument-out
- name: POIOut
  property_count: 15
  slug: travelminds-ai-poiout
- name: ScoreOut
  property_count: 19
  slug: travelminds-ai-score-out
- name: UNESCOOut
  property_count: 14
  slug: travelminds-ai-unescoout
jsonld:
- class_count: 47
  name: Travelminds Ai Context
  property_count: 186
  slug: travelminds-ai-context
layout: provider
modified: '2026-11-26'
name: TravelMindsAI
nav: Providers
network: true
overview: 'TravelMindsAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Agent API, Auth API, and 4 more. Tagged areas include Travel, Data, JSON, and Travel Data.


  The TravelMindsAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TravelMindsAI''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: TravelMindsAI Plans Pricing
  plan_count: 5
  slug: travelminds-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 9
  name: TravelMindsAI Rate Limits
  slug: travelminds-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TravelMindsAI API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 5
  slug: travelminds-ai-rules
score:
  band: developing
  composite: 54.0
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
    base: 52.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 32.0
    discoverability: 67.9
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TravelMindsAI Authentication
  slug: travelminds-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TravelMindsAI Domain Security
  slug: travelminds-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TravelMindsAI Vulnerability Disclosure
  slug: travelminds-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: travelminds-ai-manage-api-keys
  slug: travelminds-ai-manage-api-keys
  url: https://artifacts.apis.io/travelminds-ai/skills/travelminds-ai-manage-api-keys.md
- name: travelminds-ai-newsletter-subscription
  slug: travelminds-ai-newsletter-subscription
  url: https://artifacts.apis.io/travelminds-ai/skills/travelminds-ai-newsletter-subscription.md
- name: travelminds-ai-plan-trip
  slug: travelminds-ai-plan-trip
  url: https://artifacts.apis.io/travelminds-ai/skills/travelminds-ai-plan-trip.md
- name: travelminds-ai-user-registration
  slug: travelminds-ai-user-registration
  url: https://artifacts.apis.io/travelminds-ai/skills/travelminds-ai-user-registration.md
slug: travelminds-ai
tags:
- Travel
- Data
- JSON
- Travel Data
website: https://travelminds.ai/
---
