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
- group: company
  title: ''
  type: Blog
  url: https://www.mercurial-scm.org/news
- group: operate
  href: https://artifacts.apis.io/mercurial/changelog/mercurial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mercurial-changelog.yml
- group: build
  href: https://artifacts.apis.io/mercurial/packages/mercurial-packages.yml
  title: ''
  type: SDKs
  url: packages/mercurial-packages.yml
- group: build
  href: https://artifacts.apis.io/mercurial/packages/mercurial-packages.yml
  title: ''
  type: Packages
  url: packages/mercurial-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.mercurial-scm.org/help/topics.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercurial-scm
- group: auth
  href: https://artifacts.apis.io/mercurial/security/mercurial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercurial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mercurial-scm.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mercurial-scm.org/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mercurial-scm.org/guide
coverage:
  checked: 2026-09-22
  detail: The Mercurial website provides HTML documentation but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.mercurial-scm.org/guide
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-22'
description: Mercurial is a free, distributed source control management tool. It efficiently handles projects of any size, offering fast, intuitive commands and extensibility through extensions. Written primarily in Python with parts in C and Rust, Mercurial runs on all major platforms and is open‑source under GPL‑2.0 or later.
layout: provider
modified: '2026-10-06'
name: Mercurial
nav: Providers
network: true
overview: 'Mercurial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Version Control, Open Source, Distributed, and Cross-Platform.


  Mercurial''s developer surface includes engineering blog, changelog, support, documentation, getting-started guide, and 5 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 19.0
  previous_composite: 11.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/mercurial/mercurial-2026-10-11T111014.png
security:
- kind: domain-security
  name: Mercurial Domain Security
  slug: mercurial-domain-security
  summary_line: no transport/DNS hardening detected
slug: mercurial
tags:
- Company
- Version Control
- Open Source
- Distributed
- Cross-Platform
website: https://www.mercurial-scm.org/
---
