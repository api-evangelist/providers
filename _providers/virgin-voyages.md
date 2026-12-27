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
  href: https://artifacts.apis.io/virgin-voyages/hosts/virgin-voyages-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virgin-voyages-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virginvoyages.com:443/privacy-policy
- group: auth
  href: https://artifacts.apis.io/virgin-voyages/security/virgin-voyages-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virgin-voyages-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virginvoyages.com:443
coverage:
  checked: '2026-12-15'
  detail: Unable to locate any machine‑readable API specification on the provider's API host.
  evidence:
  - status: 0
    url: https://api.virginvoyages.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Virgin Voyages operates an adults‑only cruise line that offers voyages on its four lady ships to destinations in the Caribbean, Europe, North America, Alaska, the Mexican Riviera and transatlantic routes. The company provides onboard accommodations, cabins and suites, dining venues, bars, entertainment, fitness and spa services, as well as cruise financing and group or corporate cruise options. It markets its cruises directly to adult travelers seeking holiday experiences on its yacht‑inspired fleet.
image: https://virginvoyages.imgix.net/dam/jcr:f9d168a9-bf0e-4370-9e95-597cac547de9/IMG-SHP-scarlet-lady-exterior-v1-FIL_CF003181_Edited_V3-1080x1080.jpg
layout: provider
modified: '2026-12-14'
name: Virgin Voyages
nav: Providers
network: true
overview: Virgin Voyages is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cruises, Adults‑only, Travel, Destination travel, and Onboard amenities.
random_paper: 26
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Virgin Voyages Domain Security
  slug: virgin-voyages-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: virgin-voyages
tags:
- Cruises
- Adults‑only
- Travel
- Destination travel
- Onboard amenities
- Group Travel
- Cruise financing
website: https://virginvoyages.com:443
---
