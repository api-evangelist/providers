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
    auth_clarity: bearer
    cli: half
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Memorable, providing endpoints to record and retrieve procedural memory for AI agents.
  name: Memorable API
  slug: memorable-api-2
- baseURL: https://memorable-extraction-api.memorable.workers.dev
  baseurl_source: declared
  description: Memorable API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Memorable API
  slug: memorable-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/memorable/rules/memorable-rules.yml
  title: ''
  type: Spectral
  url: rules/memorable-rules.yml
- group: design
  href: https://artifacts.apis.io/memorable/json-ld/memorable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memorable-context.jsonld
- group: design
  href: https://artifacts.apis.io/memorable/vocabulary/memorable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memorable-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memorable/data-model/memorable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memorable-data-model.yml
- group: build
  href: https://artifacts.apis.io/memorable/cli/memorable-cli.yml
  title: ''
  type: CLI
  url: cli/memorable-cli.yml
- group: design
  href: https://artifacts.apis.io/memorable/conformance/memorable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memorable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memorable/llms/memorable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memorable-llms.txt
- group: other
  href: https://artifacts.apis.io/memorable/hosts/memorable-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/memorable-hosts.yml
- group: other
  href: https://artifacts.apis.io/memorable/vendors/memorable-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/memorable-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memorable.sh/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.memorable.sh/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memorable.sh/legal/privacy
- group: auth
  href: https://artifacts.apis.io/memorable/security/memorable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memorable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.memorable.sh/
coverage:
  checked: '2026-12-22'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.memorable.sh/doc/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Memorable is procedural memory for AI agents. It records the tool calls an agent made to finish a task and gives that procedure back the next time a similar task arrives, reducing redundant work and improving efficiency for developers integrating AI agents. Founded in 2026 and backed by Y Combinator, Memorable provides a free CLI and SDKs for macOS, Linux, and Windows.
image: https://www.memorable.sh/og.png
json_schemas:
- name: PostV1DeviceCodeResponse
  property_count: 1
  slug: memorable-post-v1-device-code-response
- name: PostV1DeviceTokenRequest
  property_count: 1
  slug: memorable-post-v1-device-token-request
- name: PostV1DeviceTokenResponse
  property_count: 2
  slug: memorable-post-v1-device-token-response
- name: PostV1EmbedRequest
  property_count: 1
  slug: memorable-post-v1-embed-request
- name: PostV1ExtractRequest
  property_count: 5
  slug: memorable-post-v1-extract-request
- name: PostV1ExtractResponse
  property_count: 2
  slug: memorable-post-v1-extract-response
jsonld:
- class_count: 7
  name: Memorable Context
  property_count: 12
  slug: memorable-context
layout: provider
modified: '2026-12-21'
name: Memorable
nav: Providers
network: true
overview: 'Memorable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Procedural Memory, AI Agents, and Agent Orchestration.


  The Memorable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Memorable''s developer surface includes CLI and 13 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Memorable API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: memorable-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 9.5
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Memorable Domain Security
  slug: memorable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memorable
tags:
- Procedural Memory
- AI Agents
- Agent Orchestration
website: https://www.memorable.sh/
---
