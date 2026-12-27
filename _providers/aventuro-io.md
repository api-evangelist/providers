---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/aventuro-io/hosts/aventuro-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aventuro-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aventuro-io/security/aventuro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aventuro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aventuro.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aventuro.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aventuro.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://aventuro.io/support
coverage:
  checked: '2026-11-02'
  detail: Public website provides human‑readable information but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://aventuro.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Aventuro provides an interactive map of curated places to help travelers plan trips city by city. Users can filter locations by kid‑friendliness, wheelchair accessibility, dog‑friendliness, free entry, parking, and more. They can save favorite spots, organize them by day, and create personalized itineraries. Founded to simplify travel discovery, Aventuro aggregates thousands of points of interest, offering powerful filters for families, accessibility, and pet owners, and enables sharing of itineraries.
image: https://aventuro.io/favicon.ico
layout: provider
modified: '2026-11-02'
name: Aventuro
nav: Providers
network: true
overview: 'Aventuro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Mapping, Trip Planning, Accessibility, and Family Friendly.


  Aventuro''s developer surface includes support and 5 more developer resources.'
plans:
- name: Aventuro Plans Pricing
  plan_count: 0
  slug: aventuro-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Aventuro Rate Limits
  slug: aventuro-io-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aventuro-io/aventuro-io-2026-12-08T193453.png
security:
- kind: authentication
  name: Aventuro Authentication
  slug: aventuro-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aventuro Domain Security
  slug: aventuro-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aventuro-io
tags:
- Travel
- Mapping
- Trip Planning
- Accessibility
- Family Friendly
website: https://aventuro.io/
---
