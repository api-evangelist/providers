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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getdomus-app/well-known/getdomus-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdomus-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdomus-app/hosts/getdomus-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdomus-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdomus-app/vendors/getdomus-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdomus-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.getdomus.app/login
- group: auth
  href: https://artifacts.apis.io/getdomus-app/security/getdomus-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdomus-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdomus.app/
coverage:
  checked: '2026-11-09'
  detail: API endpoint https://api.getdomus.app/mcp returns 401 Unauthorized, indicating the API is gated behind authentication.
  evidence:
  - status: 401
    url: https://api.getdomus.app/mcp
  reason: auth-required
  state: gated
created: '2026-11-09'
description: Domus provides an AI‑powered home management platform that schedules maintenance, tracks repairs from bid to receipt, catches renewals before they lapse, and automatically reads, files and organizes every home document. The service is completely free, with no credit‑card required, and offers mobile apps for iOS and Android.
image: https://getdomus.app/og.png
layout: provider
modified: '2026-11-09'
name: Domus
nav: Providers
network: true
overview: Domus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Homes, Automation, Artificial Intelligence, Free, and Management.
random_paper: 38
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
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
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getdomus-app/getdomus-app-2026-12-08T212036.png
security:
- kind: domain-security
  name: Domus Domain Security
  slug: getdomus-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getdomus-app
tags:
- Homes
- Automation
- Artificial Intelligence
- Free
- Management
website: https://getdomus.app/
---
