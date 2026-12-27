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
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: AgileHero Agentic Access
  operation_count: 40
  slug: agilehero-io-agentic-access
  summary_line: 40 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.agilehero.io
  baseurl_source: declared
  description: The token owner, their workspaces and the workspace members.
  name: AgileHero Account API
  slug: agilehero-io-account-api
- baseURL: https://api.agilehero.io
  baseurl_source: declared
  description: Cards on a project's board, and their labels, assignees, relations, checklists and comments.
  name: AgileHero Cards API
  slug: agilehero-io-cards-api
- baseURL: https://api.agilehero.io
  baseurl_source: declared
  conformant_ops: 1
  description: OAuth protected-resource metadata.
  name: AgileHero Discovery API
  slug: agilehero-io-discovery-api
- baseURL: https://api.agilehero.io
  baseurl_source: declared
  description: Projects, and the lists, labels and epics of a project.
  name: AgileHero Projects API
  slug: agilehero-io-projects-api
- baseURL: https://api.agilehero.io
  baseurl_source: declared
  description: Outbound webhook endpoints (REST Hooks subscribe, unsubscribe, list and sample). Workspace owners and admins only.
  name: AgileHero Webhooks API
  slug: agilehero-io-webhooks-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/agilehero-io/capabilities/agilehero-io-capability-edges.yml
  title: AgileHero Business Capability Map
  type: CapabilityMap
  url: capabilities/agilehero-io-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://agilehero.io/docs/mcp/
- group: agent
  href: https://artifacts.apis.io/agilehero-io/agentic-access/agilehero-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agilehero-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agilehero-io/plans/agilehero-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agilehero-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/rules/agilehero-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agilehero-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/json-ld/agilehero-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agilehero-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agilehero-io/vocabulary/agilehero-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agilehero-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agilehero-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/data-model/agilehero-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agilehero-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agilehero-io/changelog/agilehero-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agilehero-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/conventions/agilehero-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agilehero-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agilehero-io/authentication/agilehero-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agilehero-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/errors/agilehero-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agilehero-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agilehero-io/conformance/agilehero-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agilehero-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agilehero-io/llms/agilehero-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agilehero-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agilehero-io/well-known/agilehero-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agilehero-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agilehero-io/hosts/agilehero-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agilehero-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agilehero-io/vendors/agilehero-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agilehero-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://agilehero.io/sign-up/
- group: operate
  title: ''
  type: Roadmap
  url: https://agilehero.io/features/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agilehero.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agilehero-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://agilehero.io/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.agilehero.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://agilehero.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/agilehero-io/scopes/agilehero-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agilehero-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/agilehero-io/security/agilehero-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilehero-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agilehero.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://agilehero.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agilehero.io/terms/
- group: commercial
  href: https://artifacts.apis.io/agilehero-io/terms/agilehero-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agilehero-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agilehero-io/privacy/agilehero-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agilehero-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agilehero-io/eligibility/agilehero-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agilehero-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agilehero-io/ai-preferences/agilehero-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agilehero-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agilehero-io/data-license/agilehero-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agilehero-io-data-license.yml
created: '2026-11-01'
description: AgileHero provides an all‑in‑one agile project management tool for teams and AI agents, featuring kanban boards, backlogs, roadmaps, whiteboards, retrospectives, wikis and metrics. The platform offers a free starter tier with no credit‑card required, and integrates with popular services. It aims to streamline workflow, improve visibility, and support AI‑enhanced planning across the software development lifecycle.
finops:
- has_sources: true
  method: derived
  name: AgileHero Finops
  primary_unit: subscription
  service_category: ''
  slug: agilehero-io-finops
  template: false
image: https://agilehero.io/og/home.png
json_schemas:
- name: CardCreate
  property_count: 10
  slug: agilehero-io-card-create
- name: Card
  property_count: 15
  slug: agilehero-io-card
- name: CardUpdate
  property_count: 8
  slug: agilehero-io-card-update
- name: Comment
  property_count: 9
  slug: agilehero-io-comment
- name: EpicDetail
  property_count: 12
  slug: agilehero-io-epic-detail
- name: Epic
  property_count: 11
  slug: agilehero-io-epic
- name: Label
  property_count: 4
  slug: agilehero-io-label
- name: ListCreate
  property_count: 4
  slug: agilehero-io-list-create
- name: List
  property_count: 9
  slug: agilehero-io-list
- name: ListUpdate
  property_count: 2
  slug: agilehero-io-list-update
- name: Me
  property_count: 3
  slug: agilehero-io-me
- name: Member
  property_count: 3
  slug: agilehero-io-member
- name: ProtectedResourceMetadata
  property_count: 5
  slug: agilehero-io-protected-resource-metadata
- name: WebhookEndpoint
  property_count: 10
  slug: agilehero-io-webhook-endpoint
- name: WebhookEvent
  property_count: 9
  slug: agilehero-io-webhook-event
- name: Workspace
  property_count: 4
  slug: agilehero-io-workspace
jsonld:
- class_count: 28
  name: Agilehero Io Context
  property_count: 62
  slug: agilehero-io-context
layout: provider
modified: '2026-11-01'
name: AgileHero
nav: Providers
network: true
overview: 'AgileHero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Cards API, Discovery API, and 2 more. Tagged areas include Company, Project Management, Agile, AI Integration, and Collaboration.


  The AgileHero catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgileHero''s developer surface includes documentation, changelog, authentication, signup flow, API reference, pricing, and 29 more developer resources.'
plans:
- name: AgileHero Plans Pricing
  plan_count: 2
  slug: agilehero-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: AgileHero API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: agilehero-io-rules
scopes:
- name: AgileHero Scopes
  scope_count: 2
  slug: agilehero-io-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.79
  coverage:
    artifact_dirs: 36
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agilehero-io/agilehero-io-2026-12-08T091924.png
security:
- kind: authentication
  name: AgileHero Authentication
  slug: agilehero-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgileHero Domain Security
  slug: agilehero-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agilehero-io-create-card-with-label-and-assignee
  slug: agilehero-io-create-card-with-label-and-assignee
  url: https://artifacts.apis.io/agilehero-io/skills/agilehero-io-create-card-with-label-and-assignee.md
- name: agilehero-io-manage-project-lists
  slug: agilehero-io-manage-project-lists
  url: https://artifacts.apis.io/agilehero-io/skills/agilehero-io-manage-project-lists.md
- name: agilehero-io-manage-webhook-endpoints
  slug: agilehero-io-manage-webhook-endpoints
  url: https://artifacts.apis.io/agilehero-io/skills/agilehero-io-manage-webhook-endpoints.md
slug: agilehero-io
tags:
- Company
- Project Management
- Agile
- AI Integration
- Collaboration
website: https://agilehero.io/
---
