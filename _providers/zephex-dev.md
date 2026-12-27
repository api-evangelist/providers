---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    operation_distinctiveness: distinct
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
  score: 38.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted MCP API providing tools for AI code assistants, with JSON-RPC endpoint and rate limits.
  name: Zephex API
  slug: zephex-api
- baseURL: https://zephex.dev
  baseurl_source: declared
  description: Zephex API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zephex API
  slug: zephex-dev-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/zephex-dev/rate-limits/zephex-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zephex-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zephex-dev/rules/zephex-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/zephex-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/zephex-dev/json-ld/zephex-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zephex-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/zephex-dev/vocabulary/zephex-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zephex-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zephex-dev/data-model/zephex-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zephex-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/zephex-dev/conformance/zephex-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zephex-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zephex-dev/llms/zephex-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zephex-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/zephex-dev/mcp/zephex-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zephex-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zephex-dev/well-known/zephex-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zephex-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/zephex-dev/hosts/zephex-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zephex-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/zephex-dev/vendors/zephex-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zephex-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://zephex.dev/security
- group: auth
  href: https://artifacts.apis.io/zephex-dev/security/zephex-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zephex-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zephex.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://zephex.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://zephex.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://zephex.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://zephex.dev/blog
- group: operate
  title: ''
  type: Changelog
  url: https://zephex.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://zephex.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://zephex.dev/signup
- group: start
  title: ''
  type: Login
  url: https://zephex.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zephex.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zephex.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://zephex.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://zephex.dev/status
coverage:
  checked: '2026-11-29'
  detail: API reference page is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://zephex.dev/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zephex provides a hosted MCP (Managed Code Platform) that integrates AI editors like Cursor, Claude, and Codex with a suite of developer tools, a CLI, and a web terminal. It offers project context, code search, and dependency‑safety checks via a single API key, enabling AI agents and developers to work with real codebases without guesswork. Free tier available, with paid plans for advanced features and higher usage limits.
image: https://zephex.dev/og-image.png
json_schemas:
- name: PostApiCliCompleteRequest
  property_count: 3
  slug: zephex-dev-post-api-cli-complete-request
- name: PostApiKeysRequest
  property_count: 2
  slug: zephex-dev-post-api-keys-request
- name: PostMcpRequest
  property_count: 4
  slug: zephex-dev-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: zephex-dev-post-mcp-response
jsonld:
- class_count: 4
  name: Zephex Dev Context
  property_count: 11
  slug: zephex-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at zephex.dev requiring an API key.
  name: Zephex MCP Server
  slug: zephex-dev-mcp-yml
modified: '2026-11-29'
name: Zephex
nav: Providers
network: true
overview: 'Zephex is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, HostedMCP, and CLI.


  The Zephex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zephex''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, pricing, signup flow, and 19 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 5
  name: Zephex Rate Limits
  slug: zephex-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Zephex API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: zephex-dev-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zephex Domain Security
  slug: zephex-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zephex-dev
tags:
- Company
- Artificial Intelligence
- Developer Tools
- HostedMCP
- CLI
website: https://zephex.dev/
---
