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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 219
  human_in_the_loop: 6
  name: Onplana Agentic Access
  operation_count: 381
  slug: onplana-com-agentic-access
  summary_line: 381 operations · 219 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Request access to a project, page, library, or list you cannot see; the people who manage it grant or decline (all plans)
  name: Onplana Access Requests API
  slug: onplana-com-access-requests-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: AI features - chat, suggestions, risks, plan generation
  name: Onplana AI API
  slug: onplana-com-ai-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Published-app data surfaces: public form / upload / read endpoints and their owner-side bindings (all plans)'
  name: Onplana App Data API
  slug: onplana-com-app-data-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Compliance-grade audit trail (ENTERPRISE+, OWNER/ADMIN only)
  name: Onplana Audit Logs API
  slug: onplana-com-audit-logs-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Authentication - login, register, current user
  name: Onplana Auth API
  slug: onplana-com-auth-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Project baselines: a snapshot of a project''s plan to compare against later'
  name: Onplana Baselines API
  slug: onplana-com-baselines-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Subscription plans and plan changes
  name: Onplana Billing API
  slug: onplana-com-billing-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Clients of the organization (Onplana Services)
  name: Onplana Clients API
  slug: onplana-com-clients-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Threaded comments on projects, tasks, and proposals
  name: Onplana Comments API
  slug: onplana-com-comments-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Custom field definitions and values for projects, tasks, proposals (PRO+)
  name: Onplana Custom Fields API
  slug: onplana-com-custom-fields-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Personal Access Tokens - programmatic API access
  name: Onplana Developer API
  slug: onplana-com-developer-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Expense claims against a project (Onplana Services): their receipts'
  name: Onplana Expenses API
  slug: onplana-com-expenses-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Feedback to the Onplana team from the Onplana Tasks apps and Onplana Schedule (app token)
  name: Onplana Feedback API
  slug: onplana-com-feedback-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Earned Value Management (EVM) reports
  name: Onplana Financials API
  slug: onplana-com-financials-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: OKR goals and key results (STARTER+)
  name: Onplana Goals API
  slug: onplana-com-goals-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Ideas: uncommitted thoughts, general or on a project, that can be promoted to a task or a proposal (all plans)'
  name: Onplana Ideas API
  slug: onplana-com-ideas-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Importing a schedule file as a project, or into one
  name: Onplana Imports API
  slug: onplana-com-imports-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Public intake forms with optional password protection, capture stakeholder requests (PRO+)
  name: Onplana Intake Forms API
  slug: onplana-com-intake-forms-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Third-party integration configurations: Slack, Teams, Jira, GitHub, etc. (BUSINESS+)'
  name: Onplana Integrations API
  slug: onplana-com-integrations-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'The Issue Log: problems on a project or across the organization (all plans)'
  name: Onplana Issues API
  slug: onplana-com-issues-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: One reusable link to join your workspace at a role, from the members menu (browser sessions, behind join_link_enabled)
  name: Onplana Join Links API
  slug: onplana-com-join-links-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: A short note to a member of your workspace, by notification and email (browser sessions, behind member_message_enabled)
  name: Onplana Member Messages API
  slug: onplana-com-member-messages-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Push registration for the Onplana Tasks phone apps (companion token, TASKS_WRITE scope)
  name: Onplana Notifications API
  slug: onplana-com-notifications-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Read-only OData v4 reporting feed for Power BI and Excel. Entity sets and columns follow Project Online ProjectData naming so existing dashboards are re-pointed rather than rebuilt. REPORTS_READ token
  name: Onplana Odata API
  slug: onplana-com-odata-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Organization management and membership
  name: Onplana Organizations API
  slug: onplana-com-organizations-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Project CRUD, stats, and status management
  name: Onplana Projects API
  slug: onplana-com-projects-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Governance-pipeline proposals: submit, review, advance through stages, convert to projects (ENTERPRISE+)'
  name: Onplana Proposals API
  slug: onplana-com-proposals-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: User and role rate cards for financial tracking
  name: Onplana Rate Cards API
  slug: onplana-com-rate-cards-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Completion-readiness criteria: org criteria with platform presets as the fallback, forked into editable org rows (all plans; writes need org.compliance.manage)'
  name: Onplana Readiness API
  slug: onplana-com-readiness-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: PDF and Excel report exports
  name: Onplana Reports API
  slug: onplana-com-reports-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Onplana Schedule, the desktop app: public links to a plan, saving as Primavera .xer and the app''s AI (app token on the schedule grant, PROJECTS_WRITE)'
  name: Onplana Schedule API
  slug: onplana-com-schedule-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: CPM critical-path scheduling
  name: Onplana Scheduling API
  slug: onplana-com-scheduling-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Scrum sprint lifecycle and burndown (PRO+)
  name: Onplana Sprints API
  slug: onplana-com-sprints-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Single Sign-On configuration and flow (ENTERPRISE+)
  name: Onplana SSO API
  slug: onplana-com-sso-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Task CRUD with filtering and assignee support
  name: Onplana Tasks API
  slug: onplana-com-tasks-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Project templates: save and instantiate reusable project structures (PRO+)'
  name: Onplana Templates API
  slug: onplana-com-templates-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Hours logged against tasks: create and edit your own entries'
  name: Onplana Timesheets API
  slug: onplana-com-timesheets-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Outbound webhook subscriptions (Business and above)
  name: Onplana Webhooks API
  slug: onplana-com-webhooks-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Multi-step automations with triggers, conditions, approvals, delays (PRO+)
  name: Onplana Workflows API
  slug: onplana-com-workflows-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: Working days, hours and holidays used for scheduling
  name: Onplana Working Calendars API
  slug: onplana-com-working-calendars-api
