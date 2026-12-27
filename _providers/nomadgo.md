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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/nomadgo/hosts/nomadgo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nomadgo-hosts.yml
- group: other
  href: https://artifacts.apis.io/nomadgo/vendors/nomadgo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nomadgo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nomadgo.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nomadgo.co/privacy
- group: auth
  href: https://artifacts.apis.io/nomadgo/security/nomadgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomadgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nomadgo.co/
coverage:
  checked: '2026-12-17'
  detail: No public API endpoints were discoverable; attempts to fetch https://api.nomadgo.co/ returned no response.
  evidence:
  - status: 0
    url: https://api.nomadgo.co/
  reason: tenant-only
  state: none
created: '2026-12-17'
description: NomadGO provides a suite of mobile applications designed for expatriates, travelers, and anyone living abroad. Their offerings include dual‑clock tools, language‑aware weather forecasts, podcast creation from text, hostel booking assistance, and real‑time translation services. The company emphasizes tools that help users manage daily life across borders, from managing time zones to accessing local services, all under a unified brand focused on “life abroad.”
image: https://nomadgo.co/icon.png
layout: provider
modified: '2026-12-17'
name: NomadGo
nav: Providers
network: true
overview: NomadGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Application, Expats, Travelers, Weather, and Podcasts.
random_paper: 21
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NomadGo Domain Security
  slug: nomadgo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nomadgo
tags:
- Application
- Expats
- Travelers
- Weather
- Podcasts
- Hostel
website: https://nomadgo.co/
---
