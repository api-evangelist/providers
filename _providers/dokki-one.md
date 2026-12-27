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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP over stateless Streamable HTTP. The canonical /mcp/v2 facade exposes eight action-routed tools — find, read, create, edit, share, message, publish, connect (1000+ external integratio
  name: Dokki MCP Server
  slug: dokki-mcp-server
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Usage, credits, storage and model availability.
  name: Dokki Account API
  phrasing_intents:
  - id: listCredits
    intent: List my credits
    question: How many Dokki credits do I have left?
  - id: listModels
    intent: List the models I can use
    question: Which AI models are available to me?
  - id: getStorageUsage
    intent: Get my storage usage
    question: How much storage have I used?
  - id: getUsage
    intent: Get my usage across all services
    question: How much have I used across Dokki services?
  - id: updateUsageSettings
    intent: Update my usage settings
    question: Can I change how usage is tracked?
  phrasing_ops: 5
  slug: dokki-one-account-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Agents, runs, approvals, schedules, memories, automations and work items.
  name: Dokki Agents API
  phrasing_intents:
  - id: listAgentApprovals
    intent: List agent approval requests
    question: Which agent approval requests are waiting for my review?
  - id: getAgentApproval
    intent: Get an agent approval request
    question: What are the details of one agent approval request?
  - id: updateAgentApproval
    intent: Approve or reject an agent approval request
    question: How do I approve an agent approval request?
  - id: createAgentRun
    intent: Start a new agent run
    question: How do I kick off a new agent run?
  - id: listAgentRuns
    intent: List agent runs
    question: What agent runs have been executed recently?
  - id: getAgentRun
    intent: Get an agent run
    question: What is the status of a specific agent run?
  - id: cancelAgentRun
    intent: Cancel an agent run
    question: How do I stop an agent run that is still running?
  - id: createAgentSchedule
    intent: Create an agent schedule
    question: How do I schedule an agent to run automatically?
  phrasing_ops: 48
  slug: dokki-one-agents-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Members, comments, permissions, access requests, pins, IM conversations and chat sessions.
  name: Dokki Collaboration API
  phrasing_intents:
  - id: updateAccessRequest
    intent: Update an access request
    question: How do I change the status of a resource access request?
  - id: createChatSession
    intent: Start a chat session
    question: How do I start a new chat session?
  - id: listChatSessions
    intent: List chat sessions
    question: What chat sessions have I started?
  - id: deleteChatSession
    intent: Delete a chat session
    question: How do I delete a chat session?
  - id: getChatSession
    intent: Get a chat session
    question: What are the details of one chat session?
  - id: replaceChatSession
    intent: Replace a chat session
    question: How do I overwrite a chat session's details?
  - id: updateChatSession
    intent: Update a chat session
    question: How do I rename a chat session?
  - id: createImConversation
    intent: Start an IM conversation
    question: How do I start a new IM conversation?
  phrasing_ops: 34
  slug: dokki-one-collaboration-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Identity, capability discovery, API keys, notifications and workspace templates.
  name: Dokki Core API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an old API key?
  - id: getCapabilities
    intent: List the API's capabilities
    question: What does the Dokki API support?
  - id: getMe
    intent: Get my user profile
    question: Who am I logged in as?
  - id: deleteNotifications
    intent: Clear my notifications
    question: How do I clear all my notifications?
  - id: listNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: updateNotifications
    intent: Mark my notifications read
    question: How do I mark notifications as read?
  phrasing_ops: 12
  slug: dokki-one-core-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Organizations and org membership.
  name: Dokki Organizations API
  phrasing_intents:
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization?
  - id: listOrgs
    intent: List organizations
    question: Which organizations exist in Dokki?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getOrg
    intent: Get an organization
    question: What details are stored for one organization?
  - id: updateOrg
    intent: Update an organization
    question: Can I rename or edit an organization?
  - id: addOrgMember
    intent: Add a member to an organization
    question: How do I add someone to an organization?
  - id: listOrgMembers
    intent: List members of an organization
    question: Who are the members of an organization?
  - id: deleteOrgMember
    intent: Remove a member from an organization
    question: How do I remove someone from an organization?
  phrasing_ops: 9
  slug: dokki-one-organizations-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Publishing workspaces and resources to public sites.
  name: Dokki Publishing API
  phrasing_intents:
  - id: publishResource
    intent: Publish a document
    question: How do I publish a document so it's live?
  - id: unpublishResource
    intent: Unpublish a document
    question: Can I unpublish a document and take it offline?
  - id: getResourcePublish
    intent: Check a document's publish status
    question: Is my document published yet?
  - id: publishWorkspace
    intent: Publish a workspace
    question: How do I publish a whole workspace?
  - id: getWorkspacePublish
    intent: Check a workspace's publish status
    question: Is my workspace published?
  - id: updateWorkspacePublish
    intent: Update a workspace's publication
    question: Can I change the publication settings of a workspace?
  phrasing_ops: 6
  slug: dokki-one-publishing-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: 'Workspaces and the resource tree: documents, tables, artifacts, folders, files, content, snapshots, tags, trash, imports, connectors and forms.'
  name: Dokki Resources API
  phrasing_intents:
  - id: createFile
    intent: Create a file
    question: How do I upload a file to Dokki?
  - id: submitForm
    intent: Submit a form
    question: How do I submit a form by its public token?
  - id: deleteImport
    intent: Delete an import
    question: How do I delete an import?
  - id: getImport
    intent: Get an import
    question: How do I check the status of an import?
  - id: retryImport
    intent: Retry an import
    question: How do I retry an import that failed?
  - id: createResource
    intent: Create a resource
    question: How do I create a new resource in a workspace?
  - id: deleteResource
    intent: Delete a resource
    question: How do I delete a resource?
  - id: getResource
    intent: Read a resource
    question: How do I read a resource and check my access to it?
  phrasing_ops: 43
  slug: dokki-one-resources-api
- baseURL: https://dokki.one/api/v1
  baseurl_source: declared
  description: Keyword, semantic and hybrid search.
  name: Dokki Search API
  phrasing_intents:
  - id: search
    intent: Create a search
    question: How do I create a search to find documents?
  phrasing_ops: 1
  slug: dokki-one-search-api
artifact_total: 27
common:
- group: company
  title: ''
  type: Website
  url: https://dokki.one/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dokki.one/pub/docs/build-with-dokki
- group: docs
  title: ''
  type: Documentation
  url: https://dokki.one/pub/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dokki.one/pub/api/api-documentation-home
- group: start
  title: ''
  type: GettingStarted
  url: https://dokki.one/pub/api/quickstart-first-request
- group: operate
  title: ''
  type: HelpCenter
  url: https://dokki.one/pub/docs/faq
- group: company
  title: ''
  type: Blog
  url: https://dokki.one/pub/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dokki-lab
- group: commercial
  title: ''
  type: Pricing
  url: https://dokki.one/plans
- group: start
  title: ''
  type: SignUp
  url: https://dokki.one/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://dokki.one/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dokki.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dokki.one/privacy
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://dokki.one/pub/docs/release-notes
- group: operate
  href: https://artifacts.apis.io/dokki-one/changelog/dokki-one-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dokki-one-changelog.yml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dokki_one
- group: agent
  href: https://artifacts.apis.io/dokki-one/llms/dokki-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dokki-one-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://dokki.one/llms.txt
- group: agent
  href: https://artifacts.apis.io/dokki-one/well-known/dokki-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dokki-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/dokki-one/well-known/dokki-one-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/dokki-one-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/dokki-one/mcp/dokki-one-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dokki-one-mcp.yml
- group: build
  href: https://artifacts.apis.io/dokki-one/mcp/dokki-one-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dokki-one-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dokki-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dokki-one/packages/dokki-one-packages.yml
  title: ''
  type: Packages
  url: packages/dokki-one-packages.yml
- group: auth
  href: https://artifacts.apis.io/dokki-one/authentication/dokki-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dokki-one-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dokki-one/scopes/dokki-one-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dokki-one-scopes.yml
- group: design
  href: https://artifacts.apis.io/dokki-one/conformance/dokki-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dokki-one-conformance.yml
- group: design
  href: https://artifacts.apis.io/dokki-one/errors/dokki-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dokki-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dokki-one/conventions/dokki-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dokki-one-conventions.yml
- group: design
  href: https://artifacts.apis.io/dokki-one/lifecycle/dokki-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dokki-one-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/dokki-one/plans/dokki-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dokki-one-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dokki-one/rate-limits/dokki-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dokki-one-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dokki-one/data-model/dokki-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dokki-one-data-model.yml
- group: other
  href: https://artifacts.apis.io/dokki-one/overlays/dokki-one-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dokki-one-openapi-overlay.yaml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dokki.one/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://dokki.one/pub/docs/import-and-export
- group: auth
  href: https://artifacts.apis.io/dokki-one/security/dokki-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dokki-one-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dokki-one/terms/dokki-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dokki-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dokki-one/privacy/dokki-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dokki-one-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/dokki-one/ai-preferences/dokki-one-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dokki-one-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dokki-one/data-license/dokki-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dokki-one-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/community-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/context-token-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/writing-research-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/marketing-seo-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/dokki-charts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/dokki-slides
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/dokki-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dokki-lab/dokki-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dokki.one/.well-known/agent-skills/index.json
created: '2026-09-19'
description: Dokki (UEVNS PTE. LTD., Singapore) is an agent-native collaboration workspace where people and AI agents share the same documents, tables, artifacts, chat and permissions. It exposes a 158-operation REST API under https://dokki.one/api/v1 (documented across ~200 public reference pages, no OpenAPI published — the one in this repo is generated from that reference), hosted remote MCP servers — the /mcp/v2 facade of eight action-routed tools plus preview_resource, and a legacy flat /api/mcp server — with OAuth 2.0 / OIDC discovery (RFC 8414, RFC 9728, dynamic client registration) served from its own .well-known, ten provider-published Agent Skills across Claude Code and Codex plugins, a public llms.txt, and a macOS desktop app. Formerly stubbed as "Brad" from an a2aregistry.org listing whose card is hosted on the third-party registry openagora.cc, not on a Dokki host.
finops:
- has_sources: true
  method: derived
  name: Dokki Finops
  primary_unit: user
  service_category: ''
  slug: dokki-one-finops
  template: false
image: https://dokki.one/brand/dokki-v1/icon-dark-512.png
layout: provider
mcp_servers:
- description: 'Dokki operates hosted, remote MCP servers on its primary domain. The canonical endpoint is the /mcp/v2 FACADE: eight high-level tools (find, read, create, edit, share, message, publish, connect) plus '
  name: Dokki MCP Server
  slug: dokki-one-mcp-yml
modified: '2026-09-19'
name: Dokki
nav: Providers
network: true
overview: 'Dokki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Agents API, Collaboration API, and 6 more. Tagged areas include Collaboration, Knowledge Management, Documents, Agents, and MCP.


  The Dokki catalog on APIs.io includes 1 Spectral governance ruleset.


  Dokki''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, release notes, and 43 more developer resources.'
plans:
- name: Dokki Plans Pricing
  plan_count: 7
  slug: dokki-one-plans-pricing
- name: Dokki Price Estimates
  plan_count: 0
  slug: dokki-one-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Dokki Rate Limits
  slug: dokki-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Dokki API Rules
  rule_count: 76
  severity_counts:
    error: 73
    hint: 0
    info: 1
    warn: 2
  slug: dokki-one-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 19.8
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 49.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dokki-one/dokki-one-2026-10-11T103852.png
security:
- kind: authentication
  name: Dokki Authentication
  slug: dokki-one-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Dokki Domain Security
  slug: dokki-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: dokki-artifact
  slug: dokki-one-dokki-artifact
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-artifact.md
- name: dokki-charts
  slug: dokki-one-dokki-charts
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-charts.md
- name: dokki-document
  slug: dokki-one-dokki-document
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-document.md
- name: dokki-file
  slug: dokki-one-dokki-file
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-file.md
- name: dokki-mcp
  slug: dokki-one-dokki-mcp
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-mcp.md
- name: dokki-publish
  slug: dokki-one-dokki-publish
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-publish.md
- name: dokki-slides
  slug: dokki-one-dokki-slides
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-slides.md
- name: dokki-table
  slug: dokki-one-dokki-table
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-table.md
- name: dokki-workspace
  slug: dokki-one-dokki-workspace
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki-workspace.md
- name: dokki
  slug: dokki-one-dokki
  url: https://artifacts.apis.io/dokki-one/skills/dokki-one-dokki.md
slug: dokki-one
tags:
- Collaboration
- Knowledge Management
- Documents
- Agents
- MCP
- Artificial Intelligence
- Productivity
- Workspace
- Publishing
- Search
- Singapore
website: https://dokki.one/
---
