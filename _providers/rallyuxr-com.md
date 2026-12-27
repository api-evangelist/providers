---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Rally Agentic Access
  operation_count: 82
  slug: rallyuxr-com-agentic-access
  summary_line: 82 operations · 38 acting
api_count: 1
apis:
- description: Rally's hosted remote Model Context Protocol server, reached over Streamable HTTP with Sign in with Rally (OAuth), that lets AI assistants design studies, recruit and screen participants, propose outr
  name: Rally MCP
  slug: rally-mcp
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: The AI API from Rally, for ai.
  name: Rally AI API
  slug: rallyuxr-com-ai-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Routes that can be used to backfill data into Rally. If you'd like access to these apis, please reach out to your Customer Success rep
  name: Rally Backfills API
  slug: rallyuxr-com-backfills-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Consent Submissions for studies
  name: Rally Consent Submissions API
  slug: rallyuxr-com-consent-submissions-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Forms in your workspace
  name: Rally Forms API
  slug: rallyuxr-com-forms-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Imports in your workspace
  name: Rally Imports API
  slug: rallyuxr-com-imports-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Incentives in your workspace
  name: Rally Incentives API
  slug: rallyuxr-com-incentives-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Search interviews across every study in your workspace, including calls booked through personal scheduling links
  name: Rally Interviews API
  slug: rallyuxr-com-interviews-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Message activities in your workspace
  name: Rally Messages API
  slug: rallyuxr-com-messages-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Poll participant status-change events across your workspace
  name: Rally Participant Status Events API
  slug: rallyuxr-com-participant-status-events-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Participants in studies
  name: Rally Participants API
  slug: rallyuxr-com-participants-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Person's stored in your workspace
  name: Rally People API
  slug: rallyuxr-com-people-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Deprecated, use People
  name: Rally Person API
  slug: rallyuxr-com-person-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on workspace level Person Properties
  name: Rally Person Properties API
  slug: rallyuxr-com-person-properties-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Populations in your workspace
  name: Rally Populations API
  slug: rallyuxr-com-populations-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on a study's screener
  name: Rally Screener API
  slug: rallyuxr-com-screener-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Segments in your workspace
  name: Rally Segments API
  slug: rallyuxr-com-segments-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Studies in your workspace
  name: Rally Studies API
  slug: rallyuxr-com-studies-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Poll-based access to study status-change events in your workspace
  name: Rally Study Status Events API
  slug: rallyuxr-com-study-status-events-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Teams in your workspace
  name: Rally Teams API
  slug: rallyuxr-com-teams-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Read the workspace's connections to unmoderated test platforms, the studies on those platforms, and which platform study a Rally study's unmoderated test uses
  name: Rally Unmoderated tests API
  slug: rallyuxr-com-unmoderated-tests-api
- baseURL: https://api.rallyuxr.com/api/public/v1
  baseurl_source: declared
  description: Operations on Workspace Users
  name: Rally Users API
  slug: rallyuxr-com-users-api
artifact_total: 42
asyncapis:
- description: ''
  name: Rallyuxr Com Webhooks
  slug: rallyuxr-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rallyuxr-com/agentic-access/rallyuxr-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rallyuxr-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rallyuxr-com/rate-limits/rallyuxr-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rallyuxr-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rallyuxr-com/plans/rallyuxr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rallyuxr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/rules/rallyuxr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rallyuxr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/json-ld/rallyuxr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rallyuxr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/vocabulary/rallyuxr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rallyuxr-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rallyuxr-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/asyncapi/rallyuxr-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rallyuxr-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/data-model/rallyuxr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rallyuxr-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rallyuxr-com/changelog/rallyuxr-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rallyuxr-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/conventions/rallyuxr-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rallyuxr-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/conventions/rallyuxr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rallyuxr-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rallyuxr.com/security
- group: auth
  href: https://artifacts.apis.io/rallyuxr-com/scopes/rallyuxr-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rallyuxr-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/lifecycle/rallyuxr-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rallyuxr-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/errors/rallyuxr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rallyuxr-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rallyuxr-com/conformance/rallyuxr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rallyuxr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rallyuxr-com/llms/rallyuxr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rallyuxr-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rallyuxr-com/a2a/rallyuxr-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rallyuxr-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/rallyuxr-com/mcp/rallyuxr-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rallyuxr-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rallyuxr-com/mcp/rallyuxr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rallyuxr-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rallyuxr-com/well-known/rallyuxr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rallyuxr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rallyuxr-com/hosts/rallyuxr-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rallyuxr-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/rallyuxr-com/integrations/rallyuxr-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rallyuxr-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rallyuxr-com/vendors/rallyuxr-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rallyuxr-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rallyuxr.com/security
