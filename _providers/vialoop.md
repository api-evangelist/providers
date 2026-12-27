---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ViaLoop provides smart vehicle tracking and monitoring solutions via its OBD device and companion app.
  name: ViaLoop API
  slug: vialoop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vialoop/llms/vialoop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vialoop-llms.txt
- group: other
  href: https://artifacts.apis.io/vialoop/hosts/vialoop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vialoop-hosts.yml
- group: other
  href: https://artifacts.apis.io/vialoop/vendors/vialoop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vialoop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vialoop/security/vialoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vialoop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vialoop.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vialoop.in/
- group: docs
  title: ''
  type: Documentation
  url: https://vialoop.in/
- group: docs
  title: ''
  type: APIReference
  url: https://vialoop.in/
- group: start
  title: ''
  type: GettingStarted
  url: https://vialoop.in/fleet/
- group: company
  title: ''
  type: Blog
  url: https://vialoop.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vialoop.in/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vialoop.in/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vialoop.in
- group: commercial
  href: https://artifacts.apis.io/vialoop/terms/vialoop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vialoop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vialoop/privacy/vialoop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vialoop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vialoop/eligibility/vialoop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vialoop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vialoop/ai-preferences/vialoop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vialoop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vialoop/data-license/vialoop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vialoop-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host (api.vialoop.in) despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.vialoop.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: ViaLoop provides smart vehicle tracking and monitoring solutions through a pocket-sized OBD device and companion app. It offers real-time location, fuel intelligence, vehicle health monitoring, and safety alerts for individual drivers and fleet operators. The platform supports plug‑and‑play setup, live tracking, and analytics to improve fuel efficiency and fleet management.
image: https://vialoop.in/opengraph-image?3c5c61a79832df2c
layout: provider
modified: '2026-10-19'
name: ViaLoop
nav: Providers
network: true
overview: 'ViaLoop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Vehicle Tracking, OBD Device, Fuel Monitoring, Driver Safety, and Car Sharing.


  ViaLoop''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vialoop/vialoop-2026-11-03T145803.png
security:
- kind: domain-security
  name: ViaLoop Domain Security
  slug: vialoop-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vialoop
tags:
- Vehicle Tracking
- OBD Device
- Fuel Monitoring
- Driver Safety
- Car Sharing
- Multi‑vehicle
- GPS Tracking
website: https://vialoop.in/
---
