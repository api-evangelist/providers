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
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Atono Agentic Access
  operation_count: 28
  slug: atono-io-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- description: Model Context Protocol server that lets AI tools read and write Atono stories, bugs, epics, subtasks, attachments, timeboxes and AI context. Offered hosted (HTTP transport, OAuth) and as the atonoio/a
  name: Atono MCP Server
  slug: atono-mcp-server
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Bugs API from Atono, for bugs.
  name: Atono Bugs API
  slug: atono-io-bugs-api
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Flags API from Atono, for flags.
  name: Atono Flags API
  slug: atono-io-flags-api
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Stories API from Atono, for stories.
  name: Atono Stories API
  slug: atono-io-stories-api
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Teams API from Atono, for teams.
  name: Atono Teams API
  slug: atono-io-teams-api
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Users API from Atono, for users.
  name: Atono Users API
  slug: atono-io-users-api
- baseURL: https://api.atono.io
  baseurl_source: declared
  description: The Workflow Steps API from Atono, for workflow steps.
  name: Atono Workflow Steps API
  slug: atono-io-workflow-steps-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/atono-io/agentic-access/atono-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atono-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/atono-io/rate-limits/atono-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atono-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atono-io/plans/atono-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atono-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atono-io/rules/atono-io-rules.yml
  title: ''
  type: Spectral
  url: rules/atono-io-rules.yml
- group: design
  href: https://artifacts.apis.io/atono-io/json-ld/atono-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atono-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/atono-io/vocabulary/atono-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atono-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atono-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atono-io/data-model/atono-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atono-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/atono-io/changelog/atono-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atono-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/atono-io/conventions/atono-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atono-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/atono-io/security/atono-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/atono-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atono-io/security/atono-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atono-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atono-io/authentication/atono-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atono-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atono-io/scopes/atono-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/atono-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/atono-io/lifecycle/atono-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atono-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atono-io/errors/atono-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/atono-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/atono-io/errors/atono-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atono-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atono-io/conformance/atono-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atono-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/atono-io/overlays/atono-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atono-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/atono-io/llms/atono-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atono-io-llms.txt
- group: build
  href: https://artifacts.apis.io/atono-io/mcp/atono-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/atono-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/atono-io/mcp/atono-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atono-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atono-io/well-known/atono-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atono-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/atono-io/hosts/atono-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/atono-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/atono-io/integrations/atono-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/atono-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atono-io/vendors/atono-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/atono-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/atono-io/packages/atono-io-packages.yml
  title: ''
  type: SDKs
  url: packages/atono-io-packages.yml
- group: build
  href: https://artifacts.apis.io/atono-io/packages/atono-io-packages.yml
  title: ''
  type: Packages
  url: packages/atono-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/atono-io/security/atono-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atono-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atono.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atono.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atono.io/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atono.io/docs/quick-start-guide-for-new-users
- group: company
  title: ''
  type: Blog
  url: https://atono.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.atono.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atono-io
- group: commercial
  title: ''
  type: Pricing
  url: https://atono.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://atono.io/roadmap
- group: operate
  title: ''
  type: Support
  url: https://atono.io/community
- group: start
  title: ''
  type: Login
  url: https://app.atono.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atono.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atono.io/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://atono.io/legal/privacy-policy
created: '2026-12-24'
description: Atono is a product development platform that combines stories, bugs, epics, Kanban and Scrum backlogs with built-in feature flags, feature engagement tracking and AI story authoring. Developers integrate through a REST API at api.atono.io (API-key auth, JSON:API style) covering stories, bugs, feature flags, teams, users and workflow steps; JavaScript, React, Node and Java SDKs for flag evaluation and usage tracking; and an MCP server offered both hosted with OAuth at mcp.atono.io and as a Docker stdio image.
image: https://atono-test.directus.app/assets/9e6f4e6d-a6f6-4062-bde8-27c7338ec941
json_schemas:
- name: MultiResourceBody_BugResource_
  property_count: 5
  slug: atono-io-multi-resource-body-bug-resource
- name: MultiResourceBody_FlagResource_
  property_count: 5
  slug: atono-io-multi-resource-body-flag-resource
- name: MultiResourceBody_StoryResource_
  property_count: 5
  slug: atono-io-multi-resource-body-story-resource
- name: MultiResourceBody_TeamResourceV1_
  property_count: 5
  slug: atono-io-multi-resource-body-team-resource-v1
- name: MultiResourceBody_UserResourceV1_
  property_count: 5
  slug: atono-io-multi-resource-body-user-resource-v1
- name: MultiResourceBody_WorkflowStepResourceV1_
  property_count: 5
  slug: atono-io-multi-resource-body-workflow-step-resource-v1
jsonld:
- class_count: 100
  name: Atono Io Context
  property_count: 65
  slug: atono-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atono.io requiring OAuth; 41 tools listed.
  name: Atono MCP server
  slug: atono-mcp-server
modified: '2026-12-24'
name: Atono
nav: Providers
network: true
overview: 'Atono publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bugs API, Flags API, Stories API, and 4 more. Tagged areas include Company, Project Management, Feature Flags, Agile, and Product Management.


  The Atono catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atono''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Atono Plans Pricing
  plan_count: 3
  slug: atono-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Atono Rate Limits
  slug: atono-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Atono API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 4
  slug: atono-io-rules
scopes:
- name: Atono Scopes
  scope_count: 1
  slug: atono-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Atono Authentication
  slug: atono-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Atono Domain Security
  slug: atono-io-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Atono Vulnerability Disclosure
  slug: atono-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: atono-io-onboard-user
  slug: atono-io-onboard-user
  url: https://artifacts.apis.io/atono-io/skills/atono-io-onboard-user.md
- name: atono-io-plan-a-story
  slug: atono-io-plan-a-story
  url: https://artifacts.apis.io/atono-io/skills/atono-io-plan-a-story.md
- name: atono-io-report-and-triage-bug
  slug: atono-io-report-and-triage-bug
  url: https://artifacts.apis.io/atono-io/skills/atono-io-report-and-triage-bug.md
- name: atono-io-toggle-feature-flag
  slug: atono-io-toggle-feature-flag
  url: https://artifacts.apis.io/atono-io/skills/atono-io-toggle-feature-flag.md
slug: atono-io
tags:
- Company
- Project Management
- Feature Flags
- Agile
- Product Management
- MCP
- Bug Tracking
website: https://atono.io/
---
