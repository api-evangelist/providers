---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Spark services enabling Excel automation and data access.
  name: Spark API
  slug: spark-api
- baseURL: https://excel.myenvironment.coherent.global
  baseurl_source: declared
  description: 'Coherent API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Coherent API
  slug: coherent-global-api
artifact_total: 13
asyncapis:
- description: ''
  name: Coherent Global Webhooks
  slug: coherent-global-webhooks
common:
- group: design
  href: https://artifacts.apis.io/coherent-global/rules/coherent-global-rules.yml
  title: ''
  type: Spectral
  url: rules/coherent-global-rules.yml
- group: design
  href: https://artifacts.apis.io/coherent-global/json-ld/coherent-global-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coherent-global-context.jsonld
- group: design
  href: https://artifacts.apis.io/coherent-global/vocabulary/coherent-global-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coherent-global-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coherent-global/asyncapi/coherent-global-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coherent-global-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coherent-global/data-model/coherent-global-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coherent-global-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coherent-global/changelog/coherent-global-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coherent-global-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coherent-global/authentication/coherent-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coherent-global-authentication.yml
- group: design
  href: https://artifacts.apis.io/coherent-global/conformance/coherent-global-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coherent-global-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coherent-global/llms/coherent-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coherent-global-llms.txt
- group: agent
  href: https://artifacts.apis.io/coherent-global/well-known/coherent-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coherent-global-well-known.yml
- group: other
  href: https://artifacts.apis.io/coherent-global/hosts/coherent-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coherent-global-hosts.yml
- group: other
  href: https://artifacts.apis.io/coherent-global/vendors/coherent-global-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coherent-global-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coherent.global/terms-of-use?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coherent.global/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Newsroom
  url: https://www.coherent.global/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coherent.global/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coherent.global/assistant/agent/getting-started-with-agent
- group: auth
  href: https://artifacts.apis.io/coherent-global/security/coherent-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coherent-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coherent.global/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coherent.global/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coherent.global/
- group: company
  title: ''
  type: Blog
  url: https://www.coherent.global/blog
- group: operate
  title: ''
  type: ContactUs
  url: https://www.coherent.global/contact-us
created: '2026-11-15'
description: Coherent provides an operating system for Excel, enabling automation, intelligence, and API-driven spreadsheet services across insurance, finance, and other industries. Their platform offers modules such as Insights, Control, Spark, and a developer-friendly API reference to integrate Excel-based workflows into enterprise applications.
json_schemas:
- name: GetMytenantApiV4TransformsMyfolderResponse
  property_count: 6
  slug: coherent-global-get-mytenant-api-v4-transforms-myfolder-response
- name: GetTenantApiV4TransformsTransformfolderTransformResponse
  property_count: 7
  slug: coherent-global-get-tenant-api-v4-transforms-transformfolder-transform-response
- name: PostTenantApiV4ExecuteRequest
  property_count: 12
  slug: coherent-global-post-tenant-api-v4-execute-request
- name: PostTenantApiV4ExecuteResponse
  property_count: 12
  slug: coherent-global-post-tenant-api-v4-execute-response
- name: PostTenantApiV4PublicExecuteRequest
  property_count: 12
  slug: coherent-global-post-tenant-api-v4-public-execute-request
- name: PostTenantApiV4PublicExecuteResponse
  property_count: 12
  slug: coherent-global-post-tenant-api-v4-public-execute-response
jsonld:
- class_count: 29
  name: Coherent Global Context
  property_count: 35
  slug: coherent-global-context
layout: provider
modified: '2026-11-15'
name: Coherent
nav: Providers
network: true
overview: 'Coherent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Excel, Automation, Insurance, and Finance.


  The Coherent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coherent''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, engineering blog, and 17 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Coherent API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: coherent-global-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 16.6
      score: 19.8
      weight: 0.15
    base: 32.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 21.4
  previous_composite: 33.4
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coherent Authentication
  slug: coherent-global-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coherent Domain Security
  slug: coherent-global-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coherent-global
tags:
- Company
- Excel
- Automation
- Insurance
- Finance
website: https://coherent.global/
---
