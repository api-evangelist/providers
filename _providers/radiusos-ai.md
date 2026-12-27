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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for Zapier and custom integrations, workspace‑scoped, with base URL https://www.radiusos.ai
  name: RadiusOS Public API
  slug: radiusos-public-api
- description: 'RadiusOS API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: RadiusOS API
  slug: radiusos-ai-api
artifact_total: 13
asyncapis:
- description: ''
  name: Radiusos Ai Webhooks
  slug: radiusos-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/radiusos-ai/plans/radiusos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radiusos-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/radiusos-ai/rules/radiusos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/radiusos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/radiusos-ai/json-ld/radiusos-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/radiusos-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/radiusos-ai/vocabulary/radiusos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/radiusos-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/radiusos-ai/asyncapi/radiusos-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/radiusos-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/radiusos-ai/data-model/radiusos-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/radiusos-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/radiusos-ai/conformance/radiusos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/radiusos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/radiusos-ai/llms/radiusos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radiusos-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/radiusos-ai/hosts/radiusos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radiusos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/radiusos-ai/vendors/radiusos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radiusos-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.radiusos.ai/help/webhooks
- group: start
  title: ''
  type: GettingStarted
  url: https://www.radiusos.ai/help/getting-started
- group: auth
  href: https://artifacts.apis.io/radiusos-ai/security/radiusos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radiusos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radiusos.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.radiusos.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.radiusos.ai/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.radiusos.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.radiusos.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.radiusos.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.radiusos.ai/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.radiusos.ai/help
- group: start
  title: ''
  type: SignUp
  url: https://www.radiusos.ai/sign-up
coverage:
  checked: '2026-11-22'
  detail: API documentation is HTML only and does not provide a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://www.radiusos.ai/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RadiusOS provides an AI‑powered operating system for trades, realtors, and solo service businesses. It combines mobile walkthrough capture, automated quote and invoice generation, and AI‑drafted follow‑ups into a single flat‑rate platform. Users can manage customers, schedule jobs, and integrate Gmail, Google Calendar, Stripe, and Zapier, all from a unified dashboard. Pricing starts at $19 per month for up to 50 customers, with a free forever tier offering limited features.
image: https://www.radiusos.ai/opengraph-image?24eb94338a155eab
json_schemas:
- name: GetApiZapierTriggersContactsResponse
  property_count: 6
  slug: radiusos-ai-get-api-zapier-triggers-contacts-response
- name: GetApiZapierTriggersTasksResponse
  property_count: 6
  slug: radiusos-ai-get-api-zapier-triggers-tasks-response
- name: PostApiZapierActionsCreateContactRequest
  property_count: 10
  slug: radiusos-ai-post-api-zapier-actions-create-contact-request
- name: PostApiZapierActionsCreateContactResponse
  property_count: 5
  slug: radiusos-ai-post-api-zapier-actions-create-contact-response
- name: PostApiZapierActionsCreateTaskRequest
  property_count: 6
  slug: radiusos-ai-post-api-zapier-actions-create-task-request
- name: PostApiZapierActionsCreateTaskResponse
  property_count: 6
  slug: radiusos-ai-post-api-zapier-actions-create-task-response
jsonld:
- class_count: 15
  name: Radiusos Ai Context
  property_count: 23
  slug: radiusos-ai-context
layout: provider
modified: '2026-11-22'
name: RadiusOS
nav: Providers
network: true
overview: 'RadiusOS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trade, CRM, Software-as-a-Service, and Automation.


  The RadiusOS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RadiusOS''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: RadiusOS Plans Pricing
  plan_count: 4
  slug: radiusos-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RadiusOS API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: radiusos-ai-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RadiusOS Domain Security
  slug: radiusos-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radiusos-ai
tags:
- Artificial Intelligence
- Trade
- CRM
- Software-as-a-Service
- Automation
website: https://radiusos.ai/
---
