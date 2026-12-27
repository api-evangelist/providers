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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Apache IoTDB provides a time‑series database API documented at the Apache IoTDB website.
  name: Apache IoTDB API
  slug: apache-iotdb-api-2
- description: 'Apache IoTDB API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Apache IoTDB API
  slug: apache-iotdb-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/apache-iotdb/well-known/apache-iotdb-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-iotdb-www-security.txt
- group: design
  href: https://artifacts.apis.io/apache-iotdb/rules/apache-iotdb-rules.yml
  title: ''
  type: Spectral
  url: rules/apache-iotdb-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-iotdb/json-ld/apache-iotdb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-iotdb-context.jsonld
- group: design
  href: https://artifacts.apis.io/apache-iotdb/vocabulary/apache-iotdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-iotdb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apache-iotdb/data-model/apache-iotdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apache-iotdb-data-model.yml
- group: design
  href: https://artifacts.apis.io/apache-iotdb/conformance/apache-iotdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apache-iotdb-conformance.yml
- group: auth
  href: https://artifacts.apis.io/apache-iotdb/well-known/apache-iotdb-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-iotdb-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/apache-iotdb/well-known/apache-iotdb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apache-iotdb-well-known.yml
- group: other
  href: https://artifacts.apis.io/apache-iotdb/hosts/apache-iotdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apache-iotdb-hosts.yml
- group: other
  href: https://artifacts.apis.io/apache-iotdb/vendors/apache-iotdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apache-iotdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/apache-iotdb/packages/apache-iotdb-packages.yml
  title: ''
  type: SDKs
  url: packages/apache-iotdb-packages.yml
- group: build
  href: https://artifacts.apis.io/apache-iotdb/packages/apache-iotdb-packages.yml
  title: ''
  type: Packages
  url: packages/apache-iotdb-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: company
  title: ''
  type: Blog
  url: https://security.apache.org/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://iotdb.apache.org/UserGuide/latest-Table/QuickStart/QuickStart_apache.html
- group: auth
  href: https://artifacts.apis.io/apache-iotdb/security/apache-iotdb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-iotdb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-iotdb/security/apache-iotdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-iotdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iotdb.apache.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: docs
  title: ''
  type: Documentation
  url: https://iotdb.apache.org/UserGuide/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://iotdb.apache.org/UserGuide/latest/API/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/iotdb
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via VuePress JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://iotdb.apache.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Apache IoTDB is an open‑source, high‑performance time‑series database for the Internet of Things, developed by the Apache Software Foundation. It offers a lightweight architecture with edge‑cloud collaboration, supporting multi‑protocol ingestion, ultra‑high compression, and high‑throughput read/write for industrial IoT data. The project provides extensive documentation, quick‑start guides, and APIs for Java, Python, and other languages, enabling developers to store, manage, and analyze massive time‑series datasets efficiently.
json_schemas:
- name: GetPingResponse
  property_count: 2
  slug: apache-iotdb-get-ping-response
- name: PostAuthRealmsYourrealmProtocolOpenidConnectTokenResponse
  property_count: 8
  slug: apache-iotdb-post-auth-realms-yourrealm-protocol-openid-connect-token-response
- name: PostPingRequest
  property_count: 2
  slug: apache-iotdb-post-ping-request
- name: PostPingResponse
  property_count: 2
  slug: apache-iotdb-post-ping-response
jsonld:
- class_count: 4
  name: Apache Iotdb Context
  property_count: 12
  slug: apache-iotdb-context
layout: provider
modified: '2026-11-15'
name: Apache IoTDB
nav: Providers
network: true
overview: 'Apache IoTDB is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Series, IoT, Database, and Open Source.


  The Apache IoTDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache IoTDB''s developer surface includes engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Apache IoTDB API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: apache-iotdb-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 28.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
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
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-iotdb/apache-iotdb-2026-12-08T192352.png
security:
- kind: domain-security
  name: Apache IoTDB Domain Security
  slug: apache-iotdb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache IoTDB Vulnerability Disclosure
  slug: apache-iotdb-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-iotdb
tags:
- Company
- Time Series
- IoT
- Database
- Open Source
- Apache
website: https://iotdb.apache.org/
---
