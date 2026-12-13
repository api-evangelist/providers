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
    agent_skills: false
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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Ultrahuman Agentic Access
  operation_count: 5
  slug: ultrahuman-agentic-access
  summary_line: 5 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: UltraSignal is Ultrahuman's wearable developer platform for building custom algorithms on raw Ring AIR sensor streams - photoplethysmography (PPG), temperature, and accelerometer data. Access is appli
  name: UltraSignal Sensor Platform API
  slug: ultrahuman-ultrasignal-api
- baseURL: https://partner.ultrahuman.com
  baseurl_source: declared
  description: Ring and CGM daily metrics for consented users.
  name: Ultrahuman Metrics API
  phrasing_intents:
  - id: getUserMetrics
    intent: Get a user's daily health metrics
    question: How do I get a user's daily Ring or CGM metrics?
  phrasing_ops: 1
  slug: ultrahuman-metrics-api
- baseURL: https://partner.ultrahuman.com
  baseurl_source: declared
  description: Basic authorized-user profile information.
  name: Ultrahuman User API
  phrasing_intents:
  - id: getUserInfo
    intent: Get the user's basic profile
    question: What user ID and time zone does the authorized user have?
  phrasing_ops: 1
  slug: ultrahuman-user-api
- baseURL: https://partner.ultrahuman.com
  baseurl_source: declared
  description: OAuth 2.0 authorization, token exchange, and revocation.
  name: Ultrahuman O Auth API
  phrasing_intents:
  - id: authorize
    intent: Start OAuth consent for Ring and CGM data
    question: How do I get a partner access token for a Ring user's health data?
  - id: token
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  - id: revoke
    intent: Revoke an access or refresh token
    question: How do I revoke a partner access token?
  phrasing_ops: 3
  slug: ultrahuman-oauth-api
artifact_total: 17
collections:
- collection_type: open
  name: Ultrahuman Partner (UltraSignal) Metrics API
  slug: open-ultrahuman-metrics-api
- collection_type: open
  name: Ultrahuman Partner (UltraSignal) Metrics OAuth API
  slug: open-ultrahuman-oauth-api
- collection_type: open
  name: Ultrahuman Partner (UltraSignal) Metrics User API
  slug: open-ultrahuman-user-api
common:
- group: other
  href: https://artifacts.apis.io/ultrahuman/capabilities/ultrahuman-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ultrahuman-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ultrahuman/agentic-access/ultrahuman-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ultrahuman-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ultrahuman/security/ultrahuman-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ultrahuman-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ultrahuman/security/ultrahuman-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ultrahuman-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ultrahuman/security/ultrahuman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultrahuman-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ultrahuman/authentication/ultrahuman-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultrahuman-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ultrahuman.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ultrahuman
- group: docs
  title: ''
  type: Documentation
  url: https://vision.ultrahuman.com/developer-docs
- group: start
  title: ''
  type: SignUp
  url: https://partnerships.ultrahuman.com/
- group: commercial
  href: https://artifacts.apis.io/ultrahuman/plans/ultrahuman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultrahuman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ultrahuman/rate-limits/ultrahuman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ultrahuman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ultrahuman/finops/ultrahuman-finops.yml
  title: ''
  type: FinOps
  url: finops/ultrahuman-finops.yml
- group: other
  href: https://artifacts.apis.io/ultrahuman/compliance/ultrahuman-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ultrahuman-compliance.yml
created: '2026-07-03'
description: Ultrahuman makes the Ring AIR and Ring Pro smart rings and the M1 continuous glucose monitor (CGM), a subscription-free metabolic-health wearable ecosystem. Its Partner (UltraSignal) API lets approved partners read user-consented health metrics - sleep, HRV, resting heart rate, skin temperature, SpO2, movement/recovery indexes, VO2 max, and (with the M1 patch) continuous glucose - over an OAuth 2.0-secured REST API. A separate UltraSignal developer program offers raw sensor streams (PPG, temperature, accelerometer) from the Ring AIR via a loaned developer kit. API access is not self-serve - partners apply and are onboarded with client credentials; end users authorize data sharing from the Ultrahuman app.
finops:
- has_sources: true
  method: generated
  name: Ultrahuman Finops
  primary_unit: ''
  service_category: Health and Wearables
  slug: ultrahuman-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ultrahuman.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.ultrahuman.com over HTTP.
  name: Ultrahuman MCP Server
  slug: ultrahuman
modified: '2026-07-03'
name: Ultrahuman
nav: Providers
network: true
overview: 'Ultrahuman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Metrics API, User API, O Auth API, and 1 more. Tagged areas include Wearables, Smart Ring, Health, Metabolic Health, and Sleep.


  The Ultrahuman catalog on APIs.io includes 1 Spectral governance ruleset.


  Ultrahuman''s developer surface includes authentication, documentation, signup flow, and 11 more developer resources.'
plans:
- name: Ultrahuman Plans Pricing
  plan_count: 4
  slug: ultrahuman-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Ultrahuman Rate Limits
  slug: ultrahuman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ultrahuman API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: ultrahuman-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 12.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 22.3
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 29.1
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ultrahuman/ultrahuman-2026-09-02T164801.png
security:
- kind: authentication
  name: Ultrahuman Authentication
  slug: ultrahuman-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ultrahuman Domain Security
  slug: ultrahuman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ultrahuman Vulnerability Disclosure
  slug: ultrahuman-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ultrahuman Trust Center
  slug: ultrahuman-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: ultrahuman
tags:
- Wearables
- Smart Ring
- Health
- Metabolic Health
- Sleep
- HRV
- Recovery
- CGM
- Glucose
- Digital Health
website: https://www.ultrahuman.com
---
