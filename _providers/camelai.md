---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://run.camelai.com
  baseurl_source: declared
  description: camelAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: camelAI API
  slug: camelai-api
artifact_total: 13
asyncapis:
- description: ''
  name: Camelai Webhooks
  slug: camelai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/camelai/plans/camelai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camelai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/camelai/rules/camelai-rules.yml
  title: ''
  type: Spectral
  url: rules/camelai-rules.yml
- group: design
  href: https://artifacts.apis.io/camelai/json-ld/camelai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/camelai-context.jsonld
- group: design
  href: https://artifacts.apis.io/camelai/vocabulary/camelai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/camelai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/camelai/asyncapi/camelai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/camelai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/camelai/data-model/camelai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/camelai-data-model.yml
- group: design
  href: https://artifacts.apis.io/camelai/conventions/camelai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/camelai-conventions.yml
- group: design
  href: https://artifacts.apis.io/camelai/conventions/camelai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/camelai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/camelai/authentication/camelai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camelai-authentication.yml
- group: design
  href: https://artifacts.apis.io/camelai/conformance/camelai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/camelai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/camelai/llms/camelai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/camelai-llms.txt
- group: agent
  href: https://artifacts.apis.io/camelai/well-known/camelai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/camelai-well-known.yml
- group: other
  href: https://artifacts.apis.io/camelai/hosts/camelai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/camelai-hosts.yml
- group: other
  href: https://artifacts.apis.io/camelai/vendors/camelai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/camelai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://camelai.com/terms
- group: operate
  title: ''
  type: Support
  url: https://camelai.com/support
- group: start
  title: ''
  type: Sandbox
  url: https://run.camelai.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://camelai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://camelai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://stream.camelai.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qaml-ai
- group: docs
  title: ''
  type: Documentation
  url: https://camelai.com/docs/camelrun/overview
- group: company
  title: ''
  type: Blog
  url: https://camelai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://camelai.com/docs/getting-started/overview
- group: auth
  href: https://artifacts.apis.io/camelai/security/camelai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camelai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://camelai.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.camelai.com/mcp
  - status: 401
    url: https://bots.camelai.com/mcp
  - status: 200
    url: https://camelai.com/
  reason: partner-login
  state: gated
created: '2026-12-13'
description: camelAI provides an open-source platform for hosting durable AI agents via its MIT‑licensed runtime camelRun. Users can run agents in the cloud or self‑host on their own infrastructure, with support for custom Discord bots, AI coding assistance (camelCode), and seamless integration with popular LLMs. Backed by Y‑Combinator and founded in 2022, camelAI aims to democratize AI agent deployment for developers and enterprises alike.
image: https://camelai.com/og/og-default.png
json_schemas:
- name: GetV2AgentsIdorkeyHistoryResponse
  property_count: 4
  slug: camelai-get-v2-agents-idorkey-history-response
- name: PatchV2ChannelsIdRequest
  property_count: 10
  slug: camelai-patch-v2-channels-id-request
- name: PostV2AgentsIdorkeyRunsRequest
  property_count: 10
  slug: camelai-post-v2-agents-idorkey-runs-request
- name: PostV2ReposRepoidWriteRequest
  property_count: 8
  slug: camelai-post-v2-repos-repoid-write-request
- name: PostV2VoiceSessionsRequest
  property_count: 4
  slug: camelai-post-v2-voice-sessions-request
- name: PutV2AgentsKeyRequest
  property_count: 14
  slug: camelai-put-v2-agents-key-request
jsonld:
- class_count: 88
  name: Camelai Context
  property_count: 161
  slug: camelai-context
layout: provider
modified: '2026-12-13'
name: camelAI
nav: Providers
network: true
overview: 'camelAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Agent Hosting, Cloud, and Developer Tools.


  The camelAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  camelAI''s developer surface includes authentication, support, sandbox, pricing, documentation, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: camelAI Plans Pricing
  plan_count: 8
  slug: camelai-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: camelAI API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: camelai-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.93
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
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 42.9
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: camelAI Authentication
  slug: camelai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: camelAI Domain Security
  slug: camelai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: camelai
tags:
- Artificial Intelligence
- Open Source
- Agent Hosting
- Cloud
- Developer Tools
website: https://camelai.com/
---
