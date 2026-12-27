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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Now.gg cloud gaming platform
  name: Now.gg API
  slug: nowgg-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/now.gg/hosts/now.gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/now.gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/now.gg/vendors/now.gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/now.gg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://now.gg/terms-and-privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://now.gg/news/nowgg-launches-mobile-cloud-en.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.now.gg/get-ready/get-started
- group: company
  title: ''
  type: Blog
  url: https://now.gg/blog/tetris-unblocked-en.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.now.gg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.now.gg
- group: auth
  href: https://artifacts.apis.io/now.gg/security/now.gg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/now.gg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/now.gg/security/now.gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/now.gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://now.gg
coverage:
  checked: '2026-12-17'
  detail: Docs are served as JavaScript-rendered pages with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.now.gg/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Now.gg is a cloud gaming platform that lets users play a wide variety of online games instantly in a web browser or on mobile devices, without downloads or installations. It offers a curated catalog of popular titles across genres, supports multiplayer sessions, and provides a secure environment for players of all ages. The service targets casual gamers, schools, and developers looking to embed gaming experiences, emphasizing accessibility, low latency streaming, and cross‑platform compatibility.
image: https://cdn.now.gg/apps-content/img/website/now.gg-og-dark.jpg
layout: provider
modified: '2026-12-17'
name: Now.gg
nav: Providers
network: true
overview: 'Now.gg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Cloud, Platform, Multiplayer, and Browser.


  Now.gg''s developer surface includes getting-started guide, engineering blog, documentation, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Now.gg Domain Security
  slug: now.gg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Now.gg Vulnerability Disclosure
  slug: now.gg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: now.gg
tags:
- Gaming
- Cloud
- Platform
- Multiplayer
- Browser
website: https://now.gg
---
