---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for SingleStore Helios cloud platform, covering Data API, Management API, and other services.
  name: SingleStore Cloud API
  slug: singlestore-cloud-api
- baseURL: https://svc-XXXX-dml.aws-ireland-1.svc.singlestore.com
  baseurl_source: declared
  description: SingleStore (MemSQL) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: SingleStore (MemSQL) API
  slug: memsql-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/memsql/plans/memsql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memsql-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memsql/rules/memsql-rules.yml
  title: ''
  type: Spectral
  url: rules/memsql-rules.yml
- group: design
  href: https://artifacts.apis.io/memsql/json-ld/memsql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memsql-context.jsonld
- group: design
  href: https://artifacts.apis.io/memsql/vocabulary/memsql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memsql-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memsql/data-model/memsql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memsql-data-model.yml
- group: operate
  href: https://artifacts.apis.io/memsql/changelog/memsql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/memsql-changelog.yml
- group: design
  href: https://artifacts.apis.io/memsql/conformance/memsql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memsql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memsql/llms/memsql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memsql-llms.txt
- group: auth
  href: https://artifacts.apis.io/memsql/well-known/memsql-training-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memsql-training-security.txt
- group: auth
  href: https://artifacts.apis.io/memsql/well-known/memsql-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memsql-partner-security.txt
- group: agent
  href: https://artifacts.apis.io/memsql/well-known/memsql-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memsql-well-known.yml
- group: other
  href: https://artifacts.apis.io/memsql/hosts/memsql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memsql-hosts.yml
- group: other
  href: https://artifacts.apis.io/memsql/vendors/memsql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memsql-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singlestore.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.singlestore.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.singlestore.com/
- group: auth
  title: ''
  type: Security
  url: https://www.singlestore.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singlestore.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.singlestore.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.singlestore.com/media-hub/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.singlestore.com/db/v9.0/release-notes/singlestore-memsql/9-0-release-notes/
- group: auth
  href: https://artifacts.apis.io/memsql/security/memsql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memsql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.singlestore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.singlestore.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.singlestore.com/cloud/reference/
- group: company
  title: ''
  type: Blog
  url: https://www.singlestore.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.singlestore.com/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.singlestore.com/cloud/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/singlestore-labs
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are HTML rendered without a machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://docs.singlestore.com/cloud/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: SingleStore is the new database for applications and AI agents, offering a unified platform that supports transactions, analytics, vector search, and full‑text search on a single live data copy. It enables developers to build high‑performance, data‑driven applications and AI workloads with real‑time insights, scalability, and low latency. The platform combines operational and analytical capabilities, simplifying architecture and reducing operational overhead for modern app development.
image: https://www.singlestore.com/assets/img/699dd956d8065a81e7428432f8adab2ab8c4c20f-1200x630.png
json_schemas:
- name: GetPingResponse
  property_count: 1
  slug: memsql-get-ping-response
- name: PostApiV2QueryRowsRequest
  property_count: 1
  slug: memsql-post-api-v2-query-rows-request
- name: PostApiV2QueryRowsResponse
  property_count: 3
  slug: memsql-post-api-v2-query-rows-response
- name: PostChatRequest
  property_count: 3
  slug: memsql-post-chat-request
- name: PostPingResponse
  property_count: 1
  slug: memsql-post-ping-response
- name: PostQueryRequest
  property_count: 2
  slug: memsql-post-query-request
jsonld:
- class_count: 9
  name: Memsql Context
  property_count: 7
  slug: memsql-context
layout: provider
modified: '2026-12-15'
name: SingleStore (MemSQL)
nav: Providers
network: true
overview: 'SingleStore (MemSQL) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Cloud, Data Platform, Artificial Intelligence, and Analytics.


  The SingleStore (MemSQL) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SingleStore (MemSQL)''s developer surface includes changelog, support, pricing, documentation, API reference, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: SingleStore (MemSQL) Plans Pricing
  plan_count: 3
  slug: memsql-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SingleStore (MemSQL) API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: memsql-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 43.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 26.7
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SingleStore (MemSQL) Domain Security
  slug: memsql-domain-security
  summary_line: TLSv1.3 · DMARC
slug: memsql
tags:
- Database
- Cloud
- Data Platform
- Artificial Intelligence
- Analytics
website: https://www.singlestore.com/
---
