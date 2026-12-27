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
api_count: 1
apis:
- description: Reference documentation for NOX Corporation APIs
  name: NOX API
  slug: nox-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/noxglobal/hosts/noxglobal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noxglobal-hosts.yml
- group: operate
  title: ''
  type: Support
  url: http://noxglobal.com/eng/w/page/support/support_cc.php
- group: company
  title: ''
  type: Newsroom
  url: http://noxglobal.com/eng/w/page/news/news_list.php
- group: docs
  title: ''
  type: APIReference
  url: http://noxglobal.com/eng/w/page/reference/refer_main.php
- group: auth
  href: https://artifacts.apis.io/noxglobal/security/noxglobal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noxglobal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noxglobal.com
coverage:
  checked: '2026-12-14'
  detail: Reference page renders via JavaScript and provides no machine‑readable OpenAPI spec
  evidence:
  - status: 200
    url: http://noxglobal.com/eng/w/page/reference/refer_main.php
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: 'Noxglobal is a company surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight) and added to the network as a stub for full-pipeline profiling.'
image: http://noxglobal.com/eng/w/@resources/images/og-image-en.jpg
layout: provider
modified: '2026-12-14'
name: NOX Corporation
nav: Providers
network: true
overview: 'NOX Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flooring, LVT, Sustainable Flooring, and Acoustic Flooring.


  NOX Corporation''s developer surface includes support, API reference, and 4 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NOX Corporation Domain Security
  slug: noxglobal-domain-security
  summary_line: TLSv1.2 · DMARC
slug: noxglobal
tags:
- Flooring
- LVT
- Sustainable Flooring
- Acoustic Flooring
website: https://noxglobal.com
---
