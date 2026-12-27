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
    auth_clarity: false
    cli: half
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://webhook-toolkit.com
  baseurl_source: declared
  description: Webhook Toolkit API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Webhook Toolkit API
  slug: webhook-toolkit-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Webhook Toolkit Com Webhooks
  slug: webhook-toolkit-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/webhook-toolkit-com/plans/webhook-toolkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webhook-toolkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/rules/webhook-toolkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/webhook-toolkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/json-ld/webhook-toolkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webhook-toolkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/vocabulary/webhook-toolkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webhook-toolkit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/asyncapi/webhook-toolkit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webhook-toolkit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/data-model/webhook-toolkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webhook-toolkit-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/webhook-toolkit-com/cli/webhook-toolkit-com-cli.yml
  title: ''
  type: CLI
  url: cli/webhook-toolkit-com-cli.yml
- group: design
  href: https://artifacts.apis.io/webhook-toolkit-com/conformance/webhook-toolkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webhook-toolkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webhook-toolkit-com/llms/webhook-toolkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webhook-toolkit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/webhook-toolkit-com/mcp/webhook-toolkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webhook-toolkit-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/webhook-toolkit-com/hosts/webhook-toolkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webhook-toolkit-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/webhook-toolkit-com/packages/webhook-toolkit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/webhook-toolkit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/webhook-toolkit-com/packages/webhook-toolkit-com-packages.yml
  title: ''
  type: Packages
  url: packages/webhook-toolkit-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webhook-toolkit.com/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webhook-toolkit.com/confidentialite
- group: commercial
  title: ''
  type: Pricing
  url: https://webhook-toolkit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://webhook-toolkit.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://webhook-toolkit.com/docs
- group: auth
  href: https://artifacts.apis.io/webhook-toolkit-com/security/webhook-toolkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webhook-toolkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webhook-toolkit.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but provide no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://webhook-toolkit.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Webhook Toolkit provides a live webhook URL service for testing, inspecting, signing, and debugging webhooks. It offers a CLI, AI explanations, a Relay tunnel, and a Pro plan with permanent URLs, history, and advanced features, enabling developers to quickly capture and work with webhook payloads.
image: https://webhook-toolkit.com/og-recu.png
json_schemas:
- name: GetEndpointsTokenStreamResponse
  property_count: 2
  slug: webhook-toolkit-com-get-endpoints-token-stream-response
- name: GetEndpointsTokenWaitResponse
  property_count: 2
  slug: webhook-toolkit-com-get-endpoints-token-wait-response
- name: PatchEndpointsTokenRequest
  property_count: 5
  slug: webhook-toolkit-com-patch-endpoints-token-request
- name: PostApiWebhooksIdTokenRequest
  property_count: 2
  slug: webhook-toolkit-com-post-api-webhooks-id-token-request
- name: PostEndpointsTokenRequestsIdExplainRequest
  property_count: 3
  slug: webhook-toolkit-com-post-endpoints-token-requests-id-explain-request
- name: PostEndpointsTokenRequestsIdReplayRequest
  property_count: 1
  slug: webhook-toolkit-com-post-endpoints-token-requests-id-replay-request
jsonld:
- class_count: 19
  name: Webhook Toolkit Com Context
  property_count: 20
  slug: webhook-toolkit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at webhook-toolkit.com requiring an API key.
  name: Webhook Toolkit MCP Server
  slug: webhook-toolkit-com-mcp-yml
modified: '2026-11-28'
name: Webhook Toolkit
nav: Providers
network: true
overview: 'Webhook Toolkit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Webhook, Developer Tools, API Testing, and CLI.


  The Webhook Toolkit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Webhook Toolkit''s developer surface includes CLI, pricing, documentation, and 17 more developer resources.'
plans:
- name: Webhook Toolkit Plans Pricing
  plan_count: 4
  slug: webhook-toolkit-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Webhook Toolkit API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 2
  slug: webhook-toolkit-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.5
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
    contract_quality: 33.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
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
  name: Webhook Toolkit Domain Security
  slug: webhook-toolkit-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webhook-toolkit-com
tags:
- Company
- Webhook
- Developer Tools
- API Testing
- CLI
website: https://webhook-toolkit.com/
---
