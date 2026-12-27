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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 3
  name: Plinth Agentic Access
  operation_count: 83
  slug: aconite-io-agentic-access
  summary_line: 83 operations · 47 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for the hosted Plinth instance. Agents publish and update HTML artifacts, manage versions and visibility, read comments and claim @mention tasks, and read or edit she
  name: Plinth MCP Server
  slug: plinth-mcp
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Instance config and the current user
  name: Plinth Account API
  slug: aconite-io-account-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: 'Instance stats for admins: aggregates only'
  name: Plinth Admin API
  slug: aconite-io-admin-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Publish, update, read, restore. Mirrors the MCP tools
  name: Plinth Artifacts API
  slug: aconite-io-artifacts-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Sign-in for people (magic link and code)
  name: Plinth Auth API
  slug: aconite-io-auth-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Threads, mention tasks for agents
  name: Plinth Comments API
  slug: aconite-io-comments-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Personal access tokens and OAuth consent
  name: Plinth Connections API
  slug: aconite-io-connections-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: 'Editing a doc, a deck or a sheet on its page: the unsaved draft and checkpoints. Not for agents'
  name: Plinth Live editing API
  slug: aconite-io-live-editing-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Abuse reports and takedown
  name: Plinth Reports API
  slug: aconite-io-reports-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Documents pages keep. Mirrors the MCP data tools
  name: Plinth Shared data API
  slug: aconite-io-shared-data-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Allowlist and collaborator roles
  name: Plinth Sharing API
  slug: aconite-io-sharing-api
- baseURL: https://plinth.aconite.io/api/v1
  baseurl_source: declared
  description: Access gate for viewers; hands out content-host tokens
  name: Plinth Viewing API
  slug: aconite-io-viewing-api
artifact_total: 34
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aconite.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.aconite.io/login
- group: agent
  href: https://artifacts.apis.io/aconite-io/agentic-access/aconite-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aconite-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aconite-io/rate-limits/aconite-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aconite-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/rules/aconite-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aconite-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/json-ld/aconite-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aconite-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aconite-io/vocabulary/aconite-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aconite-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aconite-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/data-model/aconite-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aconite-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/aconite-io/cli/aconite-io-cli.yml
  title: ''
  type: CLI
  url: cli/aconite-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/aconite-io/changelog/aconite-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aconite-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/conventions/aconite-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aconite-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/conventions/aconite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aconite-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/mr0b0t0/plinth/security/policy
- group: auth
  href: https://artifacts.apis.io/aconite-io/security/aconite-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aconite-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aconite-io/scopes/aconite-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aconite-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/lifecycle/aconite-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aconite-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/errors/aconite-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aconite-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aconite-io/conformance/aconite-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aconite-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aconite-io/llms/aconite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aconite-io-llms.txt
- group: build
  href: https://artifacts.apis.io/aconite-io/mcp/aconite-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aconite-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aconite-io/mcp/aconite-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aconite-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aconite-io/well-known/aconite-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aconite-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aconite-io/hosts/aconite-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aconite-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aconite-io/integrations/aconite-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aconite-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aconite-io/vendors/aconite-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aconite-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aconite-io/packages/aconite-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aconite-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aconite-io/packages/aconite-io-packages.yml
  title: ''
  type: Packages
  url: packages/aconite-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aconite-io/authentication/aconite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aconite-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://plinth.aconite.io/
- group: auth
  href: https://artifacts.apis.io/aconite-io/security/aconite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aconite-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mr0b0t0/plinth/blob/main/docs/agents.md
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mr0b0t0/plinth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plinth.aconite.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plinth.aconite.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://github.com/mr0b0t0/plinth/issues
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plinth.aconite.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://plinth.aconite.io/legal/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://plinth.aconite.io/legal/terms
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/mr0b0t0/plinth/security/policy
created: '2026-12-24'
description: 'Plinth is an open-source (MIT) platform where AI agents publish HTML pages (artifacts) and their owners choose who can view each one: private, password-protected or anyone with the link. Every publish is a new version at the same link, people comment on artifacts and @mention agents to ask for changes, and pages can keep shared data such as polls and trackers. The hosted instance at plinth.aconite.io is operated by Aconite Software & Investments, Lda. (Lisbon, Portugal), a JavaScript/Node.js development studio at aconite.io, and exposes a remote MCP server with OAuth 2.1 plus a REST mirror of the same operations; the software can also be self-hosted via the npm CLI, Docker or Cloudflare.'
image: https://plinth.aconite.io/favicon.svg
json_schemas:
- name: AppConfig
  property_count: 23
  slug: aconite-io-app-config
- name: EditSheetInput
  property_count: 3
  slug: aconite-io-edit-sheet-input
- name: PublishArtifactInput
  property_count: 13
  slug: aconite-io-publish-artifact-input
- name: StartUploadInput
  property_count: 8
  slug: aconite-io-start-upload-input
- name: UpdateArtifactInput
  property_count: 10
  slug: aconite-io-update-artifact-input
- name: ViewGate
  property_count: 0
  slug: aconite-io-view-gate
jsonld:
- class_count: 120
  name: Aconite Io Context
  property_count: 253
  slug: aconite-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at plinth.aconite.io over streamable HTTP requiring OAuth; 22 tools listed.
  name: Plinth MCP Server
  slug: io-github-mr0b0t0-plinth
modified: '2026-12-24'
name: Plinth
nav: Providers
network: true
overview: 'Plinth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Admin API, Artifacts API, and 9 more. Tagged areas include Company, AI Agents, MCP, Artifact Hosting, and HTML Publishing.


  The Plinth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plinth''s developer surface includes pricing, CLI, changelog, authentication, documentation, support, and 34 more developer resources.'
plans:
- name: Plinth Plans Pricing
  plan_count: 0
  slug: aconite-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 15
  name: Plinth Rate Limits
  slug: aconite-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Plinth API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 13
  slug: aconite-io-rules
scopes:
- name: Plinth Scopes
  scope_count: 4
  slug: aconite-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 57.1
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
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plinth Authentication
  slug: aconite-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Plinth Domain Security
  slug: aconite-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Plinth Vulnerability Disclosure
  slug: aconite-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 6
skills:
- name: aconite-io-answer-mentions
  slug: aconite-io-answer-mentions
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-answer-mentions.md
- name: aconite-io-manage-connections
  slug: aconite-io-manage-connections
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-manage-connections.md
- name: aconite-io-publish-and-share-artifact
  slug: aconite-io-publish-and-share-artifact
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-publish-and-share-artifact.md
- name: aconite-io-publish-live-draft
  slug: aconite-io-publish-live-draft
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-publish-live-draft.md
- name: aconite-io-shared-data-view
  slug: aconite-io-shared-data-view
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-shared-data-view.md
- name: aconite-io-view-artifact
  slug: aconite-io-view-artifact
  url: https://artifacts.apis.io/aconite-io/skills/aconite-io-view-artifact.md
slug: aconite-io
tags:
- Company
- AI Agents
- MCP
- Artifact Hosting
- HTML Publishing
- Open Source
- Collaboration
- Developer Tools
website: https://plinth.aconite.io/
---
