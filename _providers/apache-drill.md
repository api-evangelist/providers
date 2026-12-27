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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Apache Drill REST API provides endpoints for query submission and status, documented at the API reference page.
  name: Apache Drill REST API
  slug: apache-drill-rest-api
- description: 'Apache Drill API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Apache Drill API
  slug: apache-drill-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/apache-drill/capabilities/apache-drill-capability-edges.yml
  title: Apache Drill Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-drill-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/apache-drill/well-known/apache-drill-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-drill-www-security.txt
- group: design
  href: https://artifacts.apis.io/apache-drill/rules/apache-drill-rules.yml
  title: ''
  type: Spectral
  url: rules/apache-drill-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-drill/json-ld/apache-drill-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-drill-context.jsonld
- group: design
  href: https://artifacts.apis.io/apache-drill/vocabulary/apache-drill-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-drill-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apache-drill/data-model/apache-drill-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apache-drill-data-model.yml
- group: design
  href: https://artifacts.apis.io/apache-drill/conformance/apache-drill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apache-drill-conformance.yml
- group: auth
  href: https://artifacts.apis.io/apache-drill/well-known/apache-drill-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-drill-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/apache-drill/well-known/apache-drill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apache-drill-well-known.yml
- group: other
  href: https://artifacts.apis.io/apache-drill/hosts/apache-drill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apache-drill-hosts.yml
- group: other
  href: https://artifacts.apis.io/apache-drill/vendors/apache-drill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apache-drill-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: other
  title: ''
  type: Leadership
  url: https://drill.apache.org/team/
- group: operate
  title: ''
  type: ChangeLog
  url: https://drill.apache.org/docs/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://drill.apache.org/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://drill.apache.org/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/apache-drill/security/apache-drill-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-drill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-drill/security/apache-drill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-drill-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://drill.apache.org/docs/
- group: company
  title: ''
  type: Blog
  url: https://drill.apache.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/drill
- group: company
  title: ''
  type: Website
  url: https://drill.apache.org/
coverage:
  checked: '2026-11-16'
  detail: API reference page returns HTML Javadoc without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://drill.apache.org/apidocs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Apache Drill is an open-source, distributed SQL query engine that enables users to perform low‑latency analytics on a variety of data sources, including Hadoop file systems, object storage, NoSQL databases, and cloud services. It provides schema‑free, ANSI‑SQL‑compatible querying without requiring data loading or schema definition, supporting formats such as JSON, Parquet, and CSV. The project is governed by the Apache Software Foundation and offers drivers for ODBC/JDBC, as well as REST interfaces for integration.
json_schemas:
- name: GetProfilesCancelQueryidResponse
  property_count: 1
  slug: apache-drill-get-profiles-cancel-queryid-response
- name: GetProfilesJsonResponse
  property_count: 1
  slug: apache-drill-get-profiles-json-response
- name: GetProfilesResponse
  property_count: 1
  slug: apache-drill-get-profiles-response
- name: PostStorageMypluginJsonRequest
  property_count: 2
  slug: apache-drill-post-storage-myplugin-json-request
jsonld:
- class_count: 4
  name: Apache Drill Context
  property_count: 2
  slug: apache-drill-context
layout: provider
modified: '2026-11-15'
name: Apache Drill
nav: Providers
network: true
overview: 'Apache Drill is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SQL Engine, Distributed Query, Data Analytics, Hadoop, and NoSQL.


  The Apache Drill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Drill''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, and 19 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Apache Drill API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: apache-drill-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 27.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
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
screenshot: https://apis.io/screenshots/apache-drill/apache-drill-2026-12-08T192349.png
security:
- kind: domain-security
  name: Apache Drill Domain Security
  slug: apache-drill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Drill Vulnerability Disclosure
  slug: apache-drill-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-drill
tags:
- SQL Engine
- Distributed Query
- Data Analytics
- Hadoop
- NoSQL
- Cloud Storage
- In‑situ Analytics
website: https://drill.apache.org/
---
