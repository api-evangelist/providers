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
  - sandbox
  trial: false
  try_now: true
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
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 11
  name: BM Industrie Agentic Access
  operation_count: 208
  slug: bm-e-industrie-com-agentic-access
  summary_line: 208 operations · 115 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Unified payment gateway API for Mobile Money and cards — payments, quotes, charges, checkout, payouts, subscriptions, balance and coverage under /api/v1. No machine-readable contract is published; the
  name: BMI Pay API
  slug: bmi-pay-api
- description: REST API for location data — place autocomplete, geocoding, reverse geocoding, place details, nearby search, directions and distance matrix — with depth of coverage across Cameroon, Gabon and other Af
  name: BMI Maps API
  slug: bmi-maps-api
- description: AI identity verification API — document upload, face matching, OCR and liveness detection with verification session status. No machine-readable contract is published.
  name: BMI KYC API
  slug: bmi-kyc-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: The Alerts API from BM Industrie — 2 operation(s) for alerts.
  name: BM Industrie Alerts API
  slug: bm-e-industrie-com-alerts-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: The App API from BM Industrie — 122 operation(s) for app.
  name: BM Industrie App API
  slug: bm-e-industrie-com-app-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: 'Sign a *person* in from a mobile app. A different kind of caller from an API key: a key authenticates an account, a token authenticates one user inside it.'
  name: BM Industrie App sign-in API
  slug: bm-e-industrie-com-app-sign-in-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: Register and read the trackers in your account.
  name: BM Industrie Devices API
  slug: bm-e-industrie-com-devices-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: Live and historical position fixes.
  name: BM Industrie Positions API
  slug: bm-e-industrie-com-positions-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: 'The two calls a phone acting as a tracker makes. Neither is authenticated by an account — a driver has no login here. A pairing code buys a reporting identifier; the identifier is thereafter both the '
  name: BM Industrie Tracker API
  slug: bm-e-industrie-com-tracker-api
- baseURL: https://tracker.bm-e-industrie.com
  baseurl_source: declared
  description: The Zones API from BM Industrie — 1 operation(s) for zones.
  name: BM Industrie Zones API
  slug: bm-e-industrie-com-zones-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/bm-e-industrie-com/agentic-access/bm-e-industrie-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bm-e-industrie-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bm-e-industrie-com/rate-limits/bm-e-industrie-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bm-e-industrie-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bm-e-industrie-com/plans/bm-e-industrie-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bm-e-industrie-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/rules/bm-e-industrie-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bm-e-industrie-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/json-ld/bm-e-industrie-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bm-e-industrie-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/vocabulary/bm-e-industrie-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bm-e-industrie-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bm-e-industrie-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/data-model/bm-e-industrie-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bm-e-industrie-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/components/bm-e-industrie-com-components.yml
  title: ''
  type: Components
  url: components/bm-e-industrie-com-components.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/conventions/bm-e-industrie-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bm-e-industrie-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/conventions/bm-e-industrie-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bm-e-industrie-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/bm-e-industrie-com/sandbox/bm-e-industrie-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bm-e-industrie-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/lifecycle/bm-e-industrie-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bm-e-industrie-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/errors/bm-e-industrie-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bm-e-industrie-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bm-e-industrie-com/conformance/bm-e-industrie-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bm-e-industrie-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/bm-e-industrie-com/overlays/bm-e-industrie-com-track-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bm-e-industrie-com-track-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bm-e-industrie-com/llms/bm-e-industrie-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bm-e-industrie-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/bm-e-industrie-com/well-known/bm-e-industrie-com-tracker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bm-e-industrie-com-tracker-security.txt
- group: agent
  href: https://artifacts.apis.io/bm-e-industrie-com/well-known/bm-e-industrie-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bm-e-industrie-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bm-e-industrie-com/hosts/bm-e-industrie-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bm-e-industrie-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/bm-e-industrie-com/integrations/bm-e-industrie-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bm-e-industrie-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bm-e-industrie-com/vendors/bm-e-industrie-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bm-e-industrie-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/bm-e-industrie-com/packages/bm-e-industrie-com-packages.yml
  title: ''
  type: SDKs
  url: packages/bm-e-industrie-com-packages.yml
