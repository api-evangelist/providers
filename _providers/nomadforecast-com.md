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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Family travel planning API providing endpoints for trip planning, visa tracking, climate data, and AI assistance.
  name: Nomad Forecast API
  slug: nomad-forecast-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nomadforecast-com/llms/nomadforecast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomadforecast-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nomadforecast-com/well-known/nomadforecast-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nomadforecast-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nomadforecast-com/hosts/nomadforecast-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomadforecast-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomadforecast-com/vendors/nomadforecast-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomadforecast-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nomadforecast.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://nomadforecast.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://nomadforecast.com/changelog
- group: auth
  href: https://artifacts.apis.io/nomadforecast-com/security/nomadforecast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomadforecast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomadforecast.com/
- group: docs
  title: ''
  type: APIReference
  url: https://nomadforecast.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://nomadforecast.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomadforecast.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomadforecast.com/legal/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract was found on the provider's domain.
  evidence:
  - status: 404
    url: https://nomadforecast.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nomad Forecast is a family‑focused travel planning platform that helps families coordinate trips, manage visas, budgets, and weather considerations. It offers AI‑assisted itinerary suggestions, real‑time climate data, and secure private sharing without social feeds. The service is web‑based, mobile‑first, and emphasizes privacy, with no data selling or advertising.
image: https://nomadforecast.com/logo/app-icon-512.png
layout: provider
modified: '2026-11-19'
name: Nomad Forecast
nav: Providers
network: true
overview: 'Nomad Forecast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Family, Travel, Planning, Artificial Intelligence, and Privacy.


  Nomad Forecast''s developer surface includes documentation, changelog, API reference, pricing, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nomad Forecast Domain Security
  slug: nomadforecast-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomadforecast-com
tags:
- Family
- Travel
- Planning
- Artificial Intelligence
- Privacy
website: https://nomadforecast.com/
---
