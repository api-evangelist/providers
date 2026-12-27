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
    error_semantics: derived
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for Zebra short‑link service
  name: Zebra API
  slug: zebra-api
- baseURL: https://app.zeblink.io
  baseurl_source: declared
  description: Public REST API for Zebra. Use bearer API keys to manage spaces, links, collections, and short domains.
  name: Zebra API V1 API
  slug: zebra-api-v1-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/zeblink-io/rules/zeblink-io-rules.yml
  title: ''
  type: Spectral
  url: rules/zeblink-io-rules.yml
- group: design
  href: https://artifacts.apis.io/zeblink-io/json-ld/zeblink-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeblink-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeblink-io/vocabulary/zeblink-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeblink-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zeblink-io/conformance/zeblink-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeblink-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/zeblink-io/data-model/zeblink-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeblink-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/zeblink-io/errors/zeblink-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeblink-io-problem-types.yml
- group: other
  href: https://artifacts.apis.io/zeblink-io/hosts/zeblink-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeblink-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeblink-io/vendors/zeblink-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zeblink-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.zeblink.io/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeb-link
- group: auth
  href: https://artifacts.apis.io/zeblink-io/security/zeblink-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeblink-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeblink.io/
- group: docs
  title: ''
  type: Documentation
  url: https://zeblink.io/docs
- group: operate
  title: ''
  type: Support
  url: https://zeblink.io/contact
- group: docs
  title: ''
  type: APIReference
  url: https://zeblink.io/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.zeblink.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.zeblink.io/terms
created: '2026-11-29'
description: Zebra is a short‑link operating system that lets teams create branded short URLs and beautiful QR codes with lightning‑fast, privacy‑focused redirects. The platform offers real‑time analytics, link lifecycle management, and in‑context AI agents to automate link creation and tracking. It emphasizes European‑grade privacy, no cookies or fingerprinting, and provides a robust API, CLI, and MCP server for developers to integrate link generation, collection management, and analytics into any workflow.
image: https://zeblink.io/opengraph-image?91d98e0c2f171be3
json_schemas:
- name: CollectionWithCountResponse
  property_count: 14
  slug: zeblink-io-collection-with-count-response
- name: ConvertSmartToManualResponse
  property_count: 2
  slug: zeblink-io-convert-smart-to-manual-response
- name: MeResponse
  property_count: 3
  slug: zeblink-io-me-response
- name: QrExportResponse
  property_count: 1
  slug: zeblink-io-qr-export-response
- name: QueryAnalyticsInput
  property_count: 32
  slug: zeblink-io-query-analytics-input
- name: QueryAnalyticsResponse
  property_count: 8
  slug: zeblink-io-query-analytics-response
jsonld:
- class_count: 50
  name: Zeblink Io Context
  property_count: 127
  slug: zeblink-io-context
layout: provider
modified: '2026-11-29'
name: Zebra
nav: Providers
network: true
overview: 'Zebra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Short Link, URL Shortening, QR Codes, and Privacy.


  The Zebra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zebra''s developer surface includes documentation, support, API reference, and 14 more developer resources.'
plans:
- name: Zebra Plans Pricing
  plan_count: 0
  slug: zeblink-io-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Zebra API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 14
  slug: zeblink-io-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zebra Domain Security
  slug: zeblink-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeblink-io
tags:
- Short Link
- URL Shortening
- QR Codes
- Privacy
website: https://zeblink.io/
---
