---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Reigniter API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Reigniter API
  slug: reigniter-ai-api
artifact_total: 13
asyncapis:
- description: ''
  name: Reigniter Ai Webhooks
  slug: reigniter-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/reigniter-ai/plans/reigniter-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reigniter-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/rules/reigniter-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reigniter-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/json-ld/reigniter-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reigniter-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reigniter-ai/vocabulary/reigniter-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reigniter-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/asyncapi/reigniter-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reigniter-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/data-model/reigniter-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reigniter-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/conventions/reigniter-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reigniter-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/conventions/reigniter-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reigniter-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reigniter-ai/authentication/reigniter-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reigniter-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/reigniter-ai/conformance/reigniter-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reigniter-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reigniter-ai/llms/reigniter-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reigniter-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/reigniter-ai/well-known/reigniter-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reigniter-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reigniter-ai/hosts/reigniter-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reigniter-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reigniter-ai/vendors/reigniter-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reigniter-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reigniter.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.reigniter.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reigniter.ai/
- group: auth
  title: ''
  type: Security
  url: https://reigniter.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reigniter.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://reigniter.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://reigniter.ai/press
- group: start
  title: ''
  type: Login
  url: https://reigniter.ai/login
- group: company
  title: ''
  type: Blog
  url: https://blog.reigniter.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://reigniter.ai/docs/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://reigniter.ai/docs/get-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.reigniter.ai/
- group: auth
  href: https://artifacts.apis.io/reigniter-ai/security/reigniter-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reigniter-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reigniter.ai/
created: '2026-11-22'
description: Reigniter provides AI-powered employees that automate marketing, customer acquisition, website and app building, and generate AI video ads. Their platform offers an all‑in‑one solution for businesses to hire virtual AI staff, create digital experiences, and run advertising campaigns autonomously, with a free starter tier and enterprise options.
image: https://reigniter.ai/og/index.jpg
json_schemas:
- name: GetV1JobResponse
  property_count: 5
  slug: reigniter-ai-get-v1-job-response
- name: PatchApiWebhooksHooksIdRequest
  property_count: 3
  slug: reigniter-ai-patch-api-webhooks-hooks-id-request
- name: PostApiWebhooksHooksIdTestResponse
  property_count: 2
  slug: reigniter-ai-post-api-webhooks-hooks-id-test-response
- name: PostApiWebhooksHooksRequest
  property_count: 2
  slug: reigniter-ai-post-api-webhooks-hooks-request
- name: PostApiWebhooksHooksResponse
  property_count: 3
  slug: reigniter-ai-post-api-webhooks-hooks-response
- name: PostV1RenderResponse
  property_count: 4
  slug: reigniter-ai-post-v1-render-response
jsonld:
- class_count: 7
  name: Reigniter Ai Context
  property_count: 12
  slug: reigniter-ai-context
layout: provider
modified: '2026-11-22'
name: Reigniter
nav: Providers
network: true
overview: 'Reigniter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Automation, Software-as-a-Service, and Company.


  The Reigniter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reigniter''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Reigniter Plans Pricing
  plan_count: 4
  slug: reigniter-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Reigniter API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: reigniter-ai-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 44.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reigniter Authentication
  slug: reigniter-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reigniter Domain Security
  slug: reigniter-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reigniter-ai
tags:
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
- Company
website: https://reigniter.ai/
---
