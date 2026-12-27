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
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 36.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides AI-powered workspace capabilities via a unified API as described in the documentation.
  name: Xenition API
  slug: xenition-api
- baseURL: https://api.xenition.com
  baseurl_source: declared
  description: Xenition API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Xenition API
  slug: xenition-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/xenition-com/capabilities/xenition-com-capability-edges.yml
  title: Xenition Business Capability Map
  type: CapabilityMap
  url: capabilities/xenition-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/xenition-com/plans/xenition-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xenition-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xenition-com/rules/xenition-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xenition-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xenition-com/json-ld/xenition-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xenition-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xenition-com/vocabulary/xenition-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xenition-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xenition-com/data-model/xenition-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xenition-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xenition-com/conformance/xenition-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xenition-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xenition-com/llms/xenition-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xenition-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/xenition-com/mcp/xenition-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xenition-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xenition-com/well-known/xenition-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xenition-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xenition-com/hosts/xenition-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xenition-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xenition-com/vendors/xenition-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xenition-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xenition.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xenition.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://xenition.com/tools/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xenition.com/forms/category/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://xenition.com/forms/onboarding-checklist
- group: auth
  href: https://artifacts.apis.io/xenition-com/security/xenition-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xenition-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xenition.com/
- group: docs
  title: ''
  type: Documentation
  url: https://xenition.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://xenition.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://xenition.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://xenition.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://xenition.com/support
coverage:
  checked: '2026-11-29'
  detail: Documentation page provides API information but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is available.
  evidence:
  - status: 200
    url: https://xenition.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Xenition provides an AI-powered workspace that unifies document creation, design, code, app development, and data research into a single collaborative environment. Users can generate slides, code, images, and full applications through conversational interfaces, with results flowing across 23 editing surfaces that share a common memory. The platform offers over 200 built‑in tools, smart forms, and app connectors, supporting free starter plans with 25,000 credits and no credit‑card requirement. Xenition emphasizes data privacy, allowing users to export or delete their work at any time.
image: https://xenition.com/og-image.jpg
json_schemas:
- name: GetApiV1UsageResponse
  property_count: 6
  slug: xenition-com-get-api-v1-usage-response
- name: PostApiV1ActionsAddTaskResponse
  property_count: 6
  slug: xenition-com-post-api-v1-actions-add-task-response
- name: PostApiV1ChatCompletionsResponse
  property_count: 6
  slug: xenition-com-post-api-v1-chat-completions-response
- name: PostApiV1ImagesGenerationsRequest
  property_count: 5
  slug: xenition-com-post-api-v1-images-generations-request
- name: PostApiV1VideosRequest
  property_count: 5
  slug: xenition-com-post-api-v1-videos-request
- name: PostChatCompletionsRequest
  property_count: 5
  slug: xenition-com-post-chat-completions-request
jsonld:
- class_count: 30
  name: Xenition Com Context
  property_count: 41
  slug: xenition-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.xenition.com.
  name: Xenition MCP Server
  slug: xenition-com-mcp-yml
modified: '2026-11-28'
name: Xenition
nav: Providers
network: true
overview: 'Xenition is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Collaboration, Automation, and Productivity.


  The Xenition catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xenition''s developer surface includes getting-started guide, documentation, pricing, engineering blog, changelog, support, and 18 more developer resources.'
plans:
- name: Xenition Plans Pricing
  plan_count: 4
  slug: xenition-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Xenition API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: xenition-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xenition Domain Security
  slug: xenition-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xenition-com
tags:
- Artificial Intelligence
- Workspace
- Collaboration
- Automation
- Productivity
website: https://xenition.com/
---
