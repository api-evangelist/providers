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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: System REST API providing clinical graph endpoints
  name: System REST API
  slug: system-rest-api
- baseURL: https://api-prod.system.com
  baseurl_source: declared
  description: This page provides documentation for the System REST API.
  name: System REST API API
  slug: system-rest-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/system/rules/system-rules.yml
  title: ''
  type: Spectral
  url: rules/system-rules.yml
- group: design
  href: https://artifacts.apis.io/system/json-ld/system-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/system-context.jsonld
- group: design
  href: https://artifacts.apis.io/system/vocabulary/system-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/system-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/system/data-model/system-data-model.yml
  title: ''
  type: DataModel
  url: data-model/system-data-model.yml
- group: operate
  href: https://artifacts.apis.io/system/changelog/system-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/system-changelog.yml
- group: auth
  href: https://artifacts.apis.io/system/authentication/system-authentication.yml
  title: ''
  type: Authentication
  url: authentication/system-authentication.yml
- group: design
  href: https://artifacts.apis.io/system/errors/system-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/system-problem-types.yml
- group: design
  href: https://artifacts.apis.io/system/conformance/system-conformance.yml
  title: ''
  type: Conformance
  url: conformance/system-conformance.yml
- group: agent
  href: https://artifacts.apis.io/system/llms/system-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/system-llms.txt
- group: agent
  href: https://artifacts.apis.io/system/well-known/system-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/system-well-known.yml
- group: other
  href: https://artifacts.apis.io/system/hosts/system-hosts.yml
  title: ''
  type: Hosts
  url: hosts/system-hosts.yml
- group: other
  href: https://artifacts.apis.io/system/vendors/system-vendors.yml
  title: ''
  type: Vendors
  url: vendors/system-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.system.com/system/legal/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.system.com/system/legal/legal/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.system.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://www.system.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.system.com/system/public/quick-start-guide
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.system.com/
- group: auth
  href: https://artifacts.apis.io/system/security/system-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/system-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://system.com
- group: commercial
  href: https://artifacts.apis.io/system/terms/system-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/system-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/system/privacy/system-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/system-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/system/eligibility/system-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/system-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/system/ai-preferences/system-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/system-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/system/data-license/system-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/system-data-license.yml
created: '2026-10-24'
description: System provides a platform that models the world as an interconnected system, delivering structured clinical knowledge, ontologies, and a graph‑based API to support diagnostic accuracy, clinical decision‑making, and population health risk management for healthcare organizations and researchers.
image: https://cdn.prod.website-files.com/66e9dff32a2060cb9fa715a8/69a865335351c82eb8750ffc_system_opengraph.png
json_schemas:
- name: MechanisticFinding
  property_count: 10
  slug: system-mechanistic-finding
- name: PubmedSearchSynthesisJob
  property_count: 10
  slug: system-pubmed-search-synthesis-job
- name: Relationship
  property_count: 10
  slug: system-relationship
- name: StatisticalFinding
  property_count: 15
  slug: system-statistical-finding
- name: Study
  property_count: 13
  slug: system-study
- name: Topic
  property_count: 6
  slug: system-topic
jsonld:
- class_count: 50
  name: System Context
  property_count: 96
  slug: system-context
layout: provider
modified: '2026-10-24'
name: System
nav: Providers
network: true
overview: 'System publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API API, and 1 more. Tagged areas include Healthcare, Population Health, Knowledge Graph, API Platform, and Public Benefit Corporation.


  The System catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  System''s developer surface includes changelog, authentication, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: System API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 1
  slug: system-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.32
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/system/system-2026-11-03T144302.png
security:
- kind: authentication
  name: System Authentication
  slug: system-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: System Domain Security
  slug: system-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: system
tags:
- Healthcare
- Population Health
- Knowledge Graph
- API Platform
- Public Benefit Corporation
website: https://system.com
---
