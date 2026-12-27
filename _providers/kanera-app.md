---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 3
  name: Kanera Agentic Access
  operation_count: 183
  slug: kanera-app-agentic-access
  summary_line: 183 operations · 125 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Read audit-style activity for boards so integrations can inspect recent changes.
  name: Kanera Activity API
  slug: kanera-app-activity-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Live "an agent is working on this" sessions on cards. Start a run before multi-step work, heartbeat it during, and finish it with a terminal status; boards show a live chip and card detail keeps the h
  name: Kanera Agent Runs API
  slug: kanera-app-agent-runs-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Upload and read card or note media. Use URLs returned by the API as-is; signed media links should not be constructed manually.
  name: Kanera Attachments API
  slug: kanera-app-attachments-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: The Authentication API from Kanera — 1 operation(s) for authentication.
  name: Kanera Authentication API
  slug: kanera-app-authentication-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage workspace-scoped rules and inspect their retained execution outcomes. Automation administration requires workspace-admin authority.
  name: Kanera Automations API
  slug: kanera-app-automations-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage organisation-member permissions and cross-organisation guest access for boards. Standalone boards use these board-level permissions without exposing their hidden workspace roster.
  name: Kanera Board Access API
  slug: kanera-app-board-access-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Create, open, reorder, update, and remove boards. Remember that lists and custom fields belong to the workspace, not to individual boards.
  name: Kanera Boards API
  slug: kanera-app-boards-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage workspace-scoped labels that can be applied to cards across boards.
  name: Kanera Card Labels API
  slug: kanera-app-card-labels-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Create and update cards, move them through workspace lists, manage checklist data, labels, assignees, completion, and custom field values.
  name: Kanera Cards API
  slug: kanera-app-cards-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Read and write card comments, reactions, and feed items for integration notes or activity sync.
  name: Kanera Comments API
  slug: kanera-app-comments-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage workspace-scoped custom fields that are available on cards across every board in the workspace.
  name: Kanera Custom Fields API
  slug: kanera-app-custom-fields-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Durable mappings between outside-system records and Kanera entities. Use these to make sync jobs idempotent without storing integration metadata in card text.
  name: Kanera External Links API
  slug: kanera-app-external-links-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: 'The connected user''s own watch and reminder state on cards and boards. Watching a card puts its activity in your notification inbox; a reminder notifies you once at a chosen time. Both are private to '
  name: Kanera Following API
  slug: kanera-app-following-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Check whether the public API process is alive before sending integration traffic.
  name: Kanera Health API
  slug: kanera-app-health-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage the shared workflow lists for a workspace. Moving a list changes its position everywhere in that workspace.
  name: Kanera Lists API
  slug: kanera-app-lists-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Read signed media URLs returned by API responses. Treat signed URLs as opaque and short-lived.
  name: Kanera Media API
  slug: kanera-app-media-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Read and manage workspace notes and board notes, including lock/unlock behavior for collaborative editing.
  name: Kanera Notes API
  slug: kanera-app-notes-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: The connected user's private scratchpad pages, which also serve as a personal inbox for quick capture without choosing a board. Requires a personal API key or OAuth connection; workspace-scoped keys r
  name: Kanera Scratchpad API
  slug: kanera-app-scratchpad-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Search accessible live Kanera content. Agent search returns one bounded, typed stream with canonical source links.
  name: Kanera Search API
  slug: kanera-app-search-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Manage board-owned, titled dividers inside a workflow list's mixed card lane, including exact card-or-separator positioning.
  name: Kanera Separators API
  slug: kanera-app-separators-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: 'Configure signed outgoing webhooks from **Workspace Settings -> API**, or manage them here: workspace admins manage every endpoint, and any write-capable credential can register endpoints scoped to it'
  name: Kanera Webhooks API
  slug: kanera-app-webhooks-api
- baseURL: https://api.kanera.app/api/v1
  baseurl_source: declared
  description: Discover workspace-level access and manage workspace membership and boards. Board-only cross-organisation guest access is returned separately by `GET /boards`.
  name: Kanera Workspaces API
  slug: kanera-app-workspaces-api
