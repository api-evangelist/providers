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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Headless API for managing pipelines and data integration. Documentation at headless.dataddo.com/customer-api/v1/docs/openapi.
  name: Dataddo Headless API
  slug: dataddo-headless-api
- baseURL: https://webhook.dataddo.com
  baseurl_source: declared
  description: 'Dataddo API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-10-20); not the provider''s own document.'
  name: Dataddo API
  slug: dataddo-api
artifact_total: 15
asyncapis:
- description: ''
  name: Dataddo Webhooks
  slug: dataddo-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/dataddo/mcp/dataddo-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/dataddo-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/dataddo/plans/dataddo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataddo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dataddo/rules/dataddo-rules.yml
  title: ''
  type: Spectral
  url: rules/dataddo-rules.yml
- group: design
  href: https://artifacts.apis.io/dataddo/json-ld/dataddo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dataddo-context.jsonld
- group: design
  href: https://artifacts.apis.io/dataddo/vocabulary/dataddo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataddo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dataddo/asyncapi/dataddo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dataddo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dataddo/data-model/dataddo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dataddo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dataddo/changelog/dataddo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dataddo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dataddo/authentication/dataddo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataddo-authentication.yml
- group: design
  href: https://artifacts.apis.io/dataddo/conformance/dataddo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataddo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataddo/llms/dataddo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataddo-llms.txt
- group: other
  href: https://artifacts.apis.io/dataddo/hosts/dataddo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataddo-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataddo/vendors/dataddo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataddo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dataddo.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://www.dataddo.com/signup/?ui_mode=data_to_ai
- group: auth
  title: ''
  type: Security
  url: https://www.dataddo.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dataddo.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dataddo.com/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/dataddo/security/dataddo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataddo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dataddo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dataddo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://headless.dataddo.com/customer-api/v1/docs/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dataddo.com/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://blog.dataddo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dataddo.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://app.dataddo.com/support-ticket
- group: commercial
  href: https://artifacts.apis.io/dataddo/terms/dataddo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dataddo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dataddo/privacy/dataddo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dataddo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dataddo/eligibility/dataddo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dataddo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dataddo/ai-preferences/dataddo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dataddo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dataddo/data-license/dataddo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dataddo-data-license.yml
created: '2026-10-20'
description: Dataddo provides a data integration platform that connects sources to destinations, enabling real‑time CDC, batch ingestion, and AI data activation. It offers a headless API for managing pipelines, supports 400+ connectors, and includes tools for data governance, security, and AI model feeding.
finops:
- has_sources: true
  method: derived
  name: Dataddo Finops
  primary_unit: seat
  service_category: ''
  slug: dataddo-finops
  template: false
image: https://www.dataddo.com/images/share.png
json_schemas:
- name: PostConnectorsSnapchatCreateSourceRequest
  property_count: 24
  slug: dataddo-post-connectors-snapchat-create-source-request
- name: PostConnectorsSnapchatCreateSourceResponse
  property_count: 2
  slug: dataddo-post-connectors-snapchat-create-source-response
- name: PostRequest
  property_count: 3
  slug: dataddo-post-request
- name: PostServicesRequest
  property_count: 5
  slug: dataddo-post-services-request
- name: PostServicesResponse
  property_count: 1
  slug: dataddo-post-services-response
- name: PostSourcesIdExtractionEnqueueRequest
  property_count: 1
  slug: dataddo-post-sources-id-extraction-enqueue-request
jsonld:
- class_count: 6
  name: Dataddo Context
  property_count: 34
  slug: dataddo-context
layout: provider
modified: '2026-10-20'
name: Dataddo
nav: Providers
network: true
overview: 'Dataddo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, API Platform, Artificial Intelligence, Real-Time, and ETL.


  The Dataddo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dataddo''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, engineering blog, and 24 more developer resources.'
plans:
- name: Dataddo Plans Pricing
  plan_count: 3
  slug: dataddo-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Dataddo API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: dataddo-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 49.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 50.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dataddo/dataddo-2026-11-03T130141.png
security:
- kind: authentication
  name: Dataddo Authentication
  slug: dataddo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dataddo Domain Security
  slug: dataddo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dataddo
tags:
- Data Integration
- API Platform
- Artificial Intelligence
- Real-Time
- ETL
website: https://www.dataddo.com/
---
