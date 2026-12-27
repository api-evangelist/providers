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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pendnt REST API providing MCP endpoints for approvals, notifications, webhooks, and key‑value storage.
  name: Pendnt API
  slug: pendnt-api
- baseURL: https://api.pendnt.dev
  baseurl_source: declared
  description: 'Pendnt API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Pendnt API
  slug: pendnt-dev-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/pendnt-dev/plans/pendnt-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pendnt-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pendnt-dev/rules/pendnt-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pendnt-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pendnt-dev/json-ld/pendnt-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pendnt-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pendnt-dev/vocabulary/pendnt-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pendnt-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pendnt-dev/data-model/pendnt-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pendnt-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pendnt-dev/changelog/pendnt-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pendnt-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pendnt-dev/authentication/pendnt-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pendnt-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/pendnt-dev/conformance/pendnt-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pendnt-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pendnt-dev/llms/pendnt-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pendnt-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pendnt-dev/hosts/pendnt-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pendnt-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pendnt-dev/vendors/pendnt-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pendnt-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://pendnt.dev/docs
- group: auth
  href: https://artifacts.apis.io/pendnt-dev/security/pendnt-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendnt-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pendnt.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pendnt.dev/docs/
- group: docs
  title: ''
  type: Guides
  url: https://pendnt.dev/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://pendnt.dev/pricing
- group: auth
  title: ''
  type: Security
  url: https://pendnt.dev/security
- group: operate
  title: ''
  type: Changelog
  url: https://pendnt.dev/changelog
- group: start
  title: ''
  type: SignUp
  url: https://api.pendnt.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pendnt.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pendnt.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api.pendnt.dev/
coverage:
  checked: '2026-11-20'
  detail: OpenAPI spec endpoints require an Authorization header and return 401, blocking access to the contract.
  evidence:
  - status: 401
    url: https://api.pendnt.dev/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-20'
description: Pendnt provides a headless, terminal‑less automation platform for AI agents and scripts. It offers a single MCP server with a REST API enabling durable human approvals, notifications, inbound webhooks, scheduled wake‑ups, key‑value storage, and event polling. Designed for cron jobs, CI pipelines, and autonomous agents, Pendnt lets developers integrate approval flows without interactive sessions, supporting integrations with Claude Code, OpenClaw, and other agent SDKs. Early access launched August 2026, with trial API keys available without signup.
json_schemas:
- name: GetTryResponse
  property_count: 3
  slug: pendnt-dev-get-try-response
- name: GetV1EventsIdResponse
  property_count: 7
  slug: pendnt-dev-get-v1-events-id-response
- name: PostARequestidSigRequest
  property_count: 3
  slug: pendnt-dev-post-arequestid-sig-request
- name: PostV1ChannelsRequest
  property_count: 2
  slug: pendnt-dev-post-v1-channels-request
- name: PostV1EndpointsResponse
  property_count: 7
  slug: pendnt-dev-post-v1-endpoints-response
- name: PostV1RequestsIdCancelResponse
  property_count: 11
  slug: pendnt-dev-post-v1-requests-id-cancel-response
jsonld:
- class_count: 26
  name: Pendnt Dev Context
  property_count: 40
  slug: pendnt-dev-context
layout: provider
modified: '2026-11-20'
name: Pendnt
nav: Providers
network: true
overview: 'Pendnt is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Artificial Intelligence, Agents, Headless, and Cron.


  The Pendnt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pendnt''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, signup flow, API reference, and 16 more developer resources.'
plans:
- name: Pendnt Plans Pricing
  plan_count: 2
  slug: pendnt-dev-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pendnt API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 2
  slug: pendnt-dev-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 36.0
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pendnt Authentication
  slug: pendnt-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pendnt Domain Security
  slug: pendnt-dev-domain-security
  summary_line: TLSv1.3
slug: pendnt-dev
tags:
- Automation
- Artificial Intelligence
- Agents
- Headless
- Cron
- Webhook
website: https://pendnt.dev/
---
