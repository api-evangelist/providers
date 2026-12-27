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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Omnara Agentic Access
  operation_count: 49
  slug: omnara-com-agentic-access
  summary_line: 49 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The auth API from Omnara — 5 operation(s) for auth.
  name: Omnara Auth API
  slug: omnara-com-auth-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The machines API from Omnara — 2 operation(s) for machines.
  name: Omnara Machines API
  slug: omnara-com-machines-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The relay API from Omnara — 2 operation(s) for relay.
  name: Omnara Relay API
  slug: omnara-com-relay-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The user_sessions API from Omnara — 9 operation(s) for user_sessions.
  name: Omnara User Sessions API
  slug: omnara-com-user-sessions-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The user-settings API from Omnara — 1 operation(s) for user-settings.
  name: Omnara User Settings API
  slug: omnara-com-user-settings-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The workspaces API from Omnara — 17 operation(s) for workspaces.
  name: Omnara Workspaces API
  slug: omnara-com-workspaces-api
- baseURL: https://api.omnara.com
  baseurl_source: declared
  description: The worktrees API from Omnara — 5 operation(s) for worktrees.
  name: Omnara Worktrees API
  slug: omnara-com-worktrees-api
artifact_total: 25
asyncapis:
- description: ''
  name: Omnara Com Webhooks
  slug: omnara-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/omnara-com/capabilities/omnara-com-capability-edges.yml
  title: Omnara Business Capability Map
  type: CapabilityMap
  url: capabilities/omnara-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/omnara-com/agentic-access/omnara-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omnara-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/omnara-com/plans/omnara-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omnara-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/rules/omnara-com-rules.yml
  title: ''
  type: Spectral
  url: rules/omnara-com-rules.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/json-ld/omnara-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnara-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnara-com/vocabulary/omnara-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnara-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/omnara-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/asyncapi/omnara-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/omnara-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/data-model/omnara-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnara-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/omnara-com/changelog/omnara-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omnara-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/conventions/omnara-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omnara-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/omnara-com/authentication/omnara-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omnara-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/errors/omnara-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omnara-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omnara-com/conformance/omnara-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnara-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnara-com/llms/omnara-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnara-com-llms.txt
- group: other
  href: https://artifacts.apis.io/omnara-com/a2a/omnara-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/omnara-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/omnara-com/well-known/omnara-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omnara-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/omnara-com/hosts/omnara-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnara-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/omnara-com/vendors/omnara-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omnara-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omnara.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omnara.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.omnara.com/changelog
- group: auth
  href: https://artifacts.apis.io/omnara-com/security/omnara-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnara-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnara.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omnara.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omnara.com/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omnara.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://omnara.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://omnara.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.omnara.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omnara-ai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Dc46sYk6e3
created: '2026-11-19'
description: Omnara is an open-source platform offering a unified API to build, deploy, and manage AI agents across any model, infrastructure, and cloud. It provides a single endpoint for developers to integrate agents into products, supporting features like stateful interactions, tool access, and customizable workflows. Backed by Y Combinator, Omnara targets teams and enterprises seeking scalable, secure agent solutions without building their own infrastructure.
image: https://www.omnara.com/social-card.png
json_schemas:
- name: CreateUserSessionRequest
  property_count: 8
  slug: omnara-com-create-user-session-request
- name: MachineRegisterRequest
  property_count: 8
  slug: omnara-com-machine-register-request
- name: UserSessionDescriptor
  property_count: 11
  slug: omnara-com-user-session-descriptor
- name: WorkspaceDescriptor
  property_count: 9
  slug: omnara-com-workspace-descriptor
- name: WorkspaceSessionLaunchRequest
  property_count: 8
  slug: omnara-com-workspace-session-launch-request
- name: WorktreeDescriptor
  property_count: 15
  slug: omnara-com-worktree-descriptor
jsonld:
- class_count: 104
  name: Omnara Com Context
  property_count: 176
  slug: omnara-com-context
layout: provider
modified: '2026-11-19'
name: Omnara
nav: Providers
network: true
overview: 'Omnara publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Machines API, Relay API, and 4 more. Tagged areas include Artificial Intelligence, Agents, Open Source, Platform, and Automation.


  The Omnara catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Omnara''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Omnara Plans Pricing
  plan_count: 5
  slug: omnara-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Omnara API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: omnara-com-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.57
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Omnara Authentication
  slug: omnara-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Omnara Domain Security
  slug: omnara-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: omnara-com-create-and-retrieve-user-session
  slug: omnara-com-create-and-retrieve-user-session
  url: https://artifacts.apis.io/omnara-com/skills/omnara-com-create-and-retrieve-user-session.md
- name: omnara-com-ensure-and-launch-workspace
  slug: omnara-com-ensure-and-launch-workspace
  url: https://artifacts.apis.io/omnara-com/skills/omnara-com-ensure-and-launch-workspace.md
- name: omnara-com-register-and-list-machines
  slug: omnara-com-register-and-list-machines
  url: https://artifacts.apis.io/omnara-com/skills/omnara-com-register-and-list-machines.md
- name: omnara-com-register-refresh-relay
  slug: omnara-com-register-refresh-relay
  url: https://artifacts.apis.io/omnara-com/skills/omnara-com-register-refresh-relay.md
- name: omnara-com-worktree-ensure-and-get
  slug: omnara-com-worktree-ensure-and-get
  url: https://artifacts.apis.io/omnara-com/skills/omnara-com-worktree-ensure-and-get.md
slug: omnara-com
tags:
- Artificial Intelligence
- Agents
- Open Source
- Platform
- Automation
website: https://omnara.com/
---
