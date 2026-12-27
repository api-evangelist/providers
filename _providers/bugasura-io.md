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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.bugasura.io
  baseurl_source: declared
  description: 'REST API for the Bugasura platform: manage teams and team users, projects and project users, knowledge base documents, requirements and requirement comments, test cases, test case comments, project fo'
  name: Bugasura API
  slug: bugasura-api
- description: Official Bugasura Model Context Protocol server. Hosted at https://mcp.bugasura.io/mcp over streamable HTTP with OAuth 2.1 sign-in, and runnable locally over stdio from the open-source repository with
  name: Bugasura MCP Server
  slug: bugasura-mcp-server
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/bugasura-io/plans/bugasura-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bugasura-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/rules/bugasura-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bugasura-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/json-ld/bugasura-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bugasura-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bugasura-io/vocabulary/bugasura-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bugasura-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bugasura-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/data-model/bugasura-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bugasura-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/bugasura-io/cli/bugasura-io-cli.yml
  title: ''
  type: CLI
  url: cli/bugasura-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/bugasura-io/changelog/bugasura-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bugasura-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/conventions/bugasura-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bugasura-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bugasura.io/security/
- group: auth
  href: https://artifacts.apis.io/bugasura-io/authentication/bugasura-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bugasura-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bugasura-io/scopes/bugasura-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bugasura-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/lifecycle/bugasura-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bugasura-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/errors/bugasura-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bugasura-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bugasura-io/conformance/bugasura-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bugasura-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bugasura-io/llms/bugasura-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bugasura-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bugasura-io/mcp/bugasura-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bugasura-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bugasura-io/mcp/bugasura-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bugasura-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bugasura-io/well-known/bugasura-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bugasura-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bugasura-io/hosts/bugasura-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bugasura-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bugasura-io/integrations/bugasura-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bugasura-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/bugasura-io/packages/bugasura-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bugasura-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bugasura-io/packages/bugasura-io-packages.yml
  title: ''
  type: Packages
  url: packages/bugasura-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bugasura-io/security/bugasura-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bugasura-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bugasura-io/security/bugasura-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bugasura-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bugasura-io/security/bugasura-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugasura-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bugasura.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bugasura.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://bugasura.io/api/#overview
- group: company
  title: ''
  type: Blog
  url: https://bugasura.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bugasura.io/release-notes/
- group: commercial
  title: ''
  type: Pricing
  url: https://bugasura.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugasura.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bugasura.io/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bugasura.io/
- group: start
  title: ''
  type: Login
  url: https://my.bugasura.io/?go=log_in
- group: start
  title: ''
  type: SignUp
  url: https://my.bugasura.io/?go=sign_up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bugasura
- group: build
  title: ''
  type: Integrations
  url: https://bugasura.io/platform/integrations/
- group: auth
  title: ''
  type: Security
  url: https://bugasura.io/security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bugasura
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bugasura.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://bugasura.io/pricing/
created: '2026-12-24'
description: Bugasura, from Moolya (India), is an AI-native quality platform combining bug tracking, test management, requirements management, a knowledge base used as a testing context engine, and AI test agents (Asuras) that run on real devices. Developers integrate through a REST API at api.bugasura.io authenticated with an API key in the Authorization header, covering teams, projects, requirements, test cases, test suites, test data, sprints, test runs, issues, comments and attachments, and through a hosted remote MCP server at mcp.bugasura.io (OAuth) that brings the same data into Claude, Cursor, VS Code and other MCP clients.
image: https://bugasura.io/og/home.png
json_schemas:
- name: PostIssuesAssigneesAddResponse
  property_count: 4
  slug: bugasura-io-post-issues-assignees-add-response
- name: PostIssuesAttachmentsAddResponse
  property_count: 3
  slug: bugasura-io-post-issues-attachments-add-response
- name: PostIssuesCommentsAddResponse
  property_count: 3
  slug: bugasura-io-post-issues-comments-add-response
- name: PostIssuesCommentsDeleteResponse
  property_count: 6
  slug: bugasura-io-post-issues-comments-delete-response
- name: PostIssuesCommentsUpdateResponse
  property_count: 7
  slug: bugasura-io-post-issues-comments-update-response
- name: PostSprintsAddResponse
  property_count: 3
  slug: bugasura-io-post-sprints-add-response
jsonld:
- class_count: 120
  name: Bugasura Io Context
  property_count: 16
  slug: bugasura-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bugasura.io requiring OAuth; 148 tools listed.
  name: Bugasura MCP Server
  slug: io-bugasura-bugasura
modified: '2026-12-24'
name: Bugasura
nav: Providers
network: true
overview: 'Bugasura is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bug Tracking, Test Management, Quality Assurance, Software Testing, and AI Agents.


  The Bugasura catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bugasura''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Bugasura Plans Pricing
  plan_count: 2
  slug: bugasura-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Bugasura Rate Limits
  slug: bugasura-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Bugasura API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: bugasura-io-rules
scopes:
- name: Bugasura Scopes
  scope_count: 1
  slug: bugasura-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    base: 46.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.67
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bugasura Authentication
  slug: bugasura-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bugasura Domain Security
  slug: bugasura-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bugasura Vulnerability Disclosure
  slug: bugasura-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Bugasura Trust Center
  slug: bugasura-io-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: bugasura-plan-sprint-test-run
  slug: bugasura-io-plan-sprint-test-run
  url: https://artifacts.apis.io/bugasura-io/skills/bugasura-io-plan-sprint-test-run.md
- name: bugasura-report-and-triage-bug
  slug: bugasura-io-report-and-triage-bug
  url: https://artifacts.apis.io/bugasura-io/skills/bugasura-io-report-and-triage-bug.md
- name: bugasura-requirement-traceability
  slug: bugasura-io-requirement-traceability
  url: https://artifacts.apis.io/bugasura-io/skills/bugasura-io-requirement-traceability.md
slug: bugasura-io
tags:
- Bug Tracking
- Test Management
- Quality Assurance
- Software Testing
- AI Agents
- MCP
- Requirements Management
- Company
website: https://bugasura.io/
---
