---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 2
  name: Corvio Agentic Access
  operation_count: 75
  slug: corvio-ai-agentic-access
  summary_line: 75 operations · 43 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.corvio.ai
  baseurl_source: declared
  description: The Agent collaboration API from Corvio — 14 operation(s) for agent collaboration.
  name: Corvio Agent collaboration API
  slug: corvio-ai-agent-collaboration-api
- baseURL: https://api.corvio.ai
  baseurl_source: declared
  description: The Public API v1 API from Corvio — 29 operation(s) for public api v1.
  name: Corvio Public API v1 API
  slug: corvio-ai-public-api-v1-api
- baseURL: https://api.corvio.ai
  baseurl_source: declared
  description: The Public API v1 - Files API from Corvio — 10 operation(s) for public api v1 - files.
  name: Corvio Public API v1 - Files API
  slug: corvio-ai-public-api-v1-files-api
- baseURL: https://api.corvio.ai
  baseurl_source: declared
  description: The Public API v1 - Local Markdown Sync API from Corvio — 8 operation(s) for public api v1 - local markdown sync.
  name: Corvio Public API v1 - Local Markdown Sync API
  slug: corvio-ai-public-api-v1-local-markdown-sync-api
- baseURL: https://api.corvio.ai
  baseurl_source: declared
  description: The Public API v1 - Source publication API from Corvio — 3 operation(s) for public api v1 - source publication.
  name: Corvio Public API v1 - Source publication API
  slug: corvio-ai-public-api-v1-source-publication-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/corvio-ai/capabilities/corvio-ai-capability-edges.yml
  title: Corvio Business Capability Map
  type: CapabilityMap
  url: capabilities/corvio-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corvio-ai/agentic-access/corvio-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corvio-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/corvio-ai/plans/corvio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corvio-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/rules/corvio-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/corvio-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/json-ld/corvio-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corvio-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/corvio-ai/vocabulary/corvio-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corvio-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corvio-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/data-model/corvio-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corvio-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/corvio-ai/cli/corvio-ai-cli.yml
  title: ''
  type: CLI
  url: cli/corvio-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/corvio-ai/changelog/corvio-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corvio-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/conventions/corvio-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/corvio-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/conventions/corvio-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corvio-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corvio-ai/scopes/corvio-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corvio-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/lifecycle/corvio-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corvio-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/errors/corvio-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corvio-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/errors/corvio-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corvio-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corvio-ai/conformance/corvio-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corvio-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/corvio-ai/overlays/corvio-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corvio-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corvio-ai/llms/corvio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corvio-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/corvio-ai/mcp/corvio-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corvio-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corvio-ai/mcp/corvio-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corvio-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corvio-ai/well-known/corvio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corvio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/corvio-ai/hosts/corvio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corvio-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/corvio-ai/integrations/corvio-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corvio-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corvio-ai/vendors/corvio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corvio-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/corvio-ai/packages/corvio-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/corvio-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/corvio-ai/packages/corvio-ai-packages.yml
  title: ''
  type: Packages
  url: packages/corvio-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/corvio-ai/authentication/corvio-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corvio-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corvio-ai/security/corvio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corvio.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://corvio.ai/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://corvio.ai/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://corvio.ai/developers/api/reference
- group: build
  title: ''
  type: CLI
  url: https://corvio.ai/developers/cli
- group: operate
  title: ''
  type: Support
  url: https://corvio.ai/help
- group: company
  title: ''
  type: Blog
  url: https://corvio.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://corvio.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://corvio.ai/register
- group: start
  title: ''
  type: Login
  url: https://corvio.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corvio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corvio.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://corvio.ai/help/security-and-privacy-at-corvio
- group: company
  title: ''
  type: About
  url: https://corvio.ai/about
- group: commercial
  href: https://artifacts.apis.io/corvio-ai/terms/corvio-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corvio-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corvio-ai/privacy/corvio-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corvio-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corvio-ai/eligibility/corvio-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corvio-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corvio-ai/ai-preferences/corvio-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corvio-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corvio-ai/data-license/corvio-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corvio-ai-data-license.yml
