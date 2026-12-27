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
- description: ReQL (RethinkDB Query Language) is the expressive query language exposed by RethinkDB through official client drivers. Drivers communicate with the RethinkDB server using a native JSON protocol over T
  name: RethinkDB ReQL Driver API
  slug: reql
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rethinkdb/security/rethinkdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rethinkdb-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rethinkdb
- group: company
  title: ''
  type: Website
  url: https://rethinkdb.com
- group: docs
  title: ''
  type: Documentation
  url: https://rethinkdb.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rethinkdb.com/api
- group: other
  title: ''
  type: Download
  url: https://rethinkdb.com/docs/install/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rethinkdb
- group: build
  title: ''
  type: Source Code
  url: https://github.com/rethinkdb/rethinkdb
- group: docs
  title: ''
  type: Documentation Source
  url: https://github.com/rethinkdb/docs
- group: operate
  title: ''
  type: Community
  url: https://rethinkdb.com/community/
- group: commercial
  title: ''
  type: License
  url: https://github.com/rethinkdb/rethinkdb/blob/next/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://rethinkdb.com/blog
- group: commercial
  href: https://artifacts.apis.io/rethinkdb/terms/rethinkdb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rethinkdb-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/rethinkdb/data-license/rethinkdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rethinkdb-data-license.yml
created: '2026-05-11'
description: RethinkDB is an open source, distributed document-oriented NoSQL database designed for real-time applications, with push-based change feeds, native JSON storage, and an expressive query language called ReQL. Applications interact with RethinkDB through official client drivers (JavaScript, Python, Java, Ruby) that speak the native JSON driver protocol over TCP, rather than through an HTTP REST API. ReQL also includes an r.http command that lets queries pull data from external HTTP APIs directly.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rethinkdb.png
layout: provider
modified: '2026-05-11'
name: RethinkDB
nav: Providers
network: true
overview: 'RethinkDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Database, NoSQL, Document Database, Real-Time, and Open Source.


  RethinkDB''s developer surface includes documentation, API reference, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rethinkdb/rethinkdb-2026-06-20T193037.png
security:
- kind: domain-security
  name: RethinkDB Domain Security
  slug: rethinkdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rethinkdb
tags:
- Database
- NoSQL
- Document Database
- Real-Time
- Open Source
- Change Feeds
- ReQL
website: https://rethinkdb.com
---
