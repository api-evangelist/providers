---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Mem Agentic Access
  operation_count: 64
  slug: mem-agentic-access
  summary_line: 64 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.mem.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The CoreApi__service-info API from Mem — 1 operation(s) for coreapi__service-info.
  name: Mem CoreApi__service-info API
  phrasing_intents:
  - id: get_service_info_v1_service_info_get
    intent: Get Mem service info
    question: What is the current version and status of the Mem service?
  phrasing_ops: 1
  slug: mem-coreapi-service-info-api
- baseURL: https://api.mem.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The external API from Mem — 53 operation(s) for external.
  name: Mem External API
  phrasing_intents:
  - id: getPublicClientOpenApiJson
    intent: Get the public client OpenAPI JSON schema
    question: Where is the OpenAPI JSON schema for the public client API?
  - id: getPublicClientOpenApiYaml
    intent: Get the public client OpenAPI YAML schema
    question: Where is the public client OpenAPI YAML schema?
  - id: app_src_api_routes_external_v0_views_root
    intent: Get the public client root
    question: What does the public client root endpoint return?
  - id: app_src_api_routes_external_v0_views_create_mem
    intent: Create a Mem
    question: How do I create a Mem from raw content?
  - id: app_src_api_routes_external_v0_views_append_mem
    intent: Append to an existing Mem
    question: How do I add more content to a Mem I already created?
  - id: app_src_api_routes_external_v0_views_batch_create_mems
    intent: Create many Mems at once
    question: Can I create several Mems in one request?
  - id: app_src_api_routes_external_v1_mem_it_views_mem_it
    intent: Remember something with Mem It
    question: How do I remember a web page or email with Mem?
  - id: app_src_api_routes_external_v1_notes_views_create_note
    intent: Create a note
    question: How do I create a note from a Markdown block?
  phrasing_ops: 63
  slug: mem-external-api
artifact_total: 17
collections:
- collection_type: open
  name: Mem Public Client CoreApi__service-info API
  slug: open-mem-coreapi-service-info-api
- collection_type: open
  name: Mem Public Client CoreApi__service-info external API
  slug: open-mem-external-api
- collection_type: open
  name: Mem Public Client CoreApi__service-info external-v0 API
  slug: open-mem-external-v0-api
- collection_type: open
  name: Mem Public Client CoreApi__service-info external-v1 API
  slug: open-mem-external-v1-api
- collection_type: open
  name: Mem Public Client CoreApi__service-info external-v2 API
  slug: open-mem-external-v2-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.mem.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mem.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mem.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mem.ai/api-reference/overview/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mem.ai/guides/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://get.mem.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://help.mem.ai
- group: operate
  title: ''
  type: Community
  url: https://get.mem.ai/slack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mem-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://mem.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mem.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mem.ai/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mem.ai/pages/privacy
- group: auth
  title: ''
  type: Security
  url: https://mem.ai/pages/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mem.ai/
- group: docs
  href: https://artifacts.apis.io/mem/openapi/_original/mem-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/mem-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/mem/mcp/mem-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mem-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mem/llms/mem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mem-llms.txt
- group: agent
  href: https://artifacts.apis.io/mem/well-known/mem-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mem-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mem/authentication/mem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mem-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mem/scopes/mem-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mem-scopes.yml
- group: agent
  href: https://artifacts.apis.io/mem/agentic-access/mem-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mem-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mem/security/mem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mem-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mem/conventions/mem-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mem-conventions.yml
- group: design
  href: https://artifacts.apis.io/mem/conventions/mem-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mem-conventions.yml
- group: operate
  href: https://artifacts.apis.io/mem/rate-limits/mem-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mem-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/mem/changelog/mem-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mem-changelog.yml
- group: design
  href: https://artifacts.apis.io/mem/lifecycle/mem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mem-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mem/errors/mem-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mem-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mem/conformance/mem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mem-conformance.yml
- group: design
  href: https://artifacts.apis.io/mem/data-model/mem-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mem-data-model.yml
- group: other
  href: https://artifacts.apis.io/mem/overlays/mem-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mem-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mem/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mem/compliance/mem-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mem-compliance.yml
created: '2026-07-17'
description: Mem is an AI-native note-taking and knowledge workspace that captures notes, meetings, and ideas and keeps them instantly searchable and discoverable. It pairs a Workspace (notes, collections, projects, calendar, meeting transcription) with an Agent that tracks priorities and surfaces timely reminders. Mem exposes a REST API (the Mem Public Client API at https://api.mem.ai) for creating, reading, searching, and organizing notes and collections, plus semantic search, attachments, audio recordings, calendar, sessions, and tasks. It also ships an official hosted Model Context Protocol (MCP) server so AI tools like Claude, ChatGPT, and CLI agents can work with a user's Mem knowledge natively over OAuth. Mem is backed by a16z.
image: https://storage.googleapis.com/mem-public-assets/sq-f.jpg
layout: provider
mcp_servers:
- description: Mem ships an official hosted, remote MCP server that gives AI tools secure OAuth-authenticated access to a user's Mem notes and collections. The docs state it exposes 23 tools for reading, creating, s
  name: Mem MCP
  slug: mem-mcp
modified: '2026-07-20'
name: Mem
nav: Providers
network: true
overview: 'Mem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: CoreApi__service-info API and External API. Tagged areas include Company, Notes, Knowledge Management, Productivity, and Artificial Intelligence.


  The Mem catalog on APIs.io includes 1 Spectral governance ruleset.


  Mem''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 27 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 4
  name: Mem Rate Limits
  slug: mem-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Mem API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 14
  slug: mem-rules
scopes:
- name: Mem Scopes
  scope_count: 4
  slug: mem-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 15.1
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mem/mem-2026-08-07T172453.png
security:
- kind: authentication
  name: Mem Authentication
  slug: mem-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Mem Domain Security
  slug: mem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Capture a note and file it into a collection
  slug: mem-capture-and-organize-note
  url: https://artifacts.apis.io/mem/skills/mem-capture-and-organize-note.md
- name: Capture anything with Mem It (asynchronous intelligent save)
  slug: mem-it-capture
  url: https://artifacts.apis.io/mem/skills/mem-it-capture.md
- name: Search and retrieve notes with semantic + attachment context
  slug: mem-search-and-retrieve
  url: https://artifacts.apis.io/mem/skills/mem-search-and-retrieve.md
slug: mem
tags:
- Company
- Notes
- Knowledge Management
- Productivity
- Artificial Intelligence
- Note Taking
- Search
- MCP
- Agents
- Meetings
website: https://www.mem.ai/
---
