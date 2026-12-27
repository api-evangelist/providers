---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Gagarin Cloud platform, documented at https://gagarin.cloud/docs/model
  name: Gagarin API
  slug: gagarin-api
- description: 'Gagarin API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gagarin API
  slug: gagarin-cloud-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/gagarin-cloud/plans/gagarin-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gagarin-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gagarin-cloud/rules/gagarin-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/gagarin-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/gagarin-cloud/json-ld/gagarin-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gagarin-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/gagarin-cloud/vocabulary/gagarin-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gagarin-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gagarin-cloud/data-model/gagarin-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gagarin-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/gagarin-cloud/conformance/gagarin-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gagarin-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gagarin-cloud/llms/gagarin-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gagarin-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/gagarin-cloud/well-known/gagarin-cloud-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gagarin-cloud-api-security.txt
- group: agent
  href: https://artifacts.apis.io/gagarin-cloud/well-known/gagarin-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gagarin-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/gagarin-cloud/hosts/gagarin-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gagarin-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/gagarin-cloud/vendors/gagarin-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gagarin-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gagarin.cloud/terms
- group: operate
  title: ''
  type: Support
  url: https://gagarin.cloud/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gagarin.cloud/privacy
- group: auth
  href: https://artifacts.apis.io/gagarin-cloud/security/gagarin-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gagarin-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gagarin.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://gagarin.cloud/docs/model
- group: company
  title: ''
  type: Blog
  url: https://gagarin.cloud/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gagarin.cloud/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.gagarin.cloud/
coverage:
  checked: '2026-11-09'
  detail: API documentation is public but no machine‑readable OpenAPI/GraphQL spec is available.
  evidence:
  - status: 404
    url: https://api.gagarin.cloud/openapi.json
  - status: 401
    url: https://api.gagarin.cloud/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gagarin Cloud is a platform for deploying and operating applications with a single model. It offers alerts, logs, rollbacks, backups, and ensures nothing is deleted without approval. The service provides a free $5 tier with no credit card required, targeting developers who need reliable shipping and monitoring for their projects.
image: https://gagarin.cloud/og/gagarin-2026-11-04.jpg?v=f8b01284de
json_schemas:
- name: PostAskRequest
  property_count: 2
  slug: gagarin-cloud-post-ask-request
- name: PostIngestRequest
  property_count: 1
  slug: gagarin-cloud-post-ingest-request
- name: PostRequest
  property_count: 1
  slug: gagarin-cloud-post-request
jsonld:
- class_count: 3
  name: Gagarin Cloud Context
  property_count: 3
  slug: gagarin-cloud-context
layout: provider
modified: '2026-11-09'
name: Gagarin
nav: Providers
network: true
overview: 'Gagarin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Deployment, Monitoring, Alerts, and Logging.


  The Gagarin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gagarin''s developer surface includes support, documentation, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Gagarin Plans Pricing
  plan_count: 3
  slug: gagarin-cloud-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Gagarin API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: gagarin-cloud-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gagarin-cloud/gagarin-cloud-2026-12-08T211235.png
security:
- kind: domain-security
  name: Gagarin Domain Security
  slug: gagarin-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gagarin-cloud
tags:
- Cloud
- Deployment
- Monitoring
- Alerts
- Logging
- Company
website: https://gagarin.cloud/
---
