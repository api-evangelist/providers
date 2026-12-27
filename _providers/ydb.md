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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://install.ydb.tech
  baseurl_source: declared
  description: 'YDB API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: YDB API
  slug: ydb-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/ydb/rules/ydb-rules.yml
  title: ''
  type: Spectral
  url: rules/ydb-rules.yml
- group: design
  href: https://artifacts.apis.io/ydb/vocabulary/ydb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ydb-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ydb/changelog/ydb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ydb-changelog.yml
- group: design
  href: https://artifacts.apis.io/ydb/conformance/ydb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ydb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ydb/llms/ydb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ydb-llms.txt
- group: other
  href: https://artifacts.apis.io/ydb/hosts/ydb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ydb-hosts.yml
- group: other
  href: https://artifacts.apis.io/ydb/vendors/ydb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ydb-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ydb/security/ydb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ydb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ydb.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://ydb.tech/docs/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ydb.tech/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://ydb.tech/docs/en/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://ydb.tech/docs/en/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://ydb.tech/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.ydb.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ydb-platform
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/ydb-platform/ydb/blob/main/ROADMAP.md
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are HTML without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://ydb.tech/docs/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: YDB is a fault‑tolerant distributed SQL database platform offering ACID transactions, horizontal scalability, and strong consistency. It supports OLTP, OLAP, and streaming workloads, with features like vector similarity search, Kafka‑compatible streaming, and built‑in AI assistance via the Model Context Protocol (MCP). The platform provides on‑premises, Kubernetes, and cloud deployment options, along with enterprise‑grade security compliance (PCI‑DSS, SOC 2, ISO 27001). Documentation, quick‑start guides, and SDKs are available for developers.
image: https://storage.yandexcloud.net/ydb-site-assets/share-ydb-eng.png
layout: provider
modified: '2026-11-15'
name: YDB
nav: Providers
network: true
overview: 'YDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Distributed, SQL, Open Source, and Cloud.


  The YDB catalog on APIs.io includes 1 Spectral governance ruleset.


  YDB''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: YDB API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: ydb-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
security:
- kind: domain-security
  name: YDB Domain Security
  slug: ydb-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ydb
tags:
- Database
- Distributed
- SQL
- Open Source
- Cloud
website: https://ydb.tech/
---
