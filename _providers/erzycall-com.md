---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ErzyCall API provides call handling, outbound follow‑ups, and WhatsApp messaging endpoints.
  name: ErzyCall API
  slug: erzycall-api
- description: 'ErzyCall API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: ErzyCall API
  slug: erzycall-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Erzycall Com Webhooks
  slug: erzycall-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/erzycall-com/capabilities/erzycall-com-capability-edges.yml
  title: ErzyCall Business Capability Map
  type: CapabilityMap
  url: capabilities/erzycall-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/erzycall-com/rate-limits/erzycall-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erzycall-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/erzycall-com/plans/erzycall-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erzycall-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/rules/erzycall-com-rules.yml
  title: ''
  type: Spectral
  url: rules/erzycall-com-rules.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/json-ld/erzycall-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/erzycall-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/erzycall-com/vocabulary/erzycall-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/erzycall-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/asyncapi/erzycall-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/erzycall-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/data-model/erzycall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/erzycall-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/erzycall-com/cli/erzycall-com-cli.yml
  title: ''
  type: CLI
  url: cli/erzycall-com-cli.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/conventions/erzycall-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erzycall-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/erzycall-com/authentication/erzycall-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erzycall-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/erzycall-com/conformance/erzycall-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erzycall-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/erzycall-com/llms/erzycall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erzycall-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/erzycall-com/well-known/erzycall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erzycall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/erzycall-com/hosts/erzycall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erzycall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/erzycall-com/vendors/erzycall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erzycall-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.erzycall.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.erzycall.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.erzycall.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.erzycall.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.erzycall.com/team/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.erzycall.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.erzycall.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://app.erzycall.com/docs/api-reference/calls
- group: start
  title: ''
  type: GettingStarted
  url: https://app.erzycall.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.erzycall.com/
- group: auth
  href: https://artifacts.apis.io/erzycall-com/security/erzycall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erzycall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erzycall.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://erzycall.com/.well-known/agent-skills/index.json
created: '2026-11-07'
description: ErzyCall is an AI-powered communications platform that provides inbound call handling, outbound follow‑ups, and WhatsApp conversations for businesses. It leverages artificial intelligence to answer calls, schedule callbacks, and engage customers via WhatsApp, aiming to ensure no customer call is missed and to streamline outreach.
image: https://www.erzycall.com/hero-illustration.png
json_schemas:
- name: GetApiV1CallsResponse
  property_count: 2
  slug: erzycall-com-get-api-v1-calls-response
- name: GetApiV1UsageResponse
  property_count: 7
  slug: erzycall-com-get-api-v1-usage-response
- name: GetApiV1WhatsappConversationsResponse
  property_count: 2
  slug: erzycall-com-get-api-v1-whatsapp-conversations-response
- name: PatchApiV1CasesIdRequest
  property_count: 7
  slug: erzycall-com-patch-api-v1-cases-id-request
- name: PostApiV1CallsResponse
  property_count: 1
  slug: erzycall-com-post-api-v1-calls-response
- name: PostApiV1WhatsappToolsRequest
  property_count: 2
  slug: erzycall-com-post-api-v1-whatsapp-tools-request
jsonld:
- class_count: 42
  name: Erzycall Com Context
  property_count: 49
  slug: erzycall-com-context
layout: provider
modified: '2026-11-07'
name: ErzyCall
nav: Providers
network: true
overview: 'ErzyCall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Call, Virtual Receptionist, Inbound Calls, Outbound Calls, and WhatsApp.


  The ErzyCall catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ErzyCall''s developer surface includes CLI, authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: ErzyCall Plans Pricing
  plan_count: 7
  slug: erzycall-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: ErzyCall Rate Limits
  slug: erzycall-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ErzyCall API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: erzycall-com-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 44.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 57.4
    discoverability: 78.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ErzyCall Authentication
  slug: erzycall-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ErzyCall Domain Security
  slug: erzycall-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: erzycall-com
tags:
- AI Call
- Virtual Receptionist
- Inbound Calls
- Outbound Calls
- WhatsApp
- Appointment Scheduling
- CRM Integration
- Call Analytics
website: https://erzycall.com/
---
