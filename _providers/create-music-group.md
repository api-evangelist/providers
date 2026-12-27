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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://createmusicgroup.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://createmusicgroup.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CreateMusicGroup
- group: other
  href: https://artifacts.apis.io/create-music-group/hosts/create-music-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/create-music-group-hosts.yml
- group: auth
  href: https://artifacts.apis.io/create-music-group/security/create-music-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/create-music-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://createmusicgroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.create.tv
coverage:
  checked: '2026-12-18'
  detail: Company website provides information but no machine‑readable API specification was discovered.
  evidence:
  - status: 200
    url: https://createmusicgroup.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Create Music Group is a platform that helps artists, labels, and music businesses grow with real capital, technology, data, marketing, and operational support. It offers an all‑in‑one solution combining distribution, rights management, accounting, and real‑time insights, serving over 10,000 clients across 100+ countries. The company partners with creators and leaders to scale independent labels, providing funding, tools, and expertise to expand catalogs and audiences.
image: https://createmusicgroup.com/preview-images/landing-page.jpg
layout: provider
modified: '2026-10-11'
name: Create Music Group
nav: Providers
network: true
overview: Create Music Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Fintech, Platform, and Investment.
random_paper: 20
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Create Music Group Domain Security
  slug: create-music-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: create-music-group
tags:
- Company
- Music
- Fintech
- Platform
- Investment
website: https://createmusicgroup.com
---
