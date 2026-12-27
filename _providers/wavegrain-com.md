---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Wavegrain API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Wavegrain API
  slug: wavegrain-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Wavegrain Com Webhooks
  slug: wavegrain-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/wavegrain-com/plans/wavegrain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wavegrain-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/rules/wavegrain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wavegrain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/json-ld/wavegrain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wavegrain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wavegrain-com/vocabulary/wavegrain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wavegrain-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/asyncapi/wavegrain-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wavegrain-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/data-model/wavegrain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wavegrain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/conventions/wavegrain-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wavegrain-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wavegrain-com/security/wavegrain-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wavegrain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wavegrain-com/authentication/wavegrain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wavegrain-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wavegrain-com/conformance/wavegrain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wavegrain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wavegrain-com/llms/wavegrain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavegrain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wavegrain-com/mcp/wavegrain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wavegrain-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wavegrain-com/well-known/wavegrain-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wavegrain-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wavegrain-com/well-known/wavegrain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wavegrain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wavegrain-com/hosts/wavegrain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavegrain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavegrain-com/vendors/wavegrain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavegrain-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wavegrain.com/press
- group: start
  title: ''
  type: Login
  url: https://wavegrain.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wavegrain
- group: auth
  href: https://artifacts.apis.io/wavegrain-com/security/wavegrain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wavegrain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wavegrain-com/security/wavegrain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavegrain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavegrain.com
- group: docs
  title: ''
  type: Documentation
  url: https://wavegrain.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wavegrain.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://wavegrain.com/developers/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://wavegrain.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wavegrain.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wavegrain.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wavegrain.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://wavegrain.com/contact
coverage:
  checked: '2026-11-13'
  detail: The developer API reference page provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://wavegrain.com/developers/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Wavegrain provides AI‑driven automation for creating TikTok slideshows and Instagram carousels. Users can generate curated visual content, schedule posts, and integrate with popular AI agents. The platform offers a Posting API and an MCP server for developers to build custom workflows, with tools for image generation, hook ideas, and analytics.
image: https://wavegrain.com/opengraph-image?aac9683933104169
json_schemas:
- name: GetApiV1PostsIdResponse
  property_count: 4
  slug: wavegrain-com-get-api-v1-posts-id-response
- name: PostApiV1CaptionsRequest
  property_count: 3
  slug: wavegrain-com-post-api-v1-captions-request
- name: PostApiV1CaptionsResponse
  property_count: 2
  slug: wavegrain-com-post-api-v1-captions-response
- name: PostApiV1MediaIdCompleteResponse
  property_count: 3
  slug: wavegrain-com-post-api-v1-media-id-complete-response
- name: PostApiV1PostsRequest
  property_count: 5
  slug: wavegrain-com-post-api-v1-posts-request
- name: PostPostsRequest
  property_count: 7
  slug: wavegrain-com-post-posts-request
jsonld:
- class_count: 13
  name: Wavegrain Com Context
  property_count: 29
  slug: wavegrain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at wavegrain.com.
  name: Wavegrain MCP Server
  slug: wavegrain-com-mcp-yml
modified: '2026-11-13'
name: Wavegrain
nav: Providers
network: true
overview: 'Wavegrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Social Media, TikTok, and Instagram.


  The Wavegrain catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wavegrain''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: Wavegrain Plans Pricing
  plan_count: 3
  slug: wavegrain-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Wavegrain API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: wavegrain-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 41.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.03
  coverage:
    artifact_dirs: 23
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
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wavegrain Authentication
  slug: wavegrain-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wavegrain Domain Security
  slug: wavegrain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wavegrain Vulnerability Disclosure
  slug: wavegrain-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wavegrain-com
tags:
- Artificial Intelligence
- Automation
- Social Media
- TikTok
- Instagram
website: https://wavegrain.com
---
