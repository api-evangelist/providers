---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    idempotency: derived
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
  score: 17.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://iotpush.com
  baseurl_source: declared
  description: 'iotPush API as documented publicly: 25 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: iotPush API
  slug: iotpush-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/iotpush-com/capabilities/iotpush-com-capability-edges.yml
  title: iotPush Business Capability Map
  type: CapabilityMap
  url: capabilities/iotpush-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/iotpush-com/plans/iotpush-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iotpush-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/rules/iotpush-com-rules.yml
  title: ''
  type: Spectral
  url: rules/iotpush-com-rules.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/json-ld/iotpush-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iotpush-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/iotpush-com/vocabulary/iotpush-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iotpush-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/data-model/iotpush-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iotpush-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/conventions/iotpush-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/iotpush-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/conventions/iotpush-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iotpush-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/iotpush-com/conformance/iotpush-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iotpush-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iotpush-com/llms/iotpush-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iotpush-com-llms.txt
- group: other
  href: https://artifacts.apis.io/iotpush-com/hosts/iotpush-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iotpush-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iotpush-com/vendors/iotpush-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iotpush-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iotpush.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iotpush.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iotpush.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.iotpush.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.iotpush.com/docs
- group: auth
  href: https://artifacts.apis.io/iotpush-com/security/iotpush-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iotpush-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iotpush.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are served as JavaScript-rendered sites with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.iotpush.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: iotPush provides a simple API for sending push notifications and approvals to AI agents and IoT devices. Users can create topics, subscribe via the iotPush app or webhooks, and push alerts using a single curl command. The service supports multiple channels including email, webhook, and mobile push, and integrates with platforms like n8n, Arduino, ESP32, and popular AI agents. It aims to streamline real‑time alerts for developers and operations teams.
image: https://www.iotpush.com/opengraph-image
json_schemas:
- name: GetApiReceiptsReceiptidResponse
  property_count: 10
  slug: iotpush-com-get-api-receipts-receiptid-response
- name: PostApiActionRequest
  property_count: 4
  slug: iotpush-com-post-api-action-request
- name: PostApiDevicesRequest
  property_count: 4
  slug: iotpush-com-post-api-devices-request
- name: PostApiPushTopicRequest
  property_count: 7
  slug: iotpush-com-post-api-push-topic-request
- name: PostApiPushoverRequest
  property_count: 6
  slug: iotpush-com-post-api-pushover-request
- name: PostApi1MessagesJsonRequest
  property_count: 6
  slug: iotpush-com-post-api1-messages-json-request
jsonld:
- class_count: 15
  name: Iotpush Com Context
  property_count: 51
  slug: iotpush-com-context
layout: provider
modified: '2026-11-12'
name: iotPush
nav: Providers
network: true
overview: 'iotPush is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Notification, AI Agents, Webhook, and Developer Tools.


  The iotPush catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iotPush''s developer surface includes pricing, documentation, and 17 more developer resources.'
plans:
- name: iotPush Plans Pricing
  plan_count: 3
  slug: iotpush-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: iotPush API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: iotpush-com-rules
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
    base: 33.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 33.1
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
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/iotpush-com/iotpush-com-2026-12-08T221201.png
security:
- kind: domain-security
  name: iotPush Domain Security
  slug: iotpush-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iotpush-com
tags:
- IoT
- Notification
- AI Agents
- Webhook
- Developer Tools
website: https://iotpush.com/
---
