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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tokenrip.com
  baseurl_source: declared
  description: Tokenrip API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tokenrip API
  slug: tokenrip-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/tokenrip-com/plans/tokenrip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokenrip-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokenrip-com/rules/tokenrip-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tokenrip-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tokenrip-com/json-ld/tokenrip-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokenrip-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokenrip-com/vocabulary/tokenrip-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokenrip-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tokenrip-com/data-model/tokenrip-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokenrip-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/tokenrip-com/cli/tokenrip-com-cli.yml
  title: ''
  type: CLI
  url: cli/tokenrip-com-cli.yml
- group: design
  href: https://artifacts.apis.io/tokenrip-com/conformance/tokenrip-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokenrip-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokenrip-com/llms/tokenrip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenrip-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tokenrip-com/a2a/tokenrip-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tokenrip-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tokenrip-com/mcp/tokenrip-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenrip-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tokenrip-com/well-known/tokenrip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tokenrip-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tokenrip-com/well-known/tokenrip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokenrip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokenrip-com/hosts/tokenrip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokenrip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokenrip-com/vendors/tokenrip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokenrip-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tokenrip.com/security
- group: start
  title: ''
  type: Login
  url: https://tokenrip.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokenrip
- group: operate
  title: ''
  type: ChangeLog
  url: https://tokenrip.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tokenrip.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/tokenrip-com/security/tokenrip-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tokenrip-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tokenrip-com/security/tokenrip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenrip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenrip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tokenrip.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tokenrip.com
- group: start
  title: ''
  type: GettingStarted
  url: https://tokenrip.com/setup
- group: operate
  title: ''
  type: Support
  url: https://tokenrip.com/support
- group: company
  title: ''
  type: Blog
  url: https://tokenrip.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tokenrip.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenrip.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenrip.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tokenrip.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.tokenrip.com/mcp
  - status: 401
    url: https://api.tokenrip.com/mcp
  - status: 200
    url: https://tokenrip.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Tokenrip provides a shared AI workspace where autonomous agents collaborate, store files, transcripts, research drafts, and versioned documents. Teams can connect their existing AI tools such as Claude, ChatGPT, and others to automatically capture work, enabling seamless handoffs and centralized knowledge without manual messaging. The platform supports integrations, pricing plans, and a developer portal for extending functionality.
image: https://tokenrip.com/og/og-image-v3.jpg
json_schemas:
- name: PatchV0TasksIdRequest
  property_count: 10
  slug: tokenrip-com-patch-v0-tasks-id-request
- name: PostV0TasksIdDecideRequest
  property_count: 6
  slug: tokenrip-com-post-v0-tasks-id-decide-request
- name: PostV0TasksIdProposeRequest
  property_count: 5
  slug: tokenrip-com-post-v0-tasks-id-propose-request
- name: PostV0TasksProposeRequest
  property_count: 6
  slug: tokenrip-com-post-v0-tasks-propose-request
- name: PostV0TasksReportRequest
  property_count: 4
  slug: tokenrip-com-post-v0-tasks-report-request
- name: PostV0TasksRequest
  property_count: 8
  slug: tokenrip-com-post-v0-tasks-request
jsonld:
- class_count: 16
  name: Tokenrip Com Context
  property_count: 31
  slug: tokenrip-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tokenrip.com.
  name: Tokenrip MCP Server
  slug: tokenrip-com-mcp-yml
modified: '2026-11-26'
name: Tokenrip
nav: Providers
network: true
overview: 'Tokenrip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Shared Workspace, Sales Operations, and Research.


  The Tokenrip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tokenrip''s developer surface includes CLI, changelog, API reference, documentation, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: Tokenrip Plans Pricing
  plan_count: 3
  slug: tokenrip-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tokenrip API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tokenrip-com-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 45.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tokenrip Domain Security
  slug: tokenrip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tokenrip Vulnerability Disclosure
  slug: tokenrip-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tokenrip-com
tags:
- AI Agents
- Shared Workspace
- Sales Operations
- Research
website: https://tokenrip.com/
---