- group: auth
  href: https://artifacts.apis.io/rallyuxr-com/authentication/rallyuxr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rallyuxr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rallyuxr-com/security/rallyuxr-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rallyuxr-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rallyuxr-com/security/rallyuxr-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rallyuxr-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rallyuxr-com/security/rallyuxr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rallyuxr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rallyuxr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rallyuxr.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rallyuxr.com/api-reference/backfills/import-activities
- group: company
  title: ''
  type: Blog
  url: https://www.rallyuxr.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rallyuxr.com/changelog
- group: start
  title: ''
  type: Login
  url: https://app.rallyuxr.com/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rallyuxr.com/rally-plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rallyuxr.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rallyuxr.com/security-and-compliance/terms
- group: operate
  title: ''
  type: Support
  url: https://help.rallyuxr.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.rallyuxr.com/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rallyuxr.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.rallyuxr.com/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.rallyuxr.com/privacy
created: '2026-12-23'
description: 'Rally (Rally HQ, Inc., New York) is a user research CRM and research operations platform for product, design and research teams: participant CRM and panel management, studies (interviews, surveys, focus groups, unmoderated tests), scheduling, global incentives, consent management and governance. It exposes a public REST API with webhooks delivered through Svix for syncing panels, studies, participants, consent exports and incentives, and a hosted remote MCP server (Sign in with Rally OAuth) that lets Claude, ChatGPT, Cursor and other MCP clients run governed research. Backed by Y Combinator. Not to be confused with Rally Software by Broadcom.'
image: https://cdn.prod.website-files.com/6a3d7f4878a57744f719ef69/6a3d7f4878a57744f719f425_8dd9ebe7603d7e1563c68c72d32e05f8_home%20page%20OG%20%281%29.png
json_schemas:
- name: ImportPeopleBody
  property_count: 3
  slug: rallyuxr-com-import-people-body
- name: InterviewSearch
  property_count: 7
  slug: rallyuxr-com-interview-search
- name: Participant
  property_count: 20
  slug: rallyuxr-com-participant
- name: RootFilter
  property_count: 3
  slug: rallyuxr-com-root-filter
- name: StudyPlan
  property_count: 14
  slug: rallyuxr-com-study-plan
- name: UnmoderatedTestPlatformConnection
  property_count: 9
  slug: rallyuxr-com-unmoderated-test-platform-connection
jsonld:
- class_count: 120
  name: Rallyuxr Com Context
  property_count: 154
  slug: rallyuxr-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rallyuxr.com requiring OAuth; 69 tools listed.
  name: Rally MCP
  slug: rally-mcp
modified: '2026-12-23'
name: Rally
nav: Providers
network: true
overview: 'Rally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including AI API, Backfills API, Consent Submissions API, and 19 more. Tagged areas include Company, User Research, Research Operations, CRM, and Participant Recruitment.


  The Rally catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rally''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 37 more developer resources.'
plans:
- name: Rally Plans Pricing
  plan_count: 2
  slug: rallyuxr-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Rally Rate Limits
  slug: rallyuxr-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Rally API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 12
  slug: rallyuxr-com-rules
scopes:
- name: Rally Scopes
  scope_count: 2
  slug: rallyuxr-com-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Rally Authentication
  slug: rallyuxr-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Rally Domain Security
  slug: rallyuxr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rally Vulnerability Disclosure
  slug: rallyuxr-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Rally Trust Center
  slug: rallyuxr-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: rallyuxr-com-find-people-and-track-email
  slug: rallyuxr-com-find-people-and-track-email
  url: https://artifacts.apis.io/rallyuxr-com/skills/rallyuxr-com-find-people-and-track-email.md
- name: rallyuxr-com-search-form-submissions
  slug: rallyuxr-com-search-form-submissions
  url: https://artifacts.apis.io/rallyuxr-com/skills/rallyuxr-com-search-form-submissions.md
slug: rallyuxr-com
tags:
- Company
- User Research
- Research Operations
- CRM
- Participant Recruitment
- Incentives
- Consent Management
- MCP
- Webhook
website: https://www.rallyuxr.com/
---
