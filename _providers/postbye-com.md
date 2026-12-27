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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only lookup of cancellation guides for subscriptions and memberships.
  name: Postbye API
  slug: api
- baseURL: https://postbye.com
  baseurl_source: declared
  description: 'Postbye cancels subscriptions for you by mail. We send a formal cancellation letter by certified mail, track it until it is delivered and confirm it went through. This API is public and read-only: no '
  name: Postbye API API
  slug: postbye-api-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/postbye-com/rules/postbye-com-rules.yml
  title: ''
  type: Spectral
  url: rules/postbye-com-rules.yml
- group: design
  href: https://artifacts.apis.io/postbye-com/json-ld/postbye-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postbye-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/postbye-com/vocabulary/postbye-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postbye-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postbye-com/data-model/postbye-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postbye-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/postbye-com/errors/postbye-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postbye-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postbye-com/conformance/postbye-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postbye-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postbye-com/llms/postbye-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postbye-com-llms.txt
- group: other
  href: https://artifacts.apis.io/postbye-com/a2a/postbye-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/postbye-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/postbye-com/well-known/postbye-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postbye-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postbye-com/hosts/postbye-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postbye-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postbye-com/vendors/postbye-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postbye-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postbye.com/terms
- group: operate
  title: ''
  type: Support
  url: https://postbye.com/help
- group: auth
  title: ''
  type: Security
  url: https://postbye.com/cancel/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postbye.com/privacy
- group: auth
  href: https://artifacts.apis.io/postbye-com/security/postbye-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postbye-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postbye.com
- group: docs
  title: ''
  type: Documentation
  url: https://postbye.com/mcp-server
created: '2026-11-14'
description: Postbye provides a service that cancels consumer subscriptions by sending a formal cancellation letter via certified mail. Users select the company they wish to leave, provide their details, and Postbye mails the letter the next business day, delivering tracking and signed receipt proof. The service includes follow‑up confirmation that the subscription has been terminated.
image: https://postbye.com/og
json_schemas:
- name: Company
  property_count: 11
  slug: postbye-com-company
- name: JsonRpcRequest
  property_count: 4
  slug: postbye-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: postbye-com-json-rpc-response
jsonld:
- class_count: 4
  name: Postbye Com Context
  property_count: 17
  slug: postbye-com-context
layout: provider
modified: '2026-11-14'
name: Postbye
nav: Providers
network: true
overview: 'Postbye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Subscription cancellation, Certified Mail, and Consumer Services.


  The Postbye catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postbye''s developer surface includes support, documentation, and 16 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Postbye API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: postbye-com-rules
score:
  band: thin
  composite: 33.8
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
    base: 32.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.83
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 33.8
  provenance:
    conformance: derived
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
security:
- kind: domain-security
  name: Postbye Domain Security
  slug: postbye-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postbye-com
tags:
- Subscription cancellation
- Certified Mail
- Consumer Services
website: https://postbye.com
---
