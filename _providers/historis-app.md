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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API for Historis operational memory.
  name: Historis API
  slug: historis-api
- baseURL: https://api.historis.app
  baseurl_source: declared
  description: Historis keeps a shared, event-based timeline of what happened, linked to the right people. This document describes the public REST API and the MCP transport. Most REST endpoints require a Supabase se
  name: Historis API API
  slug: historis-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/historis-app/rules/historis-app-rules.yml
  title: ''
  type: Spectral
  url: rules/historis-app-rules.yml
- group: design
  href: https://artifacts.apis.io/historis-app/json-ld/historis-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/historis-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/historis-app/vocabulary/historis-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/historis-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/historis-app/conformance/historis-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/historis-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/historis-app/data-model/historis-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/historis-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/historis-app/errors/historis-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/historis-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/historis-app/llms/historis-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/historis-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/historis-app/well-known/historis-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/historis-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/historis-app/hosts/historis-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/historis-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/historis-app/vendors/historis-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/historis-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://historis.app/terms
- group: auth
  title: ''
  type: Security
  url: https://historis.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://historis.app/privacy
- group: start
  title: ''
  type: Login
  url: https://historis.app/login
- group: company
  title: ''
  type: Blog
  url: https://historis.app/blog
- group: auth
  href: https://artifacts.apis.io/historis-app/security/historis-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/historis-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/historis-app/security/historis-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/historis-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://historis.app/
- group: docs
  title: ''
  type: Documentation
  url: https://historis.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://historis.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://historis.app/docs#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://historis.app/#pricing
created: '2026-11-11'
description: 'Historis is the operational memory of a small business: every order, call and follow‑up attached to the right contact (customers, suppliers, prospects) on a single timeline, every entry dated and signed. AI assistants can optionally connect to read and write that history. It offers a free tier and paid plans up to $17 per month.'
image: https://historis.app/og.png
json_schemas:
- name: Credentials
  property_count: 2
  slug: historis-app-credentials
- name: EventInput
  property_count: 6
  slug: historis-app-event-input
- name: KnowledgeSavedViewInput
  property_count: 2
  slug: historis-app-knowledge-saved-view-input
- name: PersonInput
  property_count: 6
  slug: historis-app-person-input
- name: RuleInput
  property_count: 3
  slug: historis-app-rule-input
- name: WebhookIngest
  property_count: 5
  slug: historis-app-webhook-ingest
jsonld:
- class_count: 11
  name: Historis App Context
  property_count: 20
  slug: historis-app-context
layout: provider
modified: '2026-11-11'
name: Historis
nav: Providers
network: true
overview: 'Historis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include CRM, Small Business, Light, Memory, and Software-as-a-Service.


  The Historis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Historis'' developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Historis API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: historis-app-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.76
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 40.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/historis-app/historis-app-2026-12-08T214759.png
security:
- kind: domain-security
  name: Historis Domain Security
  slug: historis-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Historis Vulnerability Disclosure
  slug: historis-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: historis-app
tags:
- CRM
- Small Business
- Light
- Memory
- Software-as-a-Service
website: https://historis.app/
---
