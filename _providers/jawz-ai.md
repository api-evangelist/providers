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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Jawz API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Jawz API
  slug: jawz-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/jawz-ai/rules/jawz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/jawz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/jawz-ai/json-ld/jawz-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jawz-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/jawz-ai/vocabulary/jawz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jawz-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jawz-ai/data-model/jawz-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jawz-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jawz-ai/changelog/jawz-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jawz-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/jawz-ai/conformance/jawz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jawz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jawz-ai/mcp/jawz-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jawz-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jawz-ai/well-known/jawz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jawz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/jawz-ai/hosts/jawz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jawz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jawz-ai/vendors/jawz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jawz-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://jawz.ai/media/jawz-commercial.mp4
- group: auth
  href: https://artifacts.apis.io/jawz-ai/security/jawz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jawz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jawz.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://jawz.ai/docs/loop-guide
- group: docs
  title: ''
  type: APIReference
  url: https://jawz.ai/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://jawz.ai/brief
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jawz.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jawz.ai/terms
coverage:
  checked: '2026-11-13'
  detail: Provider documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://jawz.ai/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jawz provides live market data and an investment framework for AI assistants. It offers a Model Context Protocol (MCP) server that integrates with AI models like ChatGPT or Claude, delivering up‑to‑date market prices, portfolio analysis tools, and a structured financial framework. Users can access weekly briefs, explore the Jawz Loop, and benefit from transparent, no‑storage handling of personal data. The service emphasizes privacy, real‑time data, and open documentation for developers.
image: https://jawz.ai/opengraph-image?50f3294820dc4587
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: jawz-ai-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 4
  slug: jawz-ai-post-api-mcp-response
- name: PostOauthCallbackRequest
  property_count: 7
  slug: jawz-ai-post-oauth-callback-request
- name: PostOauthRegisterRequest
  property_count: 2
  slug: jawz-ai-post-oauth-register-request
- name: PostOauthTokenRequest
  property_count: 5
  slug: jawz-ai-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 3
  slug: jawz-ai-post-oauth-token-response
jsonld:
- class_count: 8
  name: Jawz Ai Context
  property_count: 24
  slug: jawz-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at jawz.ai requiring OAuth.
  name: Jawz MCP Server
  slug: jawz-ai-mcp-yml
modified: '2026-11-12'
name: Jawz
nav: Providers
network: true
overview: 'Jawz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Market Data, MCP, and Investment.


  The Jawz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jawz''s developer surface includes changelog, documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Jawz API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: jawz-ai-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 20.6
      score: 17.5
      weight: 0.15
    base: 26.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 27.9
    discoverability: 61.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jawz-ai/jawz-ai-2026-12-08T221635.png
security:
- kind: domain-security
  name: Jawz Domain Security
  slug: jawz-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jawz-ai
tags:
- Artificial Intelligence
- Finance
- Market Data
- MCP
- Investment
website: https://jawz.ai/
---
