---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API to render chat and notification videos for iMessage, WhatsApp, Instagram, Reddit, Claude, and ChatGPT. Free, no account required.
  name: txtreel API
  slug: txtreel-api
- baseURL: https://txtreel.com
  baseurl_source: declared
  description: txtreel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: txtreel API
  slug: txtreel-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/txtreel-com/rules/txtreel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/txtreel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/txtreel-com/json-ld/txtreel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/txtreel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/txtreel-com/vocabulary/txtreel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/txtreel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/txtreel-com/data-model/txtreel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/txtreel-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/txtreel-com/conformance/txtreel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/txtreel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/txtreel-com/llms/txtreel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/txtreel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/txtreel-com/mcp/txtreel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/txtreel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/txtreel-com/hosts/txtreel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/txtreel-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/txtreel-com/security/txtreel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/txtreel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://txtreel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://txtreel.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://txtreel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://txtreel.com/privacy
coverage:
  checked: '2026-11-27'
  detail: The API documentation provides only HTML and a JSON schema for request bodies, but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://txtreel.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: txtreel provides a developer API that generates realistic video screenshots and short videos of chat conversations and notifications for platforms such as iMessage, WhatsApp, Instagram, Reddit, and AI assistants like Claude and ChatGPT. Users can submit a script describing a conversation, select a platform and visual theme, and receive an MP4 or PNG rendering of the simulated chat or notification. The service is free, requires no account, and is intended for content creators, marketers, and developers who need quick visual assets for social media, tutorials, or demos.
image: https://txtreel.com/og.png
json_schemas:
- name: GetApiRendersIdResponse
  property_count: 6
  slug: txtreel-com-get-api-renders-id-response
- name: PostApiRenderRequest
  property_count: 4
  slug: txtreel-com-post-api-render-request
- name: PostApiStillRequest
  property_count: 2
  slug: txtreel-com-post-api-still-request
- name: PostApiStillResponse
  property_count: 1
  slug: txtreel-com-post-api-still-response
- name: PostApiValidateRequest
  property_count: 2
  slug: txtreel-com-post-api-validate-request
jsonld:
- class_count: 5
  name: Txtreel Com Context
  property_count: 12
  slug: txtreel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at txtreel.com.
  name: txtreel MCP Server
  slug: txtreel-com-mcp-yml
modified: '2026-11-27'
name: txtreel
nav: Providers
network: true
overview: 'txtreel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Chat, Generator, and Free.


  The txtreel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  txtreel''s developer surface includes documentation and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: txtreel API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: txtreel-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.7
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: txtreel Domain Security
  slug: txtreel-com-domain-security
  summary_line: TLSv1.3
slug: txtreel-com
tags:
- Video
- Chat
- Generator
- Free
website: https://txtreel.com/
---
