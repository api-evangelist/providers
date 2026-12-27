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
    idempotency: derived
    markdown_negotiation: true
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for reading and writing care‑orchestration data such as patients, care flows, activities, and more.
  name: Orchestration API
  slug: orchestration-api
- baseURL: https://api.sandbox.awellhealth.com
  baseurl_source: declared
  description: 'Awell API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Awell API
  slug: awell-api
artifact_total: 13
asyncapis:
- description: ''
  name: Awell Webhooks
  slug: awell-webhooks
common:
- group: design
  href: https://artifacts.apis.io/awell/rules/awell-rules.yml
  title: ''
  type: Spectral
  url: rules/awell-rules.yml
- group: design
  href: https://artifacts.apis.io/awell/json-ld/awell-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awell-context.jsonld
- group: design
  href: https://artifacts.apis.io/awell/vocabulary/awell-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awell-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/awell/asyncapi/awell-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/awell-webhooks.yml
- group: design
  href: https://artifacts.apis.io/awell/data-model/awell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awell-data-model.yml
- group: operate
  href: https://artifacts.apis.io/awell/changelog/awell-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/awell-changelog.yml
- group: design
  href: https://artifacts.apis.io/awell/conventions/awell-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/awell-conventions.yml
- group: design
  href: https://artifacts.apis.io/awell/conventions/awell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/awell-conventions.yml
- group: auth
  href: https://artifacts.apis.io/awell/authentication/awell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awell-authentication.yml
- group: design
  href: https://artifacts.apis.io/awell/conformance/awell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awell-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awell/llms/awell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awell-llms.txt
- group: auth
  href: https://artifacts.apis.io/awell/well-known/awell-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/awell-help-security.txt
- group: agent
  href: https://artifacts.apis.io/awell/well-known/awell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awell-well-known.yml
- group: other
  href: https://artifacts.apis.io/awell/hosts/awell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awell-hosts.yml
- group: other
  href: https://artifacts.apis.io/awell/vendors/awell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awell-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.awellhealth.com/en/
- group: start
  title: ''
  type: Login
  url: https://careops.sandbox.awellhealth.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.awellhealth.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.awellhealth.com/changelog
- group: auth
  href: https://artifacts.apis.io/awell/security/awell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awellhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.awellhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.awellhealth.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.awellhealth.com/docs/get-started
- group: company
  title: ''
  type: Blog
  url: https://awellhealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awellhealth.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awellhealth.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://awellhealth.com/contact
created: '2026-11-15'
description: Awell provides an AI‑powered CareOps platform that helps healthcare organizations design, launch, and continuously improve care delivery workflows. By unifying patient data, automating hand‑offs, and offering real‑time analytics, Awell aims to reduce siloed processes, burnout, and inefficiencies in clinical teams. The platform supports integration with existing health IT systems and offers tools for care flow orchestration, outcome tracking, and compliance reporting.
image: https://framerusercontent.com/images/n9mu5T7PijrbfjMM9DxTx6QtKuY.png
json_schemas:
- name: PostApi10MessagesSendRequest
  property_count: 7
  slug: awell-post-api10-messages-send-request
- name: PostApi10MessagesSendTemplateRequest
  property_count: 7
  slug: awell-post-api10-messages-send-template-request
- name: PostOrchestrationM2MGraphqlRequest
  property_count: 2
  slug: awell-post-orchestration-m2-mgraphql-request
- name: PostV1SmsCreateRequest
  property_count: 9
  slug: awell-post-v1-sms-create-request
- name: PostV1SmsCreateResponse
  property_count: 2
  slug: awell-post-v1-sms-create-response
- name: PostV1SmsSendRequest
  property_count: 12
  slug: awell-post-v1-sms-send-request
jsonld:
- class_count: 9
  name: Awell Context
  property_count: 17
  slug: awell-context
layout: provider
modified: '2026-11-15'
name: Awell
nav: Providers
network: true
overview: 'Awell is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Care Ops, Platform, and Integration.


  The Awell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Awell''s developer surface includes changelog, authentication, support, documentation, API reference, getting-started guide, engineering blog, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Awell API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: awell-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    base: 41.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.28
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 43.3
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
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awell/awell-2026-12-08T193526.png
security:
- kind: authentication
  name: Awell Authentication
  slug: awell-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Awell Domain Security
  slug: awell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: awell
tags:
- Healthcare
- Artificial Intelligence
- Care Ops
- Platform
- Integration
website: https://awellhealth.com/
---