- baseURL: https://api.onplana.com/api
  baseurl_source: declared
  description: 'Document libraries + lists per-resource sharing: restrict a resource and grant VIEW/CONTRIBUTE/MANAGE to users and teams (org + project scope)'
  name: Onplana Workspace API
  slug: onplana-com-workspace-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/onplana-com/capabilities/onplana-com-capability-edges.yml
  title: Onplana Business Capability Map
  type: CapabilityMap
  url: capabilities/onplana-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onplana.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onplana.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api.onplana.com/api/docs
- group: agent
  href: https://artifacts.apis.io/onplana-com/agentic-access/onplana-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onplana-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onplana-com/plans/onplana-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onplana-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/rules/onplana-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onplana-com-rules.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/json-ld/onplana-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onplana-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/onplana-com/vocabulary/onplana-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onplana-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/data-model/onplana-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onplana-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/conventions/onplana-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onplana-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/conventions/onplana-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onplana-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://onplana.com/security
- group: auth
  href: https://artifacts.apis.io/onplana-com/authentication/onplana-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onplana-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/errors/onplana-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onplana-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onplana-com/conformance/onplana-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onplana-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onplana-com/llms/onplana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onplana-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/onplana-com/well-known/onplana-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onplana-com-security.txt
- group: agent
  href: https://artifacts.apis.io/onplana-com/well-known/onplana-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onplana-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onplana-com/hosts/onplana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onplana-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://onplana.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://onplana.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onplana
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onplana.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://onplana.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://onplana.com/blog/onboarding-an-ai-agent-to-a-team
- group: auth
  href: https://artifacts.apis.io/onplana-com/scopes/onplana-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onplana-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/onplana-com/security/onplana-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onplana-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onplana-com/security/onplana-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onplana-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onplana-com/security/onplana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onplana-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onplana.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onplana.com
- group: commercial
  title: ''
  type: Pricing
  url: https://onplana.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://onplana.com/blog
created: '2026-11-19'
description: Onplana provides an AI‑native project management SaaS platform that combines Gantt charts, critical path, portfolio health, and AI‑driven risk detection. It offers free plans and paid tiers for professional and enterprise use, supporting Windows, macOS, iOS, Android, and browser‑based collaboration, targeting PMOs, software teams, consultancies, and construction scheduling.
image: https://onplana.com/og-image.png
json_schemas:
- name: ApiToken
  property_count: 10
  slug: onplana-com-api-token
- name: IntakeForm
  property_count: 13
  slug: onplana-com-intake-form
- name: Project
  property_count: 12
  slug: onplana-com-project
- name: Proposal
  property_count: 18
  slug: onplana-com-proposal
- name: Task
  property_count: 19
  slug: onplana-com-task
- name: Workflow
  property_count: 14
  slug: onplana-com-workflow
jsonld:
- class_count: 16
  name: Onplana Com Context
  property_count: 110
  slug: onplana-com-context
layout: provider
modified: '2026-11-19'
name: Onplana
nav: Providers
network: true
overview: 'Onplana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Access Requests API, AI API, App Data API, and 38 more. Tagged areas include Project Management, Artificial Intelligence, Software-as-a-Service, Collaboration, and Portfolio.


  The Onplana catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Onplana''s developer surface includes API reference, authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Onplana Plans Pricing
  plan_count: 5
  slug: onplana-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Onplana API Rules
  rule_count: 56
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 16
  slug: onplana-com-rules
scopes:
- name: Onplana Scopes
  scope_count: 4
  slug: onplana-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 59.7
    developer_ergonomics: 51.2
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Onplana Authentication
  slug: onplana-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Onplana Domain Security
  slug: onplana-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onplana Vulnerability Disclosure
  slug: onplana-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Onplana Trust Center
  slug: onplana-com-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: onplana-com
tags:
- Project Management
- Artificial Intelligence
- Software-as-a-Service
- Collaboration
- Portfolio
website: https://onplana.com/
---
