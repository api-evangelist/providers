---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 3
  name: Kafka Connect Agentic Access
  operation_count: 22
  slug: kafka-connect-agentic-access
  summary_line: 22 operations · 12 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Connector Plugins API from Kafka Connect — 2 operation(s) for connector plugins.
  name: Kafka Connect Connector Plugins API
  slug: kafka-connect-connector-plugins-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Connectors API from Kafka Connect — 14 operation(s) for connectors.
  name: Kafka Connect Connectors API
  slug: kafka-connect-connectors-api
- baseURL: http://localhost:8083
  baseurl_source: declared
  description: The Kafka Connect REST API API from Kafka Connect — 1 operation(s) for kafka connect rest api.
  name: Kafka Connect Kafka Connect REST API
  slug: kafka-connect-kafka-connect-rest-api-api
artifact_total: 15
collections:
- collection_type: open
  name: Kafka Connect REST Connector Plugins API
  slug: open-kafka-connect-connector-plugins-api
- collection_type: open
  name: Kafka Connect REST Connector Plugins Connectors API
  slug: open-kafka-connect-connectors-api
- collection_type: open
  name: Kafka Connect REST Connector Plugins Kafka Connect REST API API
  slug: open-kafka-connect-kafka-connect-rest-api-api
- collection_type: open
  name: Kafka Connect REST API
  slug: open-kafka-connect
common:
- group: auth
  href: https://artifacts.apis.io/kafka-connect/well-known/kafka-connect-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kafka-connect-www-security.txt
- group: design
  href: https://artifacts.apis.io/kafka-connect/rules/kafka-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/kafka-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/kafka-connect/vocabulary/kafka-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kafka-connect-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/kafka-connect/authentication/kafka-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kafka-connect-authentication.yml
- group: design
  href: https://artifacts.apis.io/kafka-connect/conformance/kafka-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kafka-connect-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kafka-connect/well-known/kafka-connect-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kafka-connect-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/kafka-connect/well-known/kafka-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kafka-connect-well-known.yml
- group: other
  href: https://artifacts.apis.io/kafka-connect/hosts/kafka-connect-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kafka-connect-hosts.yml
- group: other
  href: https://artifacts.apis.io/kafka-connect/vendors/kafka-connect-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kafka-connect-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kafka.apache.org/community/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://kafka.apache.org/blog/releases/
- group: commercial
  href: https://artifacts.apis.io/kafka-connect/plans/kafka-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kafka-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kafka-connect/rate-limits/kafka-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kafka-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kafka-connect/finops/kafka-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/kafka-connect-finops.yml
- group: agent
  href: https://artifacts.apis.io/kafka-connect/agentic-access/kafka-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kafka-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kafka-connect/security/kafka-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kafka-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kafka-connect/security/kafka-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kafka-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kafka.apache.org/documentation/#connect
- group: docs
  title: ''
  type: Documentation
  url: https://kafka.apache.org/documentation/#connect
- group: start
  title: ''
  type: GettingStarted
  url: https://kafka.apache.org/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/kafka
- group: company
  title: ''
  type: Blog
  url: https://kafka.apache.org/blog
coverage:
  checked: '2026-12-20'
  detail: Provider documentation is public but no machine‑readable OpenAPI spec is hosted on its domain.
  evidence:
  - status: 200
    url: https://kafka.apache.org/documentation/#connect_rest
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: Kafka Connect is an open-source framework for scalable and reliable data integration between Apache Kafka and external systems. It provides a distributed, fault‑tolerant runtime that enables users to quickly define, configure, and manage source and sink connectors for moving large volumes of data in and out of Kafka. With a RESTful API for managing connectors, tasks, and workers, Kafka Connect simplifies pipeline development, operational monitoring, and scaling across clusters, supporting a wide range of data sources and sinks.
finops:
- has_sources: false
  method: generated
  name: Kafka Connect Finops
  primary_unit: request
  service_category: API
  slug: kafka-connect-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kafka-connect.png
layout: provider
modified: '2026-09-16'
name: Kafka Connect
nav: Providers
network: true
overview: 'Kafka Connect is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Connector Plugins API, Connectors API, and Kafka Connect REST API. Tagged areas include Apache Kafka, Connectors, Data Integration, ETL, and Streaming.


  The Kafka Connect catalog on APIs.io includes 1 Spectral governance ruleset.


  Kafka Connect''s developer surface includes authentication, changelog, documentation, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: Kafka Connect Plans Pricing
  plan_count: 3
  slug: kafka-connect-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Kafka Connect Rate Limits
  slug: kafka-connect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Kafka Connect API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: kafka-connect-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.5
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 42.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/kafka-connect/kafka-connect-2026-06-20T183852.png
security:
- kind: authentication
  name: Kafka Connect Authentication
  slug: kafka-connect-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Kafka Connect Domain Security
  slug: kafka-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kafka Connect Vulnerability Disclosure
  slug: kafka-connect-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kafka-connect
tags:
- Apache Kafka
- Connectors
- Data Integration
- ETL
- Streaming
website: https://kafka.apache.org/documentation/#connect
---
