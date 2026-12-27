---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jurnie Agentic Access
  operation_count: 6
  slug: jurnie-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets Claude, ChatGPT, Cursor, Codex and other MCP clients read a user's meetings, summaries, transcripts, teamspaces and memory, search the help center, and ma
  name: Jurnie MCP Server
  slug: jurnie-mcp-server
- baseURL: https://app.jurnie.io
  baseurl_source: declared
  description: The meetings API from Jurnie, for meetings.
  name: Jurnie Meetings API
  slug: jurnie-io-meetings-api
- baseURL: https://app.jurnie.io
  baseurl_source: declared
  description: The memory API from Jurnie, for memory.
  name: Jurnie Memory API
  slug: jurnie-io-memory-api
- baseURL: https://app.jurnie.io
  baseurl_source: declared
  description: The teamspaces API from Jurnie, for teamspaces.
  name: Jurnie Teamspaces API
  slug: jurnie-io-teamspaces-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/jurnie-io/agentic-access/jurnie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jurnie-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jurnie-io/rate-limits/jurnie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jurnie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jurnie-io/plans/jurnie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jurnie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/rules/jurnie-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jurnie-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/json-ld/jurnie-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jurnie-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jurnie-io/vocabulary/jurnie-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jurnie-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jurnie-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/data-model/jurnie-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jurnie-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jurnie-io/changelog/jurnie-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jurnie-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/conventions/jurnie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jurnie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jurnie-io/scopes/jurnie-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jurnie-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/jurnie-io/lifecycle/jurnie-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jurnie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/lifecycle/jurnie-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jurnie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/errors/jurnie-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jurnie-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jurnie-io/conformance/jurnie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jurnie-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/jurnie-io/overlays/jurnie-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jurnie-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jurnie-io/llms/jurnie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jurnie-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/jurnie-io/well-known/jurnie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jurnie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jurnie-io/hosts/jurnie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jurnie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jurnie-io/integrations/jurnie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jurnie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jurnie-io/vendors/jurnie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jurnie-io-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://jurnie.ai/use-cases/management
- group: auth
  href: https://artifacts.apis.io/jurnie-io/authentication/jurnie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jurnie-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jurnie-io/security/jurnie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jurnie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jurnie.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://jurnie.ai/help/api-keys
- group: agent
  title: ''
  type: MCPServer
  url: https://jurnie.ai/help/mcp-connector
- group: operate
  title: ''
  type: HelpCenter
  url: https://jurnie.ai/help
- group: build
  title: ''
  type: Integrations
  url: https://jurnie.ai/help/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://jurnie.ai/#pricing
- group: agent
  title: ''
  type: LLMsTxt
  url: https://jurnie.ai/llms.txt
- group: auth
  title: ''
  type: Security
  url: https://jurnie.ai/security
- group: start
  title: ''
  type: SignUp
  url: https://app.jurnie.ai/register/
- group: start
  title: ''
  type: Login
  url: https://app.jurnie.ai/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jurnie.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jurnie.ai/en/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://jurnie.ai/Jurnie_Data_Processing_Agreement.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jurnie
- group: other
  title: ''
  type: Email
  url: mailto:hello@jurnie.ai
created: '2026-12-25'
description: Jurnie (Jurnie ApS, Copenhagen, Denmark) is an EU-hosted AI meeting assistant with memory and agents. It captures online meetings from desktop audio without a bot, in-person meetings on mobile, phone calls and optional meeting bots, writes summaries in a team's own templates, keeps a running record of every client, person and project, and lets agents draft follow-up emails, CRM updates and Jira issues for approval. Developers can connect Jurnie to Claude, ChatGPT, Cursor and other tools through a remote MCP connector, and read meetings, summaries and transcripts through a read-only API with API keys and webhooks. The jurnie.io domain redirects to jurnie.ai.
image: https://jurnie.ai/brand/jurnie-logo.png
json_schemas:
- name: MeetingSummary
  property_count: 4
  slug: jurnie-io-meeting-summary
- name: MeetingTranscript
  property_count: 2
  slug: jurnie-io-meeting-transcript
- name: PaginatedMeetingListItemList
  property_count: 3
  slug: jurnie-io-paginated-meeting-list-item-list
- name: PaginatedMemoryClaimList
  property_count: 3
  slug: jurnie-io-paginated-memory-claim-list
- name: PaginatedMemoryEntityList
  property_count: 3
  slug: jurnie-io-paginated-memory-entity-list
- name: Teamspace
  property_count: 4
  slug: jurnie-io-teamspace
jsonld:
- class_count: 21
  name: Jurnie Io Context
  property_count: 39
  slug: jurnie-io-context
layout: provider
mcp_servers:
- description: ''
  name: Jurnie MCP Server
  slug: mcp-connector
- description: Remote MCP server at app.jurnie.io over streamable HTTP requiring OAuth.
  name: Jurnie MCP Server
  slug: ai-jurnie-jurnie
modified: '2026-12-25'
name: Jurnie
nav: Providers
network: true
overview: 'Jurnie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Meetings API, Memory API, Teamspaces API, and 1 more. Tagged areas include Company, Meetings, Meeting Notes, Transcription, and Artificial Intelligence.


  The Jurnie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jurnie''s developer surface includes changelog, authentication, documentation, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Jurnie Plans Pricing
  plan_count: 3
  slug: jurnie-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Jurnie Rate Limits
  slug: jurnie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Jurnie API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: jurnie-io-rules
scopes:
- name: Jurnie Scopes
  scope_count: 2
  slug: jurnie-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 53.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 27.3
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Jurnie Authentication
  slug: jurnie-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Jurnie Domain Security
  slug: jurnie-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: find-and-read-a-meeting
  slug: jurnie-io-find-and-read-a-meeting
  url: https://artifacts.apis.io/jurnie-io/skills/jurnie-io-find-and-read-a-meeting.md
- name: sync-team-meeting-summaries
  slug: jurnie-io-sync-team-meeting-summaries
  url: https://artifacts.apis.io/jurnie-io/skills/jurnie-io-sync-team-meeting-summaries.md
- name: trace-an-entity-across-meetings
  slug: jurnie-io-trace-an-entity-across-meetings
  url: https://artifacts.apis.io/jurnie-io/skills/jurnie-io-trace-an-entity-across-meetings.md
slug: jurnie-io
tags:
- Company
- Meetings
- Meeting Notes
- Transcription
- Artificial Intelligence
- AI Agents
- MCP
- Productivity
- CRM
website: https://jurnie.ai/
---
