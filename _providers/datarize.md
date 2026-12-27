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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Data integration and analytics API providing endpoints for data ingestion, processing, and retrieval.
  name: Datarize API
  slug: datarize-api-2
- baseURL: https://api.datarize.ai
  baseurl_source: declared
  description: 'Datarize API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-22); not the provider''s own document.'
  name: Datarize API
  slug: datarize-api
artifact_total: 10
asyncapis:
- description: ''
  name: Datarize Webhooks
  slug: datarize-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/datarize/plans/datarize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datarize-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datarize/rules/datarize-rules.yml
  title: ''
  type: Spectral
  url: rules/datarize-rules.yml
- group: design
  href: https://artifacts.apis.io/datarize/json-ld/datarize-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datarize-context.jsonld
- group: design
  href: https://artifacts.apis.io/datarize/vocabulary/datarize-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datarize-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datarize/asyncapi/datarize-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/datarize-webhooks.yml
- group: design
  href: https://artifacts.apis.io/datarize/data-model/datarize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datarize-data-model.yml
- group: auth
  href: https://artifacts.apis.io/datarize/authentication/datarize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datarize-authentication.yml
- group: design
  href: https://artifacts.apis.io/datarize/conformance/datarize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datarize-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datarize/llms/datarize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datarize-llms.txt
- group: other
  href: https://artifacts.apis.io/datarize/hosts/datarize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datarize-hosts.yml
- group: other
  href: https://artifacts.apis.io/datarize/vendors/datarize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datarize-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.datarize.ai/ko/terms
- group: auth
  title: ''
  type: Security
  url: https://www.datarize.ai/blog/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policy.datarize.ai/ko/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datarize.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.datarize.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.datarize.ai/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.datarize.ai/
- group: auth
  href: https://artifacts.apis.io/datarize/security/datarize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datarize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datarize.ai
- group: commercial
  href: https://artifacts.apis.io/datarize/terms/datarize-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datarize-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datarize/privacy/datarize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datarize-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datarize/eligibility/datarize-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datarize-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datarize/ai-preferences/datarize-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datarize-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datarize/data-license/datarize-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datarize-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Documentation pages are HTML without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://developer.datarize.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Datarize provides data integration and analytics solutions, enabling businesses to connect, transform, and visualize data from multiple sources. The platform offers APIs for data ingestion, processing, and retrieval, supporting formats like JSON and CSV. Datarize aims to simplify data pipelines, improve data quality, and accelerate insights for enterprises across various industries.
image: https://framerusercontent.com/assets/MakldfTIffp0DiQVqqs9Qmdswg.png
json_schemas:
- name: PostV1EventsRequest
  property_count: 5
  slug: datarize-post-v1-events-request
- name: PostV1EventsResponse
  property_count: 1
  slug: datarize-post-v1-events-response
jsonld:
- class_count: 2
  name: Datarize Context
  property_count: 6
  slug: datarize-context
layout: provider
modified: '2026-10-22'
name: Datarize
nav: Providers
network: true
overview: 'Datarize is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, Analytics, API Platform, and Enterprise.


  The Datarize catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Datarize''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Datarize Plans Pricing
  plan_count: 1
  slug: datarize-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Datarize API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: datarize-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.51
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 16.7
  previous_composite: 38.5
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datarize/datarize-2026-11-03T130246.png
security:
- kind: authentication
  name: Datarize Authentication
  slug: datarize-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Datarize Domain Security
  slug: datarize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datarize
tags:
- Company
- Data Integration
- Analytics
- API Platform
- Enterprise
website: https://www.datarize.ai
---
