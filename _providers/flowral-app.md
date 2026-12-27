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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 3
  name: Flowral Agentic Access
  operation_count: 74
  slug: flowral-app-agentic-access
  summary_line: 74 operations · 43 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Getting a token.
  name: Flowral Auth API
  slug: flowral-app-auth-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Idea-tree boards, and the ideas on them.
  name: Flowral Brainstorms API
  slug: flowral-app-brainstorms-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Projects, and everything that operates on a whole one.
  name: Flowral Flows API
  slug: flowral-app-flows-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: The notifications API from Flowral — 4 operation(s) for notifications.
  name: Flowral Notifications API
  slug: flowral-app-notifications-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Finding things by name.
  name: Flowral Search API
  slug: flowral-app-search-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: The work, its dependencies, and moving it along.
  name: Flowral Tasks API
  slug: flowral-app-tasks-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Members and invitations.
  name: Flowral Team API
  slug: flowral-app-team-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Saved flow shapes.
  name: Flowral Templates API
  slug: flowral-app-templates-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Ready, blocked and in-progress work across every flow.
  name: Flowral Work API
  slug: flowral-app-work-api
- baseURL: https://api.flowral.app
  baseurl_source: declared
  description: Who the credential is.
  name: Flowral Workspace API
  slug: flowral-app-workspace-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/flowral-app/capabilities/flowral-app-capability-edges.yml
  title: Flowral Business Capability Map
  type: CapabilityMap
  url: capabilities/flowral-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flowral-app/agentic-access/flowral-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowral-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flowral-app/plans/flowral-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowral-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowral-app/rules/flowral-app-rules.yml
  title: ''
  type: Spectral
  url: rules/flowral-app-rules.yml
- group: design
  href: https://artifacts.apis.io/flowral-app/json-ld/flowral-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowral-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowral-app/vocabulary/flowral-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowral-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flowral-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flowral-app/data-model/flowral-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowral-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/flowral-app/errors/flowral-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowral-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowral-app/conformance/flowral-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowral-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/flowral-app/hosts/flowral-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowral-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowral-app/vendors/flowral-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowral-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowral.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowral.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flowral.app/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://flowral.app/api/reference
- group: auth
  href: https://artifacts.apis.io/flowral-app/scopes/flowral-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flowral-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/flowral-app/authentication/flowral-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowral-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flowral-app/security/flowral-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowral-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowral.app/
created: '2026-11-08'
description: Flowral provides a web‑based project management platform tailored for agencies, studios and service teams. It enables mapping client projects as dependent task flows, offering real‑time visibility of ready work, gating, templates, and detailed delivery reports. The solution is free for small teams and scales with paid plans, emphasizing collaboration and efficient handoffs.
image: https://flowral.app/img/og-cover.png
json_schemas:
- name: Attachment
  property_count: 6
  slug: flowral-app-attachment
- name: Brainstorm
  property_count: 9
  slug: flowral-app-brainstorm
- name: BrainstormSummary
  property_count: 8
  slug: flowral-app-brainstorm-summary
- name: Context
  property_count: 7
  slug: flowral-app-context
- name: FlowSummary
  property_count: 12
  slug: flowral-app-flow-summary
- name: IdeaComment
  property_count: 6
  slug: flowral-app-idea-comment
- name: Idea
  property_count: 10
  slug: flowral-app-idea
- name: Invite
  property_count: 5
  slug: flowral-app-invite
- name: Member
  property_count: 4
  slug: flowral-app-member
- name: NotificationDigest
  property_count: 10
  slug: flowral-app-notification-digest
- name: NotificationPreferences
  property_count: 7
  slug: flowral-app-notification-preferences
- name: Report
  property_count: 13
  slug: flowral-app-report
- name: SearchResult
  property_count: 5
  slug: flowral-app-search-result
- name: Share
  property_count: 5
  slug: flowral-app-share
- name: Task
  property_count: 13
  slug: flowral-app-task
- name: Token
  property_count: 4
  slug: flowral-app-token
- name: WorkItem
  property_count: 10
  slug: flowral-app-work-item
jsonld:
- class_count: 23
  name: Flowral App Context
  property_count: 94
  slug: flowral-app-context
layout: provider
modified: '2026-11-08'
name: Flowral
nav: Providers
network: true
overview: 'Flowral publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Brainstorms API, Flows API, and 7 more. Tagged areas include Project Management, Software-as-a-Service, Collaboration, Agencies, and Team.


  The Flowral catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flowral''s developer surface includes pricing, API reference, authentication, and 17 more developer resources.'
plans:
- name: Flowral Plans Pricing
  plan_count: 2
  slug: flowral-app-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Flowral API Rules
  rule_count: 73
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 15
  slug: flowral-app-rules
scopes:
- name: Flowral Scopes
  scope_count: 8
  slug: flowral-app-scopes
  summary_line: 8 scopes · clientCredentials
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flowral-app/flowral-app-2026-12-08T210059.png
security:
- kind: authentication
  name: Flowral Authentication
  slug: flowral-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Flowral Domain Security
  slug: flowral-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: flowral-app-auth-token-flow
  slug: flowral-app-auth-token-flow
  url: https://artifacts.apis.io/flowral-app/skills/flowral-app-auth-token-flow.md
- name: flowral-app-create-and-start-task
  slug: flowral-app-create-and-start-task
  url: https://artifacts.apis.io/flowral-app/skills/flowral-app-create-and-start-task.md
- name: flowral-app-team-manage-members
  slug: flowral-app-team-manage-members
  url: https://artifacts.apis.io/flowral-app/skills/flowral-app-team-manage-members.md
- name: flowral-app-use-template
  slug: flowral-app-use-template
  url: https://artifacts.apis.io/flowral-app/skills/flowral-app-use-template.md
slug: flowral-app
tags:
- Project Management
- Software-as-a-Service
- Collaboration
- Agencies
- Team
website: https://flowral.app/
---
