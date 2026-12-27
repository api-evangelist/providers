---
access_model:
  confidence: high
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
  - rate-limits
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
    cli: full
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Engram provides a REST API for memory storage and retrieval for AI agents. Documentation is at the API Reference page.
  name: Engram API
  slug: engram-api
- baseURL: https://mcp.getengram.app
  baseurl_source: declared
  description: 'Engram API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Engram API
  slug: getengram-app-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/getengram-app/capabilities/getengram-app-capability-edges.yml
  title: Engram Business Capability Map
  type: CapabilityMap
  url: capabilities/getengram-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/getengram-app/rate-limits/getengram-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getengram-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getengram-app/plans/getengram-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getengram-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getengram-app/rules/getengram-app-rules.yml
  title: ''
  type: Spectral
  url: rules/getengram-app-rules.yml
- group: design
  href: https://artifacts.apis.io/getengram-app/json-ld/getengram-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getengram-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/getengram-app/vocabulary/getengram-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getengram-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getengram-app/data-model/getengram-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getengram-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/getengram-app/cli/getengram-app-cli.yml
  title: ''
  type: CLI
  url: cli/getengram-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/getengram-app/changelog/getengram-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getengram-app-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getengram.app/trust
- group: auth
  href: https://artifacts.apis.io/getengram-app/authentication/getengram-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getengram-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/getengram-app/conformance/getengram-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getengram-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getengram-app/llms/getengram-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getengram-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/getengram-app/well-known/getengram-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getengram-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getengram-app/hosts/getengram-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getengram-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getengram-app/vendors/getengram-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getengram-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/getengram-app/packages/getengram-app-packages.yml
  title: ''
  type: SDKs
  url: packages/getengram-app-packages.yml
- group: build
  href: https://artifacts.apis.io/getengram-app/packages/getengram-app-packages.yml
  title: ''
  type: Packages
  url: packages/getengram-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getengram.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getengram.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getengram.app/pricing
- group: start
  title: ''
  type: Login
  url: https://getengram.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://getengram.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://getengram.app/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://getengram.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://getengram.app/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://getengram.app/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/getengram-app/security/getengram-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getengram-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getengram-app/security/getengram-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getengram-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getengram.app/
coverage:
  checked: '2026-11-10'
  detail: API documentation is a JavaScript-rendered HTML site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://getengram.app/docs/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Engram AI Inc provides a memory infrastructure for AI agents, storing every conversation verbatim and making it searchable by meaning. It offers free and paid tiers, supports MCP-native memory for Claude, Cursor, Windsurf, and any AI agent, with semantic search and vector database capabilities.
image: https://getengram.app/opengraph-image?aaa29533e17f80f9
json_schemas:
- name: GetApiV1ConversationsIdResponse
  property_count: 2
  slug: getengram-app-get-api-v1-conversations-id-response
- name: GetApiV1ConversationsResponse
  property_count: 2
  slug: getengram-app-get-api-v1-conversations-response
- name: PostApiV1ConversationsRequest
  property_count: 4
  slug: getengram-app-post-api-v1-conversations-request
- name: PostApiV1MessagesRequest
  property_count: 1
  slug: getengram-app-post-api-v1-messages-request
- name: PostMcpRequest
  property_count: 4
  slug: getengram-app-post-mcp-request
- name: PostMcpResponse
  property_count: 2
  slug: getengram-app-post-mcp-response
jsonld:
- class_count: 10
  name: Getengram App Context
  property_count: 19
  slug: getengram-app-context
layout: provider
modified: '2026-11-09'
name: Engram
nav: Providers
network: true
overview: 'Engram is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Agents, MCP, and Storage.


  The Engram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Engram''s developer surface includes CLI, changelog, authentication, pricing, documentation, engineering blog, API reference, and 23 more developer resources.'
plans:
- name: Engram Plans Pricing
  plan_count: 6
  slug: getengram-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Engram Rate Limits
  slug: getengram-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Engram API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: getengram-app-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 47.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.13
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 58.1
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getengram-app/getengram-app-2026-12-08T212042.png
security:
- kind: authentication
  name: Engram Authentication
  slug: getengram-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Engram Domain Security
  slug: getengram-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Engram Trust Center
  slug: getengram-app-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: getengram-app
tags:
- Artificial Intelligence
- Memory
- Agents
- MCP
- Storage
- Company
website: https://getengram.app/
---
