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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented at the Windshield Weather developer docs, providing route‑weather data.
  name: Windshield Weather API
  slug: windshield-weather-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/windshieldweather-com/changelog/windshieldweather-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/windshieldweather-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://windshieldweather.com/privacy
- group: auth
  href: https://artifacts.apis.io/windshieldweather-com/well-known/windshieldweather-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windshieldweather-com-security.txt
- group: agent
  href: https://artifacts.apis.io/windshieldweather-com/well-known/windshieldweather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/windshieldweather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/windshieldweather-com/hosts/windshieldweather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/windshieldweather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/windshieldweather-com/vendors/windshieldweather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/windshieldweather-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://windshieldweather.com/sign-in
- group: auth
  href: https://artifacts.apis.io/windshieldweather-com/security/windshieldweather-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/windshieldweather-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/windshieldweather-com/security/windshieldweather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windshieldweather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://windshieldweather.com/
- group: docs
  title: ''
  type: Documentation
  url: https://windshieldweather.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://windshieldweather.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://windshieldweather.com/beta
- group: operate
  title: ''
  type: Support
  url: https://windshieldweather.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://windshieldweather.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://windshieldweather.com/privacy
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://windshieldweather.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Windshield Weather provides a route‑weather service that forecasts conditions along your planned drive, delivering hour‑by‑hour forecasts for each road segment. Users can plan trips, see real‑time severity alerts, and receive spoken briefings before departure. The platform supports iOS, Android, macOS, and web, offering a public beta with no ads or data selling. It is operated by Chirp Software, Inc., focusing on safety and convenience for road travelers.
image: https://windshieldweather.com/assets/og-image-DOpr7SDD.png
layout: provider
modified: '2026-11-28'
name: Windshield Weather
nav: Providers
network: true
overview: 'Windshield Weather is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Route Planning, Mobile App, Forecasting, and Safety.


  Windshield Weather''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 21.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Windshield Weather Domain Security
  slug: windshieldweather-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Windshield Weather Vulnerability Disclosure
  slug: windshieldweather-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: windshieldweather-com
tags:
- Weather
- Route Planning
- Mobile App
- Forecasting
- Safety
website: https://windshieldweather.com/
---
