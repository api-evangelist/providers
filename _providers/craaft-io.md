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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 4
  name: craaft Agentic Access
  operation_count: 103
  slug: craaft-io-agentic-access
  summary_line: 103 operations · 62 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Attachments API from craaft — 1 operation(s) for attachments.
  name: craaft Attachments API
  slug: craaft-io-attachments-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Board Templates API from craaft — 1 operation(s) for board templates.
  name: craaft Board Templates API
  slug: craaft-io-board-templates-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Cards API from craaft — 19 operation(s) for cards.
  name: craaft Cards API
  slug: craaft-io-cards-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Checklist API from craaft — 1 operation(s) for checklist.
  name: craaft Checklist API
  slug: craaft-io-checklist-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Columns API from craaft — 2 operation(s) for columns.
  name: craaft Columns API
  slug: craaft-io-columns-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Comments API from craaft — 1 operation(s) for comments.
  name: craaft Comments API
  slug: craaft-io-comments-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Imports API from craaft — 2 operation(s) for imports.
  name: craaft Imports API
  slug: craaft-io-imports-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Invitations API from craaft — 2 operation(s) for invitations.
  name: craaft Invitations API
  slug: craaft-io-invitations-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Me API from craaft — 9 operation(s) for me.
  name: craaft Me API
  slug: craaft-io-me-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Members API from craaft — 2 operation(s) for members.
  name: craaft Members API
  slug: craaft-io-members-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Milestones API from craaft — 1 operation(s) for milestones.
  name: craaft Milestones API
  slug: craaft-io-milestones-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Projects API from craaft — 25 operation(s) for projects.
  name: craaft Projects API
  slug: craaft-io-projects-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Public API from craaft — 2 operation(s) for public.
  name: craaft Public API
  slug: craaft-io-public-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Search API from craaft — 1 operation(s) for search.
  name: craaft Search API
  slug: craaft-io-search-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Users API from craaft — 1 operation(s) for users.
  name: craaft Users API
  slug: craaft-io-users-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Version API from craaft — 1 operation(s) for version.
  name: craaft Version API
  slug: craaft-io-version-api
- baseURL: https://craaft.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from craaft — 1 operation(s) for webhooks.
  name: craaft Webhooks API
  slug: craaft-io-webhooks-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/craaft-io/capabilities/craaft-io-capability-edges.yml
  title: craaft Business Capability Map
  type: CapabilityMap
  url: capabilities/craaft-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/craaft-io/agentic-access/craaft-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/craaft-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/craaft-io/rate-limits/craaft-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/craaft-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/craaft-io/plans/craaft-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craaft-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/rules/craaft-io-rules.yml
  title: ''
  type: Spectral
  url: rules/craaft-io-rules.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/json-ld/craaft-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/craaft-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/craaft-io/vocabulary/craaft-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/craaft-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/craaft-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/data-model/craaft-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/craaft-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/craaft-io/changelog/craaft-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/craaft-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/conventions/craaft-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craaft-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://craaft.io/security
- group: auth
  href: https://artifacts.apis.io/craaft-io/scopes/craaft-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/craaft-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/lifecycle/craaft-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/craaft-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/errors/craaft-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craaft-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/craaft-io/conformance/craaft-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craaft-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/craaft-io/overlays/craaft-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/craaft-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/craaft-io/llms/craaft-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craaft-io-llms.txt
- group: build
  href: https://artifacts.apis.io/craaft-io/mcp/craaft-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/craaft-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/craaft-io/well-known/craaft-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craaft-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/craaft-io/hosts/craaft-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craaft-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/craaft-io/integrations/craaft-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/craaft-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/craaft-io/packages/craaft-io-packages.yml
  title: ''
  type: SDKs
  url: packages/craaft-io-packages.yml
- group: build
  href: https://artifacts.apis.io/craaft-io/packages/craaft-io-packages.yml
  title: ''
  type: Packages
  url: packages/craaft-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/craaft-io/authentication/craaft-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craaft-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://craaft.io/
- group: docs
  title: ''
  type: Documentation
  url: https://craaft.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://craaft.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://craaft.io/docs#dx-start
