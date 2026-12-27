---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.databend.com
  baseurl_source: declared
  description: 'Databend API as documented publicly: 79 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Databend API
  slug: databend-api
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.databend.com/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/databend/plans/databend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databend-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/databend/rules/databend-rules.yml
  title: ''
  type: Spectral
  url: rules/databend-rules.yml
- group: design
  href: https://artifacts.apis.io/databend/json-ld/databend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/databend-context.jsonld
- group: design
  href: https://artifacts.apis.io/databend/vocabulary/databend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databend-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/databend/data-model/databend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databend-data-model.yml
- group: operate
  href: https://artifacts.apis.io/databend/changelog/databend-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databend-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.databend.com/security
- group: auth
  href: https://artifacts.apis.io/databend/authentication/databend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databend-authentication.yml
- group: design
  href: https://artifacts.apis.io/databend/conformance/databend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databend-conformance.yml
- group: agent
  href: https://artifacts.apis.io/databend/llms/databend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databend-llms.txt
- group: agent
  href: https://artifacts.apis.io/databend/well-known/databend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databend-well-known.yml
- group: other
  href: https://artifacts.apis.io/databend/hosts/databend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databend-hosts.yml
- group: other
  href: https://artifacts.apis.io/databend/vendors/databend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databend-vendors.yml
- group: build
  href: https://artifacts.apis.io/databend/packages/databend-packages.yml
  title: ''
  type: SDKs
  url: packages/databend-packages.yml
- group: build
  href: https://artifacts.apis.io/databend/packages/databend-packages.yml
  title: ''
  type: Packages
  url: packages/databend-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.databend.com/register
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.databend.com/guides/cloud/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.databend.com/
- group: auth
  href: https://artifacts.apis.io/databend/security/databend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/databend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/databend/security/databend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.databend.com/
- group: company
  title: ''
  type: Blog
  url: https://www.databend.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.databend.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.databend.com/privacy
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are plain text files without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.databend.com/llms/sql.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Databend provides a cloud‑native, open‑source data warehouse platform optimized for high‑throughput data ingestion, AI‑driven analytics, and SQL compatibility. The Databend Cloud offers built‑in ETL, incremental computation, and agent‑ready interfaces, enabling developers to query massive datasets with low latency while supporting modern data‑science workloads. Founded in 2021 and based in Las Vegas, Databend aims to democratize data analytics with an open ecosystem and extensive integrations across cloud marketplaces and developer tools.
json_schemas:
- name: PostApiV2DataIntegrationDatasourcesRequest
  property_count: 3
  slug: databend-post-api-v2-data-integration-datasources-request
- name: PostV1SessionHeartbeatRequest
  property_count: 1
  slug: databend-post-v1-session-heartbeat-request
- name: PostV1SessionLoginRequest
  property_count: 1
  slug: databend-post-v1-session-login-request
jsonld:
- class_count: 3
  name: Databend Context
  property_count: 5
  slug: databend-context
layout: provider
modified: '2026-11-15'
name: Databend
nav: Providers
network: true
overview: 'Databend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Warehouse, Cloud, Open Source, and Analytics.


  The Databend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Databend''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Databend Plans Pricing
  plan_count: 30
  slug: databend-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Databend API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: databend-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 40.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 24.3
    developer_ergonomics: 41.9
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Databend Authentication
  slug: databend-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Databend Domain Security
  slug: databend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Databend Trust Center
  slug: databend-trust-center
  summary_line: SOC 2, GDPR
slug: databend
tags:
- Company
- Data Warehouse
- Cloud
- Open Source
- Analytics
website: https://www.databend.com/
---
