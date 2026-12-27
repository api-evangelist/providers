---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/pagelet-host/well-known/pagelet-host-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagelet-host-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagelet-host/hosts/pagelet-host-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagelet-host-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagelet-host/vendors/pagelet-host-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagelet-host-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pagelet.host/login
- group: docs
  title: ''
  type: Documentation
  url: https://doc.pagelet.host/
- group: auth
  href: https://artifacts.apis.io/pagelet-host/security/pagelet-host-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagelet-host-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagelet.host/
- group: company
  title: ''
  type: Blog
  url: https://pagelet.host/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagelet.host/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagelet.host/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://pagelet.host/mcp
  - status: 200
    url: https://pagelet.host/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Pagelet provides free HTML hosting and AI‑powered publishing tools. Users can drag‑and‑drop files, upload folders, ZIPs or PDFs, or paste generated HTML directly to create a live website at a pagelet.host address. The service offers a guest publishing mode with no account required, as well as a Pro plan for custom domains, larger file limits, and form handling. Pagelet emphasizes safety with phishing and malware checks, and integrates with AI assistants like Claude and ChatGPT for content creation. It aims to simplify web publishing for developers, creators, and businesses seeking quick, secure, and scalable static site hosting.
image: https://pagelet.host/social/home.png
layout: provider
modified: '2026-11-20'
name: Pagelet
nav: Providers
network: true
overview: 'Pagelet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, HTML, Artificial Intelligence, and Free.


  Pagelet''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pagelet Domain Security
  slug: pagelet-host-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pagelet-host
tags:
- Company
- Hosting
- HTML
- Artificial Intelligence
- Free
- Static Sites
website: https://pagelet.host/
---
