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
  href: https://artifacts.apis.io/tagsafe/hosts/tagsafe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tagsafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/tagsafe/vendors/tagsafe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tagsafe-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tagsafe/security/tagsafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagsafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tagsafe.io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/swishjam/tagsafe
coverage:
  checked: '2026-12-24'
  detail: www.tagsafe.io still serves a static 2023 page on a TLS certificate that expired 2025-10-02, while its 'Try Hosted Version' link (app.tagsafe.io) and cdn.tagsafe.io no longer resolve in DNS, and the open-source repo github.com/swishjam/tagsafe exposes only HTML app routes and has not been pushed since March 2023.
  evidence:
  - status: 200
    url: https://www.tagsafe.io/
  - status: 0
    url: https://app.tagsafe.io/registrations/new
  - status: 404
    url: https://www.tagsafe.io/llms.txt
  - status: 200
    url: https://github.com/swishjam/tagsafe
  reason: defunct
  state: none
created: '2026-12-23'
description: Tagsafe was a Y Combinator-backed open-source third-party tag manager that captured a site's external JavaScript (analytics, marketing and advertising tags), re-hosted it from a single CDN, detected releases of the upstream code with line-by-line version diffs, and let teams decide when a changed tag went live. It offered a hosted version and a self-hostable Ruby on Rails app published on GitHub under the Swishjam organization. It never published a public API; the hosted app and CDN hosts no longer resolve and the website's TLS certificate expired in October 2025, so the product appears defunct.
layout: provider
modified: '2026-12-24'
name: Tagsafe
nav: Providers
network: true
overview: Tagsafe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tag Management, Third-Party JavaScript, Web Performance, and Open Source.
random_paper: 11
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tagsafe Domain Security
  slug: tagsafe-domain-security
  summary_line: DNSSEC
slug: tagsafe
tags:
- Company
- Tag Management
- Third-Party JavaScript
- Web Performance
- Open Source
- CDN
- Security
website: https://www.tagsafe.io
---
