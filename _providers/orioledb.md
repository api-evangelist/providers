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
- group: operate
  href: https://artifacts.apis.io/orioledb/changelog/orioledb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orioledb-changelog.yml
- group: other
  href: https://artifacts.apis.io/orioledb/hosts/orioledb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orioledb-hosts.yml
- group: other
  href: https://artifacts.apis.io/orioledb/vendors/orioledb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orioledb-vendors.yml
- group: build
  href: https://artifacts.apis.io/orioledb/packages/orioledb-packages.yml
  title: ''
  type: SDKs
  url: packages/orioledb-packages.yml
- group: build
  href: https://artifacts.apis.io/orioledb/packages/orioledb-packages.yml
  title: ''
  type: Packages
  url: packages/orioledb-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://orioledb.com/blog/tags/release-notes
- group: auth
  href: https://artifacts.apis.io/orioledb/security/orioledb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orioledb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orioledb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.orioledb.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.orioledb.com/docs/usage/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.orioledb.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orioledb
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.orioledb.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: 'OrioleDB is an open-source PostgreSQL extension and storage engine (Apache/PostgreSQL-licensed, github.com/orioledb) that combines the advantages of on-disk and in-memory engines: a copy-on-write, undo-log based table access method with row-level WAL, lock-less page reads and decoupled S3 storage. It is consumed as SQL inside PostgreSQL and shipped as source releases and a Docker image; it publishes no HTTP API.'
image: https://orioledb.com/img/logo-vertical.png
layout: provider
modified: '2026-10-13'
name: OrioleDB
nav: Providers
network: true
overview: 'OrioleDB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, PostgreSQL, Storage Engines, and Open Source.


  OrioleDB''s developer surface includes changelog, documentation, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 13.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orioledb/orioledb-2026-11-03T140728.png
security:
- kind: domain-security
  name: OrioleDB Domain Security
  slug: orioledb-domain-security
  summary_line: TLSv1.3
slug: orioledb
tags:
- Company
- Database
- PostgreSQL
- Storage Engines
- Open Source
- Extensions
website: https://www.orioledb.com
---
