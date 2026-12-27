---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    pagination_ratio: false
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.teletype.app
  baseurl_source: declared
  description: Teletype API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Teletype API
  slug: teletype-app-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/teletype-app/capabilities/teletype-app-capability-edges.yml
  title: Teletype Business Capability Map
  type: CapabilityMap
  url: capabilities/teletype-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/teletype-app/plans/teletype-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teletype-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teletype-app/rules/teletype-app-rules.yml
  title: ''
  type: Spectral
  url: rules/teletype-app-rules.yml
- group: design
  href: https://artifacts.apis.io/teletype-app/json-ld/teletype-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teletype-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/teletype-app/vocabulary/teletype-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teletype-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teletype-app/data-model/teletype-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teletype-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/teletype-app/conformance/teletype-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teletype-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teletype-app/llms/teletype-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teletype-app-llms.txt
- group: other
  href: https://artifacts.apis.io/teletype-app/hosts/teletype-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teletype-app-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.teletype.app
- group: start
  title: ''
  type: Login
  url: https://teletype.app/login
- group: auth
  href: https://artifacts.apis.io/teletype-app/security/teletype-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teletype-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teletype.app/
- group: docs
  title: ''
  type: Documentation
  url: https://help.teletype.app/
- group: docs
  title: ''
  type: APIReference
  url: https://teletype.app/help/api/
- group: company
  title: ''
  type: Blog
  url: https://blog.teletype.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://teletype.app/tariffs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teletype.app/files/terms_of_use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teletype.app/files/policy.pdf
coverage:
  checked: '2026-11-26'
  detail: Help documentation at https://help.teletype.app/ provides only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://help.teletype.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Teletype provides an omnichannel communication platform for businesses, integrating messaging apps, CRM, and AI assistants into a single workspace. It enables chat‑center operations, mass messaging via WhatsApp, Telegram, SMS, and offers white‑label solutions, analytics, and AI‑driven insights to improve sales, support and marketing efficiency. The service targets enterprises seeking unified customer interaction and automation across multiple channels.
image: https://teletype.app/og-images/default.jpg
json_schemas:
- name: GetPublicApiV1ClientDetailsExampleClientidResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-client-details-example-clientid-response
- name: GetPublicApiV1ClientDialogResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-client-dialog-response
- name: GetPublicApiV1ClientGetCustomFieldsExampleClientidResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-client-get-custom-fields-example-clientid-response
- name: GetPublicApiV1ClientsResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-clients-response
- name: GetPublicApiV1GroupViewExampleGroupidResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-group-view-example-groupid-response
- name: GetPublicApiV1MessageSendResponse
  property_count: 4
  slug: teletype-app-get-public-api-v1-message-send-response
jsonld:
- class_count: 27
  name: Teletype App Context
  property_count: 4
  slug: teletype-app-context
layout: provider
modified: '2026-11-26'
name: Teletype
nav: Providers
network: true
overview: 'Teletype is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Artificial Intelligence, CRM, and Messaging.


  The Teletype catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teletype''s developer surface includes support, documentation, API reference, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Teletype Plans Pricing
  plan_count: 5
  slug: teletype-app-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Teletype API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: teletype-app-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teletype Domain Security
  slug: teletype-app-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: teletype-app
tags:
- Company
- Communications
- Artificial Intelligence
- CRM
- Messaging
website: https://teletype.app/
---
