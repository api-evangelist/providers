---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Ellipsis coding-agent platform. Start and manage agent sessions, read back typed results and transcripts, manage agent configs, defaults and templates, set sandbox variables, list int
  name: Ellipsis API
  slug: ellipsis-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ellipsis.dev/
- group: auth
  href: https://artifacts.apis.io/ellipsis/security/ellipsis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellipsis-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://app.ellipsis.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.ellipsis.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.ellipsis.dev/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ellipsis.dev/docs/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.ellipsis.dev/support
- group: company
  title: ''
  type: Blog
  url: https://www.ellipsis.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ellipsis-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ellipsis.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.ellipsis.dev/install
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ellipsis.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ellipsis.dev/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ellipsis.dev
- group: auth
  title: ''
  type: Compliance
  url: https://www.ellipsis.dev/platform/security
- group: build
  href: https://artifacts.apis.io/ellipsis/cli/ellipsis-cli.yml
  title: ''
  type: CLI
  url: cli/ellipsis-cli.yml
- group: build
  href: https://artifacts.apis.io/ellipsis/packages/ellipsis-packages.yml
  title: ''
  type: Packages
  url: packages/ellipsis-packages.yml
- group: auth
  href: https://artifacts.apis.io/ellipsis/authentication/ellipsis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ellipsis-authentication.yml
- group: design
  href: https://artifacts.apis.io/ellipsis/conventions/ellipsis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ellipsis-conventions.yml
- group: design
  href: https://artifacts.apis.io/ellipsis/lifecycle/ellipsis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ellipsis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ellipsis/conformance/ellipsis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ellipsis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ellipsis/llms/ellipsis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ellipsis-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ellipsis/terms/ellipsis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ellipsis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ellipsis/privacy/ellipsis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ellipsis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ellipsis/eligibility/ellipsis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ellipsis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ellipsis/ai-preferences/ellipsis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ellipsis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ellipsis/data-license/ellipsis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ellipsis-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ellipsis-dev/cli
created: '2026-07-17'
description: Ellipsis is a managed cloud platform for running autonomous coding agents at scale. Engineering teams define agents as YAML config files that live in their repositories, and Ellipsis runs them in isolated, ephemeral sandboxes to review pull requests, fix bugs, build features, and investigate production issues. Agents trigger automatically on cron schedules, GitHub pull-request lifecycle events, or @ellipsis-dev mentions, and can also be launched on demand from the dashboard, the REST API, or the `agent` CLI. The platform runs Claude, Codex, and Gemini models, enforces hard budget caps and scoped per-session credentials, retains zero source code, and provides full observability with audit trails and replayable execution. Ellipsis (YC W24) serves 400+ engineering teams across 67,000+ connected repositories.
image: https://www.ellipsis.dev/brand/lockup-dark-transparent.png
layout: provider
modified: '2026-07-19'
name: Ellipsis
nav: Providers
network: true
overview: 'Ellipsis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Review, AI Agents, Coding Agents, and Developer Tools.


  Ellipsis'' developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 36.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 37.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ellipsis/ellipsis-2026-07-25T213149.png
security:
- kind: authentication
  name: Ellipsis Authentication
  slug: ellipsis-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ellipsis Domain Security
  slug: ellipsis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ellipsis
tags:
- Company
- Code Review
- AI Agents
- Coding Agents
- Developer Tools
- Software Development
- Automation
- DevOps
- Pull Requests
website: https://www.ellipsis.dev/
---
