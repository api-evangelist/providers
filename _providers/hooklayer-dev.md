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
  - authentication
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hooklayer MCP provides 14 AI tools via a Model Context Protocol server.
  name: Hooklayer MCP API
  slug: hooklayer-mcp-api
- description: 'hooklayer-dev API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: hooklayer-dev API
  slug: hooklayer-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/hooklayer-dev/rules/hooklayer-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/hooklayer-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/hooklayer-dev/json-ld/hooklayer-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hooklayer-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/hooklayer-dev/vocabulary/hooklayer-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hooklayer-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hooklayer-dev/data-model/hooklayer-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hooklayer-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/hooklayer-dev/conformance/hooklayer-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hooklayer-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hooklayer-dev/llms/hooklayer-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hooklayer-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/hooklayer-dev/mcp/hooklayer-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hooklayer-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hooklayer-dev/well-known/hooklayer-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hooklayer-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/hooklayer-dev/hosts/hooklayer-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hooklayer-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/hooklayer-dev/vendors/hooklayer-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hooklayer-dev-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://hooklayer.dev/auth/signup
- group: start
  title: ''
  type: Sandbox
  url: https://hooklayer.dev/hooklayer/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://hooklayer.dev/hooklayer/whats-new
- group: auth
  href: https://artifacts.apis.io/hooklayer-dev/security/hooklayer-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hooklayer-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hooklayer-dev/security/hooklayer-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hooklayer-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hooklayer.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://hooklayer.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hooklayer.dev/api/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://hooklayer.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://hooklayer.dev/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hooklayer.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hooklayer.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://hooklayer.dev/support
- group: commercial
  href: https://artifacts.apis.io/hooklayer-dev/terms/hooklayer-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hooklayer-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hooklayer-dev/privacy/hooklayer-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hooklayer-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hooklayer-dev/eligibility/hooklayer-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hooklayer-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hooklayer-dev/ai-preferences/hooklayer-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hooklayer-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hooklayer-dev/data-license/hooklayer-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hooklayer-dev-data-license.yml
created: '2026-10-30'
description: Hooklayer provides a Model Context Protocol (MCP) server that offers AI‑driven viral content intelligence for TikTok, Instagram Reels, and YouTube Shorts. It exposes 14 tools across scoring, research, analysis, shopping, generation, and monitoring, enabling creators, marketers, and agencies to test hooks, predict virality, and automate content workflows directly within Claude and ChatGPT. The platform offers a free tier with no credit‑card required and integrates with popular AI assistants and automation tools.
examples:
- key_count: 9
  name: hooklayer-dev Mcp
  slug: hooklayer-dev-mcp
image: https://hooklayer.dev/hooklayer-banner.png
json_schemas:
- name: PostApiV1HookScoreRequest
  property_count: 1
  slug: hooklayer-dev-post-api-v1-hook-score-request
jsonld:
- class_count: 1
  name: Hooklayer Dev Context
  property_count: 1
  slug: hooklayer-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at hooklayer.dev; 18 tools listed.
  name: hooklayer-dev MCP Server
  slug: hooklayer-dev-mcp-yml
modified: '2026-10-30'
name: hooklayer-dev
nav: Providers
network: true
overview: 'hooklayer-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Artificial Intelligence, Video, Marketing, and Analytics.


  The hooklayer-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hooklayer-dev''s developer surface includes signup flow, sandbox, changelog, documentation, API reference, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: hooklayer-dev Plans Pricing
  plan_count: 0
  slug: hooklayer-dev-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: hooklayer-dev Rate Limits
  slug: hooklayer-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: hooklayer-dev API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: hooklayer-dev-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 32.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.85
  coverage:
    artifact_dirs: 35
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hooklayer-dev/hooklayer-dev-2026-11-03T133445.png
security:
- kind: authentication
  name: hooklayer-dev Authentication
  slug: hooklayer-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: hooklayer-dev Domain Security
  slug: hooklayer-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hooklayer-dev
tags:
- MCP
- Artificial Intelligence
- Video
- Marketing
- Analytics
- Content
website: https://hooklayer.dev/
---