- group: other
  title: ''
  type: Features
  url: https://craaft.io/features
- group: agent
  title: ''
  type: MCPServer
  url: https://craaft.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://craaft.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://craaft.io/updates
- group: auth
  title: ''
  type: Security
  url: https://craaft.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/craaft
- group: start
  title: ''
  type: SignUp
  url: https://craaft.io/register
- group: start
  title: ''
  type: Login
  url: https://craaft.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craaft.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craaft.io/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://craaft.io/refunds
- group: operate
  title: ''
  type: Support
  url: mailto:support@craaft.io
- group: auth
  href: https://artifacts.apis.io/craaft-io/security/craaft-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/craaft-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/craaft-io/security/craaft-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craaft-io-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/craaft-io/terms/craaft-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/craaft-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/craaft-io/privacy/craaft-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craaft-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/craaft-io/eligibility/craaft-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/craaft-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/craaft-io/ai-preferences/craaft-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/craaft-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/craaft-io/data-license/craaft-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/craaft-io-data-license.yml
created: '2026-11-04'
description: 'craaft (craaft.io) is a simple kanban task-management tool built for both people and AI agents: teams drag cards across one board while agents such as Claude, Claude Code and Cursor work the same board through an MCP server or a JSON REST API covering projects, columns, cards, comments, checklists, milestones, members, search and export. The OpenAPI spec is public at /openapi.yaml, first-party SDKs exist for Python, TypeScript and PHP, and API and MCP access are included on every plan, including a Free tier of 3 projects.'
image: https://craaft.io/og-image.png
json_schemas:
- name: BoardActivity
  property_count: 16
  slug: craaft-io-board-activity
- name: BoardTemplate
  property_count: 4
  slug: craaft-io-board-template
- name: Card
  property_count: 22
  slug: craaft-io-card
- name: ChecklistItem
  property_count: 7
  slug: craaft-io-checklist-item
- name: Column
  property_count: 7
  slug: craaft-io-column
- name: Comment
  property_count: 6
  slug: craaft-io-comment
- name: ImportPreview
  property_count: 8
  slug: craaft-io-import-preview
- name: InvitationCreate
  property_count: 3
  slug: craaft-io-invitation-create
- name: Invitation
  property_count: 8
  slug: craaft-io-invitation
- name: Member
  property_count: 7
  slug: craaft-io-member
- name: Milestone
  property_count: 7
  slug: craaft-io-milestone
- name: ProjectExport
  property_count: 5
  slug: craaft-io-project-export
- name: Project
  property_count: 27
  slug: craaft-io-project
- name: PublicBoard
  property_count: 3
  slug: craaft-io-public-board
- name: SearchResult
  property_count: 9
  slug: craaft-io-search-result
- name: User
  property_count: 14
  slug: craaft-io-user
- name: VersionInfo
  property_count: 3
  slug: craaft-io-version-info
- name: WebhookSubscription
  property_count: 10
  slug: craaft-io-webhook-subscription
jsonld:
- class_count: 44
  name: Craaft Io Context
  property_count: 169
  slug: craaft-io-context
layout: provider
mcp_servers:
- description: ''
  name: craaft MCP Server
  slug: mcp
modified: '2026-11-04'
name: craaft
nav: Providers
network: true
overview: 'craaft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Attachments API, Board Templates API, Cards API, and 14 more. Tagged areas include Company, Task Management, Kanban, Project Management, and Productivity.


  The craaft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  craaft''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 41 more developer resources.'
plans:
- name: craaft Plans Pricing
  plan_count: 3
  slug: craaft-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: craaft Rate Limits
  slug: craaft-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: craaft API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 5
  slug: craaft-io-rules
scopes:
- name: craaft Scopes
  scope_count: 1
  slug: craaft-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.08
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 70.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: craaft Authentication
  slug: craaft-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: craaft Domain Security
  slug: craaft-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: craaft Trust Center
  slug: craaft-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: craaft-api
  slug: craaft-api
slug: craaft-io
tags:
- Company
- Task Management
- Kanban
- Project Management
- Productivity
- AI Agents
- MCP
- REST API
- Collaboration
website: https://craaft.io/
---
