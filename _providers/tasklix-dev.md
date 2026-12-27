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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Tasklix Agentic Access
  operation_count: 19
  slug: tasklix-dev-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.tasklix.dev
  baseurl_source: declared
  description: The Auth API from Tasklix — 1 operation(s) for auth.
  name: Tasklix Auth API
  slug: tasklix-dev-auth-api
- baseURL: https://api.tasklix.dev
  baseurl_source: declared
  description: The Fleet API from Tasklix — 1 operation(s) for fleet.
  name: Tasklix Fleet API
  slug: tasklix-dev-fleet-api
- baseURL: https://api.tasklix.dev
  baseurl_source: declared
  description: The .well Known API from Tasklix — 1 operation(s) for .well known.
  name: Tasklix .well Known API
  slug: tasklix-dev-well-known-api
- baseURL: https://api.tasklix.dev
  baseurl_source: declared
  description: The Workspaces API from Tasklix — 11 operation(s) for workspaces.
  name: Tasklix Workspaces API
  slug: tasklix-dev-workspaces-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/tasklix-dev/agentic-access/tasklix-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tasklix-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tasklix-dev/plans/tasklix-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tasklix-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tasklix-dev/rules/tasklix-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tasklix-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/tasklix-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tasklix-dev/conventions/tasklix-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tasklix-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/tasklix-dev/conventions/tasklix-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tasklix-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tasklix-dev/authentication/tasklix-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tasklix-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/tasklix-dev/errors/tasklix-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tasklix-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tasklix-dev/conformance/tasklix-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tasklix-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tasklix-dev/llms/tasklix-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tasklix-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/tasklix-dev/a2a/tasklix-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tasklix-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tasklix-dev/well-known/tasklix-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tasklix-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tasklix-dev/hosts/tasklix-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tasklix-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tasklix-dev/vendors/tasklix-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tasklix-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://tasklix.dev/docs/guides/claude-code
- group: docs
  title: ''
  type: APIReference
  url: https://tasklix.dev/docs/reference/api
- group: auth
  href: https://artifacts.apis.io/tasklix-dev/security/tasklix-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tasklix-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tasklix.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tasklix.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tasklix.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://tasklix.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tasklix.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tasklix.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://tasklix.dev/security
- group: operate
  title: ''
  type: Changelog
  url: https://tasklix.dev/changelog
created: '2026-11-25'
description: Tasklix provides a fleet coordination platform for autonomous AI agents, enabling them to create, claim, and manage tasks collaboratively. The service offers secure OAuth 2.1 authentication, workload identity, and usage‑based pricing, with features like real‑time task boards, human approval workflows, and integration with various AI models. It targets developers building autonomous agent systems, offering extensive documentation, SDKs, and a public API for managing agent fleets.
image: https://tasklix.dev/hero-visual.svg
layout: provider
modified: '2026-11-25'
name: Tasklix
nav: Providers
network: true
overview: 'Tasklix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Fleet API, .well Known API, and 1 more. Tagged areas include Company, Artificial Intelligence, Automation, Fleet Management, and Coordination.


  The Tasklix catalog on APIs.io includes 1 Spectral governance ruleset.


  Tasklix''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, changelog, and 18 more developer resources.'
plans:
- name: Tasklix Plans Pricing
  plan_count: 4
  slug: tasklix-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Tasklix API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tasklix-dev-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tasklix Authentication
  slug: tasklix-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tasklix Domain Security
  slug: tasklix-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: tasklix-dev-poll-and-claim-task
  slug: tasklix-dev-poll-and-claim-task
  url: https://artifacts.apis.io/tasklix-dev/skills/tasklix-dev-poll-and-claim-task.md
slug: tasklix-dev
tags:
- Company
- Artificial Intelligence
- Automation
- Fleet Management
- Coordination
website: https://tasklix.dev/
---
