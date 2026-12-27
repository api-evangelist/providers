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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ovation-tv/hosts/ovation-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ovation-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/ovation-tv/vendors/ovation-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ovation-tv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ovationtv.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ovationtv.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ovation-tv/security/ovation-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovation-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ovationtv.com
coverage:
  checked: '2026-12-17'
  detail: Ovation TV provides a streaming TV service and does not expose a software API.
  evidence:
  - status: 200
    url: https://ovationtv.com/api
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Ovation TV is a premium television network offering a curated selection of dramas, documentaries, and classic films. The service focuses on high‑quality storytelling, featuring both original productions and acclaimed titles from around the world. Ovation TV provides viewers with a sophisticated lineup that includes award‑winning series, in‑depth documentaries, and timeless cinematic works, catering to audiences seeking enriching and entertaining content. The platform is accessible via various streaming devices and aims to deliver a refined viewing experience for discerning audiences.
image: https://www.ovationtv.com/app/uploads/2025/04/ovation-tv-channel-og.jpg
layout: provider
modified: '2026-12-17'
name: Ovation TV
nav: Providers
network: true
overview: Ovation TV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Television, Streaming, Drama, Documentary, and Film.
random_paper: 7
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 7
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
  previous_composite: 7.4
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Ovation TV Domain Security
  slug: ovation-tv-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ovation-tv
tags:
- Television
- Streaming
- Drama
- Documentary
- Film
website: https://ovationtv.com
---
