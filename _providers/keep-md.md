---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 3
  name: Keep Agentic Access
  operation_count: 83
  slug: keep-md-agentic-access
  summary_line: 83 operations · 44 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Account API from Keep — 2 operation(s) for account.
  name: Keep Account API
  slug: keep-md-account-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Clients and tokens API from Keep — 5 operation(s) for clients and tokens.
  name: Keep Clients and tokens API
  slug: keep-md-clients-and-tokens-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Exports API from Keep — 2 operation(s) for exports.
  name: Keep Exports API
  slug: keep-md-exports-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Highlights API from Keep — 2 operation(s) for highlights.
  name: Keep Highlights API
  slug: keep-md-highlights-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Items API from Keep — 13 operation(s) for items.
  name: Keep Items API
  slug: keep-md-items-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Notes API from Keep — 13 operation(s) for notes.
  name: Keep Notes API
  slug: keep-md-notes-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Projects API from Keep — 2 operation(s) for projects.
  name: Keep Projects API
  slug: keep-md-projects-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Search API from Keep — 2 operation(s) for search.
  name: Keep Search API
  slug: keep-md-search-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Sources API from Keep — 15 operation(s) for sources.
  name: Keep Sources API
  slug: keep-md-sources-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Tags and collections API from Keep — 3 operation(s) for tags and collections.
  name: Keep Tags and collections API
  slug: keep-md-tags-and-collections-api
- baseURL: https://keep.md
  baseurl_source: declared
  description: The Webhooks API from Keep — 5 operation(s) for webhooks.
  name: Keep Webhooks API
  slug: keep-md-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Keep Md Webhooks
  slug: keep-md-webhooks
common:
- group: other
  href: https://artifacts.apis.io/keep-md/capabilities/keep-md-capability-edges.yml
  title: Keep Business Capability Map
  type: CapabilityMap
  url: capabilities/keep-md-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keep-md/agentic-access/keep-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keep-md-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/keep-md/rules/keep-md-rules.yml
  title: ''
  type: Spectral
  url: rules/keep-md-rules.yml
- group: design
  href: https://artifacts.apis.io/keep-md/json-ld/keep-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keep-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/keep-md/vocabulary/keep-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keep-md-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keep-md/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keep-md/asyncapi/keep-md-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keep-md-webhooks.yml
- group: design
  href: https://artifacts.apis.io/keep-md/data-model/keep-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keep-md-data-model.yml
- group: build
  href: https://artifacts.apis.io/keep-md/cli/keep-md-cli.yml
  title: ''
  type: CLI
  url: cli/keep-md-cli.yml
- group: auth
  href: https://artifacts.apis.io/keep-md/authentication/keep-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keep-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/keep-md/errors/keep-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keep-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keep-md/conformance/keep-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keep-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keep-md/llms/keep-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keep-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/keep-md/mcp/keep-md-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keep-md-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keep-md/well-known/keep-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keep-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/keep-md/hosts/keep-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keep-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/keep-md/vendors/keep-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keep-md-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.keep.md/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://keep.md/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://keep.md/changelog
- group: auth
  href: https://artifacts.apis.io/keep-md/security/keep-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keep-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keep.md/
- group: docs
  title: ''
  type: Documentation
  url: https://keep.md/docs
- group: docs
  title: ''
  type: APIReference
  url: https://keep.md/docs/api
- group: company
  title: ''
  type: Blog
  url: https://keep.md/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keep.md/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keep.md/terms
- group: operate
  title: ''
  type: Contact
  url: https://keep.md/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://keep.md/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://keep.md/.well-known/skills/index.json
created: '2026-11-13'
description: Keep is a tool that saves web pages, files, emails, videos, and other content as clean Markdown for AI agents. Users can capture via web app, browser extension, CLI, or MCP server, organize, search, and export their knowledge. The service offers personal and professional plans, supports automation, and provides APIs for integration.
image: https://og.ian.is/?url=https%3A%2F%2Fkeep.md%2F&v=9cea59e7fa8218823b5ef9d382f4e74d4b8e6203
json_schemas:
- name: ApiToken
  property_count: 13
  slug: keep-md-api-token
- name: ItemChangeEvent
  property_count: 9
  slug: keep-md-item-change-event
- name: Item
  property_count: 23
  slug: keep-md-item
- name: NoteWriteRequest
  property_count: 12
  slug: keep-md-note-write-request
- name: SourceCreateRequest
  property_count: 21
  slug: keep-md-source-create-request
- name: Source
  property_count: 15
  slug: keep-md-source
jsonld:
- class_count: 43
  name: Keep Md Context
  property_count: 189
  slug: keep-md-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.keep-md.com.
  name: Keep MCP Server
  slug: keep-md-mcp-yml
modified: '2026-11-13'
name: Keep
nav: Providers
network: true
overview: 'Keep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Clients and tokens API, Exports API, and 8 more. Tagged areas include Artificial Intelligence, Productivity, Knowledge Management, Markdown, and Automation.


  The Keep catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Keep''s developer surface includes CLI, authentication, changelog, documentation, API reference, engineering blog, and 24 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Keep API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: keep-md-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/keep-md/keep-md-2026-12-08T222552.png
security:
- kind: authentication
  name: Keep Authentication
  slug: keep-md-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Keep Domain Security
  slug: keep-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: keep-md-create-and-test-webhook
  slug: keep-md-create-and-test-webhook
  url: https://artifacts.apis.io/keep-md/skills/keep-md-create-and-test-webhook.md
- name: keep-md-create-readonly-token
  slug: keep-md-create-readonly-token
  url: https://artifacts.apis.io/keep-md/skills/keep-md-create-readonly-token.md
- name: keep-md-create-source
  slug: keep-md-create-source
  url: https://artifacts.apis.io/keep-md/skills/keep-md-create-source.md
- name: keep-md-list-and-fetch-item-content
  slug: keep-md-list-and-fetch-item-content
  url: https://artifacts.apis.io/keep-md/skills/keep-md-list-and-fetch-item-content.md
slug: keep-md
tags:
- Artificial Intelligence
- Productivity
- Knowledge Management
- Markdown
- Automation
website: https://keep.md/
---
