---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for transaction management, payment authorization, agents, spending rules, analytics, and phone verification. Bearer-token authenticated; JSON envelope with cursor pagination.
  name: Sapiom REST API
  slug: sapiom-rest-api
artifact_total: 9
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sapiom.ai/
- group: commercial
  href: https://artifacts.apis.io/sapiom/plans/sapiom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sapiom-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.sapiom.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sapiom.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sapiom.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sapiom.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sapiom.ai/agents/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.sapiom.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sapiom
- group: start
  title: ''
  type: SignUp
  url: https://app.sapiom.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.sapiom.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.sapiom.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.sapiom.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.sapiom.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/sapiom/llms/sapiom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapiom-llms.txt
- group: agent
  href: https://artifacts.apis.io/sapiom/mcp/sapiom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sapiom-mcp.yml
- group: build
  href: https://artifacts.apis.io/sapiom/packages/sapiom-packages.yml
  title: ''
  type: Packages
  url: packages/sapiom-packages.yml
- group: build
  href: https://artifacts.apis.io/sapiom/packages/sapiom-packages.yml
  title: ''
  type: SDKs
  url: packages/sapiom-packages.yml
- group: build
  href: https://artifacts.apis.io/sapiom/cli/sapiom-cli.yml
  title: ''
  type: CLI
  url: cli/sapiom-cli.yml
- group: agent
  href: https://artifacts.apis.io/sapiom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sapiom/well-known/sapiom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sapiom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sapiom/authentication/sapiom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sapiom-authentication.yml
- group: design
  href: https://artifacts.apis.io/sapiom/conventions/sapiom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sapiom-conventions.yml
- group: design
  href: https://artifacts.apis.io/sapiom/errors/sapiom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sapiom-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/sapiom/rate-limits/sapiom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sapiom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sapiom/lifecycle/sapiom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sapiom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sapiom/conformance/sapiom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sapiom-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sapiom/security/sapiom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapiom-domain-security.yml
- group: start
  href: https://artifacts.apis.io/sapiom/sandbox/sapiom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sapiom-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sapiom/data-model/sapiom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sapiom-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/sapiom/terms/sapiom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sapiom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sapiom/privacy/sapiom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sapiom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sapiom/eligibility/sapiom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sapiom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sapiom/ai-preferences/sapiom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sapiom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sapiom/data-license/sapiom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sapiom-data-license.yml
created: '2026-07-17'
description: 'Sapiom is an execution engine for AI agents that gives agents and code instant, pay-per-use access to a catalog of paid capabilities through a single API key and wallet — no per-vendor accounts. Capabilities include web search and scraping, access to 400+ AI models, image/video generation, audio/text-to-speech, browser automation, compute sandboxes, databases (Postgres/Redis/vector/search), messaging and queues, file storage, private git repositories, GitHub export, email enrichment, domains/DNS, and phone verification. It is reachable three ways: a typed SDK client (@sapiom/tools / ctx.sapiom.*), a hosted remote MCP server (~130 tools), and a REST API (https://api.sapiom.ai/v1) for transaction, agent, spending-rule, and analytics management. Metered access is authorized via an x402 (HTTP 402) payment flow with per-agent spend rules. Sapiom is backed by Accel.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sapiom.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.sapiom.ai.
  name: Sapiom MCP Server
  slug: sapiom-mcp-yml
modified: '2026-07-21'
name: Sapiom
nav: Providers
network: true
overview: 'Sapiom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Infrastructure, and MCP.


  Sapiom''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 28 more developer resources.'
plans:
- name: Sapiom Plans Pricing
  plan_count: 0
  slug: sapiom-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Sapiom Rate Limits
  slug: sapiom-rate-limits
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 39.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 81.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 38.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sapiom/sapiom-2026-09-02T154410.png
security:
- kind: authentication
  name: Sapiom Authentication
  slug: sapiom-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Sapiom Domain Security
  slug: sapiom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sapiom-agent-builder
  slug: sapiom-agent-builder
  url: https://artifacts.apis.io/sapiom/skills/sapiom-agent-builder.md
- name: sapiom-deploy
  slug: sapiom-deploy
  url: https://artifacts.apis.io/sapiom/skills/sapiom-deploy.md
- name: use-sapiom
  slug: sapiom-use-sapiom
  url: https://artifacts.apis.io/sapiom/skills/sapiom-use-sapiom.md
slug: sapiom
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Infrastructure
- MCP
- API Gateway
- Payments
- Agentic Commerce
- Developer Tools
- SDK
website: https://www.sapiom.ai/
---