artifact_total: 40
asyncapis:
- description: ''
  name: Kanera App Webhooks
  slug: kanera-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kanera-app/capabilities/kanera-app-capability-edges.yml
  title: Kanera Business Capability Map
  type: CapabilityMap
  url: capabilities/kanera-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kanera-app/agentic-access/kanera-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kanera-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kanera-app/plans/kanera-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kanera-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/rules/kanera-app-rules.yml
  title: ''
  type: Spectral
  url: rules/kanera-app-rules.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/json-ld/kanera-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kanera-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/kanera-app/vocabulary/kanera-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanera-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kanera-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/asyncapi/kanera-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kanera-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/data-model/kanera-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kanera-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/kanera-app/cli/kanera-app-cli.yml
  title: ''
  type: CLI
  url: cli/kanera-app-cli.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/conventions/kanera-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kanera-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/conventions/kanera-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kanera-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kanera-app/authentication/kanera-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kanera-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/errors/kanera-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kanera-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kanera-app/conformance/kanera-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanera-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanera-app/llms/kanera-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanera-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/kanera-app/well-known/kanera-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanera-app-security.txt
- group: auth
  href: https://artifacts.apis.io/kanera-app/well-known/kanera-app-kanera-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanera-app-kanera-security.txt
- group: agent
  href: https://artifacts.apis.io/kanera-app/well-known/kanera-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kanera-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kanera-app/hosts/kanera-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanera-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanera-app/vendors/kanera-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanera-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/kanera-app/packages/kanera-app-packages.yml
  title: ''
  type: SDKs
  url: packages/kanera-app-packages.yml
- group: build
  href: https://artifacts.apis.io/kanera-app/packages/kanera-app-packages.yml
  title: ''
  type: Packages
  url: packages/kanera-app-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kanera.app/security
- group: start
  title: ''
  type: SignUp
  url: https://board.kanera.app/signup?template=client-onboarding
- group: auth
  href: https://artifacts.apis.io/kanera-app/scopes/kanera-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kanera-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kanera-app/security/kanera-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kanera-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kanera-app/security/kanera-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanera-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kanera.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kanera.app/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kanera.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.kanera.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kanera.app/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.kanera.app/docs/troubleshooting
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happendev/Kanera
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kanera.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kanera.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kanera.app/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kanera.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.kanera.app/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kanera provides a board‑led work management platform that unifies project boards, timelines, and AI‑assisted automation. Teams can view cross‑project boards, import from Trello, ClickUp, Jira, and use AI agents like Claude, ChatGPT, or Codex to update cards via the REST API. The service offers a free tier, paid Pro plans, and self‑hosted Docker deployment under Elastic License 2.0.
image: https://www.kanera.app/assets/og/og-default7.png
json_schemas:
- name: Automation
  property_count: 21
  slug: kanera-app-automation
- name: CreateAutomationBody
  property_count: 15
  slug: kanera-app-create-automation-body
- name: CreateCardBody
  property_count: 14
  slug: kanera-app-create-card-body
- name: CreateWorkspaceBody
  property_count: 13
  slug: kanera-app-create-workspace-body
- name: SetAutomationActionsBody
  property_count: 1
  slug: kanera-app-set-automation-actions-body
- name: UpdateAutomationBody
  property_count: 15
  slug: kanera-app-update-automation-body
jsonld:
- class_count: 120
  name: Kanera App Context
  property_count: 299
  slug: kanera-app-context
layout: provider
modified: '2026-11-13'
name: Kanera
nav: Providers
network: true
overview: 'Kanera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Activity API, Agent Runs API, Attachments API, and 19 more. Tagged areas include Company, Project Management, Collaboration, Artificial Intelligence, and Automation.


  The Kanera catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kanera''s developer surface includes CLI, authentication, signup flow, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: Kanera Plans Pricing
  plan_count: 3
  slug: kanera-app-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Kanera API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 15
  slug: kanera-app-rules
scopes:
- name: Kanera Scopes
  scope_count: 3
  slug: kanera-app-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 56.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.75
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/kanera-app/kanera-app-2026-12-08T222414.png
security:
- kind: authentication
  name: Kanera Authentication
  slug: kanera-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kanera Domain Security
  slug: kanera-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kanera Vulnerability Disclosure
  slug: kanera-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: kanera-app-create-card-with-details
  slug: kanera-app-create-card-with-details
  url: https://artifacts.apis.io/kanera-app/skills/kanera-app-create-card-with-details.md
- name: kanera-app-create-move-archive-list
  slug: kanera-app-create-move-archive-list
  url: https://artifacts.apis.io/kanera-app/skills/kanera-app-create-move-archive-list.md
- name: kanera-app-manage-webhook-endpoint
  slug: kanera-app-manage-webhook-endpoint
  url: https://artifacts.apis.io/kanera-app/skills/kanera-app-manage-webhook-endpoint.md
slug: kanera-app
tags:
- Company
- Project Management
- Collaboration
- Artificial Intelligence
- Automation
website: https://www.kanera.app/
---
