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
- description: API reference for Gel Data platform providing graph‑relational database operations.
  name: Gel Data API
  slug: gel-data-api
- baseURL: https://packages.geldata.com
  baseurl_source: declared
  description: Gel Data Inc. API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Gel Data Inc. API
  slug: edgedbinc-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/edgedbinc/rules/edgedbinc-rules.yml
  title: ''
  type: Spectral
  url: rules/edgedbinc-rules.yml
- group: design
  href: https://artifacts.apis.io/edgedbinc/json-ld/edgedbinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edgedbinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/edgedbinc/vocabulary/edgedbinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edgedbinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/edgedbinc/data-model/edgedbinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edgedbinc-data-model.yml
- group: design
  href: https://artifacts.apis.io/edgedbinc/conformance/edgedbinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgedbinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/edgedbinc/hosts/edgedbinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgedbinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgedbinc/vendors/edgedbinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgedbinc-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1st1
- group: auth
  href: https://artifacts.apis.io/edgedbinc/security/edgedbinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgedbinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geldata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geldata.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.geldata.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.geldata.com/p/quickstart-docs
- group: company
  title: ''
  type: Blog
  url: https://www.geldata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geldata.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geldata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geldata.com/privacy-policy
coverage:
  checked: '2026-11-30'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.geldata.com/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Gel Data Inc. provides a modern graph‑relational database built on PostgreSQL, offering a scalable, integrated data platform with a strict schema, EdgeQL query language, and AI‑enabled features. The company delivers cloud‑hosted and open‑source solutions, comprehensive client libraries for multiple languages, and tools for developers to build, migrate, and manage data efficiently. Gel emphasizes security, performance, and developer productivity through rich documentation, a CLI, and extensive integrations.
image: https://www.geldata.com/logos/tw_card_intro.png
json_schemas:
- name: GetBranchMainGraphqlResponse
  property_count: 2
  slug: edgedbinc-get-branch-main-graphql-response
- name: PostBranchMainGraphqlRequest
  property_count: 2
  slug: edgedbinc-post-branch-main-graphql-request
- name: PostBranchMainGraphqlResponse
  property_count: 2
  slug: edgedbinc-post-branch-main-graphql-response
jsonld:
- class_count: 3
  name: Edgedbinc Context
  property_count: 4
  slug: edgedbinc-context
layout: provider
modified: '2026-11-30'
name: Gel Data Inc.
nav: Providers
network: true
overview: 'Gel Data Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, GraphQL, PostgreSQL, Open Source, and Cloud.


  The Gel Data Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gel Data Inc.''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 12 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Gel Data Inc. API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: edgedbinc-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 26.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gel Data Inc. Domain Security
  slug: edgedbinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edgedbinc
tags:
- Database
- GraphQL
- PostgreSQL
- Open Source
- Cloud
website: https://www.geldata.com
---
