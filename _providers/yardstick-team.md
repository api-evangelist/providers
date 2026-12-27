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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 209
  human_in_the_loop: 6
  name: Yardstick Agentic Access
  operation_count: 320
  slug: yardstick-team-agentic-access
  summary_line: 320 operations · 209 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: The Agency Collaboration API from Yardstick — 15 operation(s) for agency collaboration.
  name: Yardstick Agency Collaboration API
  slug: yardstick-team-agency-collaboration-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Canonical person + Job attachment and application write surface. Use POST /v1/applications when a user asks to create or add a candidate for a job; status transitions, archive flows, and Application R
  name: Yardstick Applications API
  slug: yardstick-team-applications-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Audit log of API-driven mutations.
  name: Yardstick Audit API
  slug: yardstick-team-audit-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Token introspection.
  name: Yardstick Auth API
  slug: yardstick-team-auth-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: The Automation Rules API from Yardstick — 9 operation(s) for automation rules.
  name: Yardstick Automation Rules API
  slug: yardstick-team-automation-rules-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Read-only candidate email draft list, detail, preview, history, and provenance.
  name: Yardstick Communications API
  slug: yardstick-team-communications-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Inbox reads and actions follow the key holder’s current conversation access.
  name: Yardstick Conversations API
  slug: yardstick-team-conversations-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Canonical Department resources, members, and invitation views.
  name: Yardstick Departments API
  slug: yardstick-team-departments-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Customer-facing event log.
  name: Yardstick Events API
  slug: yardstick-team-events-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Interview session lifecycle (start/complete), scorecard submission, decision brief read/regenerate, and final-recommendation recording. Routes enforce organization and live/test partitioning through t
  name: Yardstick Interview Evaluation API
  slug: yardstick-team-interview-evaluation-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Staged interview-plan draft actions, including non-mutating not-ready and approval-preview responses.
  name: Yardstick Interview Plan Builder API
  slug: yardstick-team-interview-plan-builder-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Read-only interview plan resources with redacted round structure.
  name: Yardstick Interview Plans API
  slug: yardstick-team-interview-plans-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Job posting drafts, publish, and archive. Publish and archive use a preview→bind approval flow.
  name: Yardstick Job Postings API
  slug: yardstick-team-job-postings-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Internal hiring containers. Jobs are distinct from candidate-facing Job Postings and their publish/archive approval flows.
  name: Yardstick Jobs API
  slug: yardstick-team-jobs-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Personal channels and organization defaults for internal messages.
  name: Yardstick Notifications API
  slug: yardstick-team-notifications-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Recruiter offer workflows, explicit confirmations, status and company copies.
  name: Yardstick Offers API
  slug: yardstick-team-offers-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Read-only enriched candidate/interview-cycle work views over applications, with next-action and dashboard deep-link helpers.
  name: Yardstick Opportunities API
  slug: yardstick-team-opportunities-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: The Other API from Yardstick — 68 operation(s) for other.
  name: Yardstick Other API
  slug: yardstick-team-other-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: The Partner Collaboration API from Yardstick — 12 operation(s) for partner collaboration.
  name: Yardstick Partner Collaboration API
  slug: yardstick-team-partner-collaboration-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: People are stable identity records for applicants, leads, or contacts. Browser-safe publishable keys may only create people for intake; listing, retrieval, and updates require secret keys. Create or r
  name: Yardstick People API
  slug: yardstick-team-people-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Bounded reporting search over canonical V1 recruiting reporting families. Mode comes from the API token; requests must supply explicit windows.
  name: Yardstick Reporting API
  slug: yardstick-team-reporting-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Role assignments and the v1 system role catalog.
  name: Yardstick Roles API
  slug: yardstick-team-roles-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Interview session scheduling readiness and provider-agnostic link generation. Blocked sessions return structured setup or plan-lineage `blocker_code` values matching the dashboard recovery flows.
  name: Yardstick Scheduling API
  slug: yardstick-team-scheduling-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: Organization Slack connection status.
  name: Yardstick Slack API
  slug: yardstick-team-slack-api
- baseURL: https://api.yardstick.team
  baseurl_source: declared
  description: User-scoped task queue and deep-link resolution. The list endpoint returns the authenticated token principal's open and completed tasks; the deep-link endpoint resolves a `tsk_…` id to a dashboard URL
  name: Yardstick Tasks API
  slug: yardstick-team-tasks-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/yardstick-team/capabilities/yardstick-team-capability-edges.yml
  title: Yardstick Business Capability Map
  type: CapabilityMap
  url: capabilities/yardstick-team-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://yardstick.team/blog
- group: agent
  href: https://artifacts.apis.io/yardstick-team/agentic-access/yardstick-team-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yardstick-team-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/yardstick-team/plans/yardstick-team-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yardstick-team-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/rules/yardstick-team-rules.yml
  title: ''
  type: Spectral
  url: rules/yardstick-team-rules.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/json-ld/yardstick-team-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yardstick-team-context.jsonld
- group: design
  href: https://artifacts.apis.io/yardstick-team/vocabulary/yardstick-team-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yardstick-team-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yardstick-team/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/data-model/yardstick-team-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yardstick-team-data-model.yml