- group: build
  href: https://artifacts.apis.io/bm-e-industrie-com/packages/bm-e-industrie-com-packages.yml
  title: ''
  type: Packages
  url: packages/bm-e-industrie-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/bm-e-industrie-com/authentication/bm-e-industrie-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bm-e-industrie-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bm-e-industrie-com/security/bm-e-industrie-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bm-e-industrie-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bm-e-industrie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pay.bm-e-industrie.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://maps.bm-e-industrie.com/docs.php
- group: docs
  title: ''
  type: Documentation
  url: https://kyc.bm-e-industrie.com/docs.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tracker.bm-e-industrie.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tracker.bm-e-industrie.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://maps.bm-e-industrie.com/pricing.php
- group: commercial
  title: ''
  type: Pricing
  url: https://tracker.bm-e-industrie.com/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://maps.bm-e-industrie.com/playground.php
- group: operate
  title: ''
  type: Support
  url: https://tracker.bm-e-industrie.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tracker.bm-e-industrie.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracker.bm-e-industrie.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://tracker.bm-e-industrie.com/security
created: '2026-11-19'
description: 'BM Industrie (BM Industrie SARL, RCCM RC/DLBB/2022/B/201) is a technology group based in Douala, Cameroon, operating in Cameroon and Gabon. It builds and runs its own digital infrastructure exposed as APIs: BMI Pay (a unified payment gateway for Mobile Money and cards through one API), BMI Maps (worldwide places autocomplete, geocoding, directions and distance matrix APIs with a free tier), BMI KYC (AI identity verification: face matching, OCR, liveness detection) and BMI Track (GPS fleet tracking with an API reference). On top of this stack it runs consumer applications including INTRAV (ride hailing), BMI Mouv, BMI Events, BMI Market, Mistral Care and BMI VPN.'
image: https://bm-e-industrie.com/og.png
json_schemas:
- name: Alert
  property_count: 14
  slug: bm-e-industrie-com-alert
- name: CommandDispatch
  property_count: 20
  slug: bm-e-industrie-com-command-dispatch
- name: LineHealth
  property_count: 2
  slug: bm-e-industrie-com-line-health
- name: LineNetwork
  property_count: 2
  slug: bm-e-industrie-com-line-network
- name: SubscriptionEnvelope
  property_count: 1
  slug: bm-e-industrie-com-subscription-envelope
- name: TeamMember
  property_count: 10
  slug: bm-e-industrie-com-team-member
jsonld:
- class_count: 99
  name: Bm E Industrie Com Context
  property_count: 210
  slug: bm-e-industrie-com-context
layout: provider
modified: '2026-11-19'
name: BM Industrie
nav: Providers
network: true
overview: 'BM Industrie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alerts API, App API, App sign-in API, and 7 more. Tagged areas include Company, Payments, Mobile Money, Geocoding, and Maps.


  The BM Industrie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BM Industrie''s developer surface includes sandbox, authentication, documentation, API reference, pricing, support, and 33 more developer resources.'
plans:
- name: BM Industrie Plans Pricing
  plan_count: 4
  slug: bm-e-industrie-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: BM Industrie Rate Limits
  slug: bm-e-industrie-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: BM Industrie API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 11
  slug: bm-e-industrie-com-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 82.3
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - cameroon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BM Industrie Authentication
  slug: bm-e-industrie-com-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: BM Industrie Domain Security
  slug: bm-e-industrie-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bm-e-industrie-com-monitor-fleet
  slug: bm-e-industrie-com-monitor-fleet
  url: https://artifacts.apis.io/bm-e-industrie-com/skills/bm-e-industrie-com-monitor-fleet.md
- name: bm-e-industrie-com-register-and-locate-device
  slug: bm-e-industrie-com-register-and-locate-device
  url: https://artifacts.apis.io/bm-e-industrie-com/skills/bm-e-industrie-com-register-and-locate-device.md
- name: bm-e-industrie-com-triage-alerts
  slug: bm-e-industrie-com-triage-alerts
  url: https://artifacts.apis.io/bm-e-industrie-com/skills/bm-e-industrie-com-triage-alerts.md
slug: bm-e-industrie-com
tags:
- Company
- Payments
- Mobile Money
- Geocoding
- Maps
- Identity Verification
- KYC
- Fleet Tracking
- Africa
- Cameroon
website: https://bm-e-industrie.com/
---
