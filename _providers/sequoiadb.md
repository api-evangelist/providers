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
- group: auth
  href: https://artifacts.apis.io/sequoiadb/security/sequoiadb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequoiadb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.sequoiadb.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.sequoiadb.com/cn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SequoiaDB
- group: start
  title: ''
  type: Login
  url: https://www.sequoiadb.com/en/user-login
- group: build
  href: https://artifacts.apis.io/sequoiadb/packages/sequoiadb-packages.yml
  title: ''
  type: Packages
  url: packages/sequoiadb-packages.yml
- group: build
  href: https://artifacts.apis.io/sequoiadb/packages/sequoiadb-packages.yml
  title: ''
  type: SDKs
  url: packages/sequoiadb-packages.yml
- group: design
  href: https://artifacts.apis.io/sequoiadb/conformance/sequoiadb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sequoiadb-conformance.yml
created: '2026-07-17'
description: 'SequoiaDB (巨杉数据库) is a distributed, document-oriented NoSQL database built for financial-grade workloads and widely deployed across banking, insurance, securities, and government systems in China — running in production at more than 100 banks. A single cluster scales to 500 physical servers, 3.0 PB of storage, and 1.4 trillion rows, with remote disaster recovery targeting RPO=0 and RTO under 15 seconds. The platform is multi-model: a native distributed storage engine with full ACID transactions, a MongoDB-protocol-compatible document store (dds) with built-in vector indexing for AI workloads, a MySQL-compatible SQL engine (SequoiaSQL-MySQL), and an S3-compatible object interface (SequoiaCM). The core engine is open source under Apache-2.0, and access is provided through native client drivers for Java, Python, C, C++, PHP, and C#/.NET rather than a public HTTP REST API. SequoiaDB is backed by DCM Ventures and Qiming Venture Partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sequoiadb.png
layout: provider
modified: '2026-07-21'
name: SequoiaDB
nav: Providers
network: true
overview: 'SequoiaDB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Database, NoSQL, and Distributed Database.


  SequoiaDB''s developer surface includes documentation and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sequoiadb/sequoiadb-2026-09-02T154943.png
security:
- kind: domain-security
  name: SequoiaDB Domain Security
  slug: sequoiadb-domain-security
  summary_line: TLSv1.2
slug: sequoiadb
tags:
- Company
- Enterprise
- Database
- NoSQL
- Distributed Database
- Document Database
- Financial Services
- Open Source
- Vector Search
website: http://www.sequoiadb.com/en/
---