- group: build
  href: https://artifacts.apis.io/yardstick-team/cli/yardstick-team-cli.yml
  title: ''
  type: CLI
  url: cli/yardstick-team-cli.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/conventions/yardstick-team-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yardstick-team-conventions.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/conventions/yardstick-team-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yardstick-team-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://yardstick.team/security
- group: design
  href: https://artifacts.apis.io/yardstick-team/errors/yardstick-team-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yardstick-team-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yardstick-team/conformance/yardstick-team-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yardstick-team-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yardstick-team/llms/yardstick-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yardstick-team-llms.txt
- group: agent
  href: https://artifacts.apis.io/yardstick-team/mcp/yardstick-team-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yardstick-team-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yardstick-team/well-known/yardstick-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yardstick-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/yardstick-team/hosts/yardstick-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yardstick-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/yardstick-team/vendors/yardstick-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yardstick-team-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yardstick.team/terms
- group: operate
  title: ''
  type: Support
  url: https://yardstick.team/support
- group: start
  href: https://yardstick.team/signup
  title: ''
  type: SignUp
  url: https://yardstick.team/signup?utm_source=yardstick.team&utm_medium=site&utm_content=%2F&utm_campaign=nav-menu
- group: auth
  title: ''
  type: Security
  url: https://yardstick.team/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yardstick.team/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.yardstick.team/
- group: docs
  title: ''
  type: APIReference
  url: https://portal.yardstick.team/llms.txt
- group: auth
  href: https://artifacts.apis.io/yardstick-team/authentication/yardstick-team-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yardstick-team-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yardstick-team/security/yardstick-team-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yardstick-team-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yardstick-team/security/yardstick-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yardstick-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yardstick.team/
- group: company
  title: ''
  type: About
  url: https://yardstick.team/about-page
- group: commercial
  title: ''
  type: Pricing
  url: https://yardstick.team/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://yardstick.team/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://yardstick.team/what-is-yardstick
created: '2026-11-28'
description: Yardstick provides an applicant tracking system (ATS) that helps hiring teams create structured interview plans, scorecards, and automated briefings. It supports role‑specific interview templates, reminder notifications, and integrates scheduling links, aiming to streamline hiring workflows for both humans and recruiting agents.
image: https://yardstick.team/assets/webflow/raw/64961c5295c4f021e444113c_Yardstick%20-%20Opengraph.webp
json_schemas:
- name: ApplicationStatusTransitionResponse
  property_count: 0
  slug: yardstick-team-application-status-transition-response
- name: AutomationRuleBulkResult
  property_count: 4
  slug: yardstick-team-automation-rule-bulk-result
- name: AutomationRule
  property_count: 19
  slug: yardstick-team-automation-rule
- name: EmailSenderSettings
  property_count: 6
  slug: yardstick-team-email-sender-settings
- name: StagedBuilderActionResponse
  property_count: 12
  slug: yardstick-team-staged-builder-action-response
- name: StatusEmailApprovalPocPreview
  property_count: 31
  slug: yardstick-team-status-email-approval-poc-preview
jsonld:
- class_count: 66
  name: Yardstick Team Context
  property_count: 296
  slug: yardstick-team-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.yardstick.team requiring OAuth.
  name: Yardstick MCP Server
  slug: yardstick-team-mcp-yml
modified: '2026-11-28'
name: Yardstick
nav: Providers
network: true
overview: 'Yardstick publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agency Collaboration API, Applications API, Audit API, and 22 more. Tagged areas include Applicant Tracking, Recruiting, Human Resources, Software-as-a-Service, and Hiring.


  The Yardstick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yardstick''s developer surface includes engineering blog, CLI, support, signup flow, API reference, authentication, pricing, and 28 more developer resources.'
plans:
- name: Yardstick Plans Pricing
  plan_count: 4
  slug: yardstick-team-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Yardstick API Rules
  rule_count: 63
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 19
  slug: yardstick-team-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 18.8
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Yardstick Authentication
  slug: yardstick-team-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Yardstick Domain Security
  slug: yardstick-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yardstick Trust Center
  slug: yardstick-team-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: yardstick-team-apply-application
  slug: yardstick-team-apply-application
  url: https://artifacts.apis.io/yardstick-team/skills/yardstick-team-apply-application.md
- name: yardstick-team-create-and-approve-offer
  slug: yardstick-team-create-and-approve-offer
  url: https://artifacts.apis.io/yardstick-team/skills/yardstick-team-create-and-approve-offer.md
- name: yardstick-team-create-and-list-jobs
  slug: yardstick-team-create-and-list-jobs
  url: https://artifacts.apis.io/yardstick-team/skills/yardstick-team-create-and-list-jobs.md
- name: yardstick-team-create-person-with-resume
  slug: yardstick-team-create-person-with-resume
  url: https://artifacts.apis.io/yardstick-team/skills/yardstick-team-create-person-with-resume.md
slug: yardstick-team
tags:
- Applicant Tracking
- Recruiting
- Human Resources
- Software-as-a-Service
- Hiring
website: https://yardstick.team/
---
