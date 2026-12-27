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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 1
  name: Wolven Agentic Access
  operation_count: 114
  slug: wolven-ai-agentic-access
  summary_line: 114 operations · 86 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant act in a Wolven workspace with the signed-in person’s permissions, covering sign-up, the dashboard, roles, candidates, interviews, scorecard
  name: Wolven MCP Server for Employers
  slug: wolven-mcp-employers
- description: Remote Streamable HTTP MCP server with no sign-in that lets candidates’ AI assistants search open roles at companies hiring through Wolven, read full job ads and hiring stages, and read company profil
  name: Wolven Job Search MCP Server
  slug: wolven-mcp-candidates
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Applications API from Wolven, for applications.
  name: Wolven Applications API
  slug: wolven-ai-applications-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Candidates API from Wolven, for candidates.
  name: Wolven Candidates API
  slug: wolven-ai-candidates-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Company API from Wolven, for company.
  name: Wolven Company API
  slug: wolven-ai-company-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Dashboard API from Wolven, for dashboard.
  name: Wolven Dashboard API
  slug: wolven-ai-dashboard-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Interviews API from Wolven, for interviews.
  name: Wolven Interviews API
  slug: wolven-ai-interviews-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Offers and feedback API from Wolven, for offers and feedback.
  name: Wolven Offers and feedback API
  slug: wolven-ai-offers-and-feedback-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Offices API from Wolven, for offices.
  name: Wolven Offices API
  slug: wolven-ai-offices-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Profile API from Wolven, for profile.
  name: Wolven Profile API
  slug: wolven-ai-profile-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Public jobs API from Wolven, for public jobs.
  name: Wolven Public jobs API
  slug: wolven-ai-public-jobs-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Reports API from Wolven, for reports.
  name: Wolven Reports API
  slug: wolven-ai-reports-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Role team API from Wolven, for role team.
  name: Wolven Role team API
  slug: wolven-ai-role-team-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Roles API from Wolven, for roles.
  name: Wolven Roles API
  slug: wolven-ai-roles-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Scheduling API from Wolven, for scheduling.
  name: Wolven Scheduling API
  slug: wolven-ai-scheduling-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Scorecards API from Wolven, for scorecards.
  name: Wolven Scorecards API
  slug: wolven-ai-scorecards-api
- baseURL: https://wolven.ai/api/v1
  baseurl_source: declared
  description: The Team API from Wolven, for team.
  name: Wolven Team API
  slug: wolven-ai-team-api
artifact_total: 36
asyncapis:
- description: ''
  name: Wolven Ai Webhooks
  slug: wolven-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/wolven-ai/agentic-access/wolven-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wolven-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wolven-ai/rate-limits/wolven-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wolven-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wolven-ai/plans/wolven-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wolven-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/rules/wolven-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wolven-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/json-ld/wolven-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wolven-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/wolven-ai/vocabulary/wolven-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wolven-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wolven-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/asyncapi/wolven-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wolven-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/data-model/wolven-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wolven-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/conventions/wolven-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wolven-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/conventions/wolven-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wolven-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wolven-ai/authentication/wolven-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wolven-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wolven-ai/scopes/wolven-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wolven-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/lifecycle/wolven-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wolven-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/errors/wolven-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wolven-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wolven-ai/conformance/wolven-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wolven-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wolven-ai/llms/wolven-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wolven-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/wolven-ai/mcp/wolven-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wolven-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wolven-ai/mcp/wolven-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wolven-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wolven-ai/well-known/wolven-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wolven-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/wolven-ai/well-known/wolven-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wolven-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wolven-ai/hosts/wolven-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wolven-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/wolven-ai/integrations/wolven-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wolven-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wolven-ai/vendors/wolven-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wolven-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wolven-ai/security/wolven-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wolven-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wolven-ai/security/wolven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wolven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wolven.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wolven.ai/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://wolven.ai/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://wolven.ai/help
- group: start
  title: ''
  type: GettingStarted
  url: https://wolven.ai/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://wolven.ai/help
- group: company
  title: ''
  type: Blog
  url: https://wolven.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wolven.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://wolven.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://wolven.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wolven.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wolven.ai/privacy
- group: build
  title: ''
  type: Integrations
  url: https://wolven.ai/product/integrations
- group: auth
  title: ''
  type: Security
  url: https://wolven.ai/product/security-and-privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wolven.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://wolven.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://wolven.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://wolven.ai/terms
- group: other
  title: ''
  type: ExitAssistance
  url: https://wolven.ai/terms
created: '2026-12-24'
description: 'Wolven is an applicant tracking system (ATS) for startups and small companies, operated by JanEleven Ltd in London. It brings role-specific application forms, anonymous application review, AI-drafted rubrics and interview plans, interview scheduling, scorecards and offers together, with people making every hiring decision. Developers get a REST API with a public jobs feed, Standard Webhooks events and an OpenAPI 3.1 contract, and AI assistants connect through two remote MCP servers: an open job search for candidates and an OAuth-protected employer workspace.'
image: https://wolven.ai/landing/social.png
json_schemas:
- name: Candidate
  property_count: 30
  slug: wolven-ai-candidate
- name: ClosedCandidate
  property_count: 31
  slug: wolven-ai-closed-candidate
- name: InterviewNote
  property_count: 17
  slug: wolven-ai-interview-note
- name: Report
  property_count: 13
  slug: wolven-ai-report
- name: RoleReport
  property_count: 15
  slug: wolven-ai-role-report
- name: Role
  property_count: 20
  slug: wolven-ai-role
jsonld:
- class_count: 31
  name: Wolven Ai Context
  property_count: 176
  slug: wolven-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at wolven.ai requiring OAuth; 6 tools listed.
  name: Wolven MCP servers
  slug: wolven-mcp-servers
modified: '2026-12-24'
name: Wolven
nav: Providers
network: true
overview: 'Wolven publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Applications API, Candidates API, Company API, and 14 more. Tagged areas include Company, Applicant Tracking, Recruiting, Hiring, and Human Resources.


  The Wolven catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wolven''s developer surface includes authentication, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Wolven Plans Pricing
  plan_count: 4
  slug: wolven-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Wolven Rate Limits
  slug: wolven-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Wolven API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 8
  slug: wolven-ai-rules
scopes:
- name: Wolven Scopes
  scope_count: 4
  slug: wolven-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 18.8
      score: 58.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 58.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wolven Authentication
  slug: wolven-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Wolven Domain Security
  slug: wolven-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wolven Vulnerability Disclosure
  slug: wolven-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: wolven-build-and-publish-role
  slug: wolven-ai-build-and-publish-role
  url: https://artifacts.apis.io/wolven-ai/skills/wolven-ai-build-and-publish-role.md
- name: wolven-move-candidate-through-pipeline
  slug: wolven-ai-move-candidate-through-pipeline
  url: https://artifacts.apis.io/wolven-ai/skills/wolven-ai-move-candidate-through-pipeline.md
slug: wolven-ai
tags:
- Company
- Applicant Tracking
- Recruiting
- Hiring
- Human Resources
- MCP
- Webhook
website: https://wolven.ai/
---