created: '2026-11-04'
description: Corvio, operated by NeoFlux AI Pte. Ltd., is an AI-native notes and Workspace app ("the notes app you share with your AI") that keeps documents, conversations and agent work in one editable place. It offers a Mac app, a Chrome extension, a community library, an MCP integration, a Corvio CLI and Admin CLI, a coding-agent Workspace Skill, and a Developer API at api.corvio.ai (Bearer API keys, Idempotency-Key support, OpenAPI contract) for asking questions, searching, writing, retaining files and syncing Markdown.
image: https://corvio.ai/social/og
json_schemas:
- name: PublicAgentCreateResponse
  property_count: 22
  slug: corvio-ai-public-agent-create-response
- name: PublicAgentResponse
  property_count: 21
  slug: corvio-ai-public-agent-response
- name: PublicAssetItem
  property_count: 19
  slug: corvio-ai-public-asset-item
- name: PublicAssetOrganizationResponse
  property_count: 12
  slug: corvio-ai-public-asset-organization-response
- name: PublicAssetReadResponse
  property_count: 20
  slug: corvio-ai-public-asset-read-response
- name: PublicQuestionResponse
  property_count: 20
  slug: corvio-ai-public-question-response
- name: PublicSyncConflictResponse
  property_count: 9
  slug: corvio-ai-public-sync-conflict-response
- name: PublicSyncInitRequest
  property_count: 3
  slug: corvio-ai-public-sync-init-request
- name: PublicSyncPlanResponse
  property_count: 3
  slug: corvio-ai-public-sync-plan-response
- name: PublicSyncPushRequest
  property_count: 8
  slug: corvio-ai-public-sync-push-request
- name: PublicSyncPushResponse
  property_count: 3
  slug: corvio-ai-public-sync-push-response
- name: PublicSyncSource
  property_count: 9
  slug: corvio-ai-public-sync-source
- name: PublicationRequest
  property_count: 2
  slug: corvio-ai-publication-request
jsonld:
- class_count: 99
  name: Corvio Ai Context
  property_count: 305
  slug: corvio-ai-context
layout: provider
mcp_servers:
- description: 'Cloud notes and AI workspace: search your notes and save AI answers as editable, shareable docs.'
  name: Corvio MCP Server
  slug: ai-corvio-mcp
modified: '2026-11-04'
name: Corvio
nav: Providers
network: true
overview: 'Corvio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent collaboration API, Public API v1 API, Public API v1 - Files API, and 2 more. Tagged areas include Company, Artificial Intelligence, Notes, Knowledge Management, and Workspace.


  The Corvio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corvio''s developer surface includes CLI, changelog, authentication, documentation, API reference, support, engineering blog, and 41 more developer resources.'
plans:
- name: Corvio Plans Pricing
  plan_count: 5
  slug: corvio-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Corvio Rate Limits
  slug: corvio-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Corvio API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 7
  slug: corvio-ai-rules
scopes:
- name: Corvio Scopes
  scope_count: 5
  slug: corvio-ai-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 15.1
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.03
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Corvio Authentication
  slug: corvio-ai-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Corvio Domain Security
  slug: corvio-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: corvio-ai-ask-a-workspace-question
  slug: corvio-ai-ask-a-workspace-question
  url: https://artifacts.apis.io/corvio-ai/skills/corvio-ai-ask-a-workspace-question.md
- name: corvio-ai-create-and-edit-a-document
  slug: corvio-ai-create-and-edit-a-document
  url: https://artifacts.apis.io/corvio-ai/skills/corvio-ai-create-and-edit-a-document.md
- name: corvio-ai-review-document-comments
  slug: corvio-ai-review-document-comments
  url: https://artifacts.apis.io/corvio-ai/skills/corvio-ai-review-document-comments.md
- name: corvio-ai-sync-local-markdown
  slug: corvio-ai-sync-local-markdown
  url: https://artifacts.apis.io/corvio-ai/skills/corvio-ai-sync-local-markdown.md
- name: corvio-ai-upload-and-organize-a-file
  slug: corvio-ai-upload-and-organize-a-file
  url: https://artifacts.apis.io/corvio-ai/skills/corvio-ai-upload-and-organize-a-file.md
slug: corvio-ai
tags:
- Company
- Artificial Intelligence
- Notes
- Knowledge Management
- Workspace
- AI Agents
- MCP
- Developer API
- CLI
website: https://corvio.ai/
---
