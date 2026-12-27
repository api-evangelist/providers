---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 4
  name: Honen Agentic Access
  operation_count: 115
  slug: honen-com-agentic-access
  summary_line: 115 operations · 97 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Workspace Connector HTTP API providing POST /api/v1/{domain}/{action} endpoints.
  name: Honen Connector API
  slug: honen-connector-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The agents API from Honen — 6 operation(s) for agents.
  name: Honen Agents API
  slug: honen-com-agents-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The analytics API from Honen — 6 operation(s) for analytics.
  name: Honen Analytics API
  slug: honen-com-analytics-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The assignments API from Honen — 5 operation(s) for assignments.
  name: Honen Assignments API
  slug: honen-com-assignments-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The course-editor API from Honen — 1 operation(s) for course-editor.
  name: Honen Course Editor API
  slug: honen-com-course-editor-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The courses API from Honen — 7 operation(s) for courses.
  name: Honen Courses API
  slug: honen-com-courses-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The explore API from Honen — 13 operation(s) for explore.
  name: Honen Explore API
  slug: honen-com-explore-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The groups API from Honen — 8 operation(s) for groups.
  name: Honen Groups API
  slug: honen-com-groups-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The invites API from Honen — 4 operation(s) for invites.
  name: Honen Invites API
  slug: honen-com-invites-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The kb API from Honen — 35 operation(s) for kb.
  name: Honen Kb API
  slug: honen-com-kb-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The learning API from Honen — 19 operation(s) for learning.
  name: Honen Learning API
  slug: honen-com-learning-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The members API from Honen — 4 operation(s) for members.
  name: Honen Members API
  slug: honen-com-members-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The performance API from Honen — 4 operation(s) for performance.
  name: Honen Performance API
  slug: honen-com-performance-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The workspace API from Honen — 2 operation(s) for workspace.
  name: Honen Workspace API
  slug: honen-com-workspace-api
- baseURL: https://honen.com
  baseurl_source: declared
  description: The workspace-assistant API from Honen — 1 operation(s) for workspace-assistant.
  name: Honen Workspace Assistant API
  slug: honen-com-workspace-assistant-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/honen-com/capabilities/honen-com-capability-edges.yml
  title: Honen Business Capability Map
  type: CapabilityMap
  url: capabilities/honen-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/honen-com/agentic-access/honen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/honen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/honen-com/plans/honen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honen-com/rules/honen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/honen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/honen-com/json-ld/honen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/honen-com/vocabulary/honen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honen-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/honen-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/honen-com/data-model/honen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honen-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/honen-com/changelog/honen-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/honen-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/honen-com/conventions/honen-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/honen-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/honen-com/conventions/honen-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/honen-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/honen-com/authentication/honen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honen-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/honen-com/errors/honen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/honen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/honen-com/conformance/honen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honen-com/llms/honen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/honen-com/well-known/honen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/honen-com/hosts/honen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/honen-com/vendors/honen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honen.com/terms
- group: operate
  title: ''
  type: Support
  url: https://honen.com/support
- group: start
  title: ''
  type: SignUp
  url: https://honen.com/signup?redirect=%2Fdashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honen.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://honen.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://honen.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://honen.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://honen.com/developers
- group: company
  title: ''
  type: Blog
  url: https://honen.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://honen.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://honen.com/changelog
- group: auth
  href: https://artifacts.apis.io/honen-com/security/honen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honen.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://honen.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Honen provides a teaching and learning infrastructure that connects knowledge authoring, delivery, and measurement. It turns source material into learning content, offers AI‑generated courses, supports integration with existing LMSs via LTI, SCORM, or cmi5, and tracks learner progress with detailed reporting. The platform is free to start and aims at individuals, educators, teams, schools, and organizations seeking scalable education solutions.
image: https://honen.com/og-home-v3.png
jsonld:
- class_count: 1
  name: Honen Com Context
  property_count: 2
  slug: honen-com-context
layout: provider
modified: '2026-11-11'
name: Honen
nav: Providers
network: true
overview: 'Honen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Analytics API, Assignments API, and 12 more. Tagged areas include Course Authoring and Workforce Training.


  The Honen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Honen''s developer surface includes changelog, authentication, support, signup flow, pricing, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: Honen Plans Pricing
  plan_count: 2
  slug: honen-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Honen API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: honen-com-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.26
  coverage:
    artifact_dirs: 27
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/honen-com/honen-com-2026-12-08T214933.png
security:
- kind: authentication
  name: Honen Authentication
  slug: honen-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Honen Domain Security
  slug: honen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: honen-com-record-performance
  slug: honen-com-record-performance
  url: https://artifacts.apis.io/honen-com/skills/honen-com-record-performance.md
- name: honen-com-run-agent-with-files
  slug: honen-com-run-agent-with-files
  url: https://artifacts.apis.io/honen-com/skills/honen-com-run-agent-with-files.md
- name: honen-com-workspace-update
  slug: honen-com-workspace-update
  url: https://artifacts.apis.io/honen-com/skills/honen-com-workspace-update.md
slug: honen-com
tags:
- Course Authoring
- Workforce Training
website: https://honen.com/
---
