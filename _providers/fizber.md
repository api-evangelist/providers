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
  href: https://artifacts.apis.io/fizber/hosts/fizber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fizber-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.fizber.com/
- group: auth
  href: https://artifacts.apis.io/fizber/security/fizber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fizber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fizber.com/
coverage:
  checked: '2026-10-28'
  detail: Fizber.com provides a real‑estate marketplace with no public API or developer documentation.
  evidence:
  - status: 200
    url: https://dev.fizber.com/
  reason: not-a-software-company
  state: none
created: '2026-10-28'
description: Fizber.com operates a free, for‑sale‑by‑owner (FSBO) real‑estate platform that enables homeowners to list their properties directly online, reach a wide audience, and avoid traditional real‑estate commissions. The site offers tools for creating listings, marketing homes, and managing inquiries, positioning itself as a cutting‑edge marketplace for DIY home sellers.
image: http://www.fizber.com/images/about.png
layout: provider
modified: '2026-10-28'
name: Fizber.com
nav: Providers
network: true
overview: 'Fizber.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, FSBO, Marketplace, Free Listings, and Housing.


  Fizber.com''s developer surface includes documentation and 3 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fizber/fizber-2026-11-03T132310.png
security:
- kind: domain-security
  name: Fizber.com Domain Security
  slug: fizber-domain-security
  summary_line: TLSv1.2
slug: fizber
tags:
- Real Estate
- FSBO
- Marketplace
- Free Listings
- Housing
website: https://fizber.com/
---
