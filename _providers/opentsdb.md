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
    cli: quarter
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OpenTSDB API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: OpenTSDB API
  slug: opentsdb-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/opentsdb/rules/opentsdb-rules.yml
  title: ''
  type: Spectral
  url: rules/opentsdb-rules.yml
- group: design
  href: https://artifacts.apis.io/opentsdb/vocabulary/opentsdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentsdb-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/opentsdb/cli/opentsdb-cli.yml
  title: ''
  type: CLI
  url: cli/opentsdb-cli.yml
- group: design
  href: https://artifacts.apis.io/opentsdb/conformance/opentsdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentsdb-conformance.yml
- group: other
  href: https://artifacts.apis.io/opentsdb/hosts/opentsdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opentsdb-hosts.yml
- group: other
  href: https://artifacts.apis.io/opentsdb/vendors/opentsdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opentsdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/opentsdb/packages/opentsdb-packages.yml
  title: ''
  type: SDKs
  url: packages/opentsdb-packages.yml
- group: build
  href: https://artifacts.apis.io/opentsdb/packages/opentsdb-packages.yml
  title: ''
  type: Packages
  url: packages/opentsdb-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: http://github.com/vkvn
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/OpenTSDB/opentsdb/releases
- group: auth
  href: https://artifacts.apis.io/opentsdb/security/opentsdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentsdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opentsdb.net/
- group: docs
  title: ''
  type: Documentation
  url: https://opentsdb.net/docs/build/html/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://opentsdb.net/docs/build/html/api_http/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://opentsdb.net/overview.html
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://opentsdb.net/docs/build/html/api_http/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: OpenTSDB provides a distributed, scalable time series database for storing, indexing, and serving massive amounts of metric data. It offers a RESTful HTTP API and a Telnet-style interface, supporting complex queries, aggregations, rollups, and histogram functions. The project is open-source, with documentation, tutorials, and a community mailing list, enabling developers to monitor infrastructure and applications at scale.
layout: provider
modified: '2026-11-15'
name: OpenTSDB
nav: Providers
network: true
overview: 'OpenTSDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Series, Monitoring, Open Source, and Database.


  The OpenTSDB catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenTSDB''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, and 10 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: OpenTSDB API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: opentsdb-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 22.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 44.2
    discoverability: 53.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenTSDB Domain Security
  slug: opentsdb-domain-security
  summary_line: TLSv1.3
slug: opentsdb
tags:
- Company
- Time Series
- Monitoring
- Open Source
- Database
website: https://opentsdb.net/
---
