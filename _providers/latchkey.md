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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.latchkey.dev
  baseurl_source: declared
  description: Create, submit, observe and cancel runner jobs.
  name: Latchkey Jobs API Jobs API
  phrasing_intents:
  - id: createJob
    intent: Create a job to run a command
    question: How do I run a shell command on a fresh Ubuntu machine?
  - id: listJobs
    intent: List recent jobs
    question: Which jobs has my organization run recently?
  - id: getJob
    intent: Get a job's status
    question: Has my job finished yet?
  - id: submitJob
    intent: Submit a job for execution
    question: How do I start a job that's sitting in created state?
  - id: setBatchBudget
    intent: Set a batch's budget
    question: How do I cap how much a batch of jobs costs?
  - id: getJobLogs
    intent: Stream a job's logs
    question: How do I watch a job's output as it runs?
  - id: cancelJob
    intent: Cancel a running or queued job
    question: How do I stop a job that hasn't started yet?
  phrasing_ops: 7
  slug: latchkey-jobs-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/latchkey/capabilities/latchkey-capability-edges.yml
  title: Latchkey Jobs API Business Capability Map
  type: CapabilityMap
  url: capabilities/latchkey-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://latchkey.dev/blog/rss.xml
- group: agent
  title: ''
  type: MCPServer
  url: https://latchkey.dev/mcp
- group: agent
  href: https://artifacts.apis.io/latchkey/mcp/latchkey-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/latchkey-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://latchkey.dev/
- group: auth
  href: https://artifacts.apis.io/latchkey/security/latchkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/latchkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/latchkey/security/latchkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latchkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/latchkey/authentication/latchkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/latchkey-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://latchkey.dev/documentation/security-architecture
- group: auth
  href: https://artifacts.apis.io/latchkey/well-known/latchkey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latchkey-security.txt
- group: agent
  href: https://artifacts.apis.io/latchkey/well-known/latchkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latchkey-well-known.yml
- group: build
  href: https://artifacts.apis.io/latchkey/packages/latchkey-packages.yml
  title: ''
  type: Packages
  url: packages/latchkey-packages.yml
- group: build
  href: https://artifacts.apis.io/latchkey/cli/latchkey-cli.yml
  title: ''
  type: CLI
  url: cli/latchkey-cli.yml
- group: design
  href: https://artifacts.apis.io/latchkey/conventions/latchkey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/latchkey-conventions.yml
- group: design
  href: https://artifacts.apis.io/latchkey/conventions/latchkey-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/latchkey-conventions.yml
- group: design
  href: https://artifacts.apis.io/latchkey/errors/latchkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latchkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latchkey/lifecycle/latchkey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/latchkey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/latchkey/conformance/latchkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latchkey-conformance.yml
- group: design
  href: https://artifacts.apis.io/latchkey/data-model/latchkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latchkey-data-model.yml
- group: other
  href: https://artifacts.apis.io/latchkey/overlays/latchkey-jobs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/latchkey-jobs-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/latchkey/plans/latchkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latchkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/latchkey/rate-limits/latchkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/latchkey-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/latchkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://latchkey.dev/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://latchkey.dev/documentation/quickstart
- group: operate
  title: ''
  type: Support
  url: https://latchkey.dev/support
- group: company
  title: ''
  type: Blog
  url: https://latchkey.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://latchkey.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latchkey.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latchkey.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://latchkey.dev/dashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/latchkey-dev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/latchkey-dev/CI-Doctor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/latchkey-dev/gusset
created: '2026-09-06'
description: Managed ephemeral GitHub Actions runners that repair failing builds mid-run. The Jobs API gives coding agents and CI systems direct access to a fresh Ubuntu 24.04 x86_64 runner that runs one command and is then destroyed, with a hosted MCP server, CLI, and llms.txt for agent-native access.
finops:
- has_sources: true
  method: derived
  name: Latchkey Jobs API Finops
  primary_unit: minute (2 vcpu, 8 gb)
  service_category: ''
  slug: latchkey-finops
  template: false
image: https://latchkey.dev/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: Latchkey Jobs API MCP Server
  slug: mcp
modified: '2026-10-06'
name: Latchkey Jobs API
nav: Providers
network: true
overview: 'Latchkey Jobs API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Jobs API. Tagged areas include CI/CD, DevOps, GitHub Actions, Ephemeral Compute, and Build & Test Infrastructure.


  The Latchkey Jobs API catalog on APIs.io includes 1 Spectral governance ruleset.


  Latchkey Jobs API''s developer surface includes authentication, CLI, documentation, getting-started guide, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Latchkey Jobs API Plans Pricing
  plan_count: 9
  slug: latchkey-plans-pricing
- name: Latchkey Jobs API Price Estimates
  plan_count: 0
  slug: latchkey-price-estimates
random_paper: 13
rate_limits:
- limit_count: 3
  name: Latchkey Jobs API Rate Limits
  slug: latchkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Latchkey Jobs API API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: latchkey-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.48
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 67.1
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/latchkey/latchkey-2026-10-11T110327.png
security:
- kind: authentication
  name: Latchkey Jobs API Authentication
  slug: latchkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Latchkey Jobs API Domain Security
  slug: latchkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Latchkey Jobs API Vulnerability Disclosure
  slug: latchkey-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ci-doctor
  slug: latchkey-ci-doctor
  url: https://artifacts.apis.io/latchkey/skills/latchkey-ci-doctor.md
- name: latchkey-cli
  slug: latchkey-cli-skill
  url: https://artifacts.apis.io/latchkey/skills/latchkey-cli-skill.md
- name: latchkey-run-and-verify-job
  slug: latchkey-run-and-verify-job
  url: https://artifacts.apis.io/latchkey/skills/latchkey-run-and-verify-job.md
slug: latchkey
tags:
- CI/CD
- DevOps
- GitHub Actions
- Ephemeral Compute
- Build & Test Infrastructure
- Agent-Native
- AI Coding Agents
- Developer Tools
website: https://latchkey.dev/
---
