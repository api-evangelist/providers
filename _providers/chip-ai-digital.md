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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) for Чип that gives coding agents such as Claude Code, Cursor, Codex CLI, Windsurf, Cline and VS Code persistent project memory - decisions, session summaries, a kno
  name: Chip MCP
  slug: chip-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/chip-ai-digital/rate-limits/chip-ai-digital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chip-ai-digital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chip-ai-digital/plans/chip-ai-digital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chip-ai-digital-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chip-ai-digital/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/chip-ai-digital/changelog/chip-ai-digital-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chip-ai-digital-changelog.yml
- group: design
  href: https://artifacts.apis.io/chip-ai-digital/conventions/chip-ai-digital-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chip-ai-digital-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chip-ai-digital/authentication/chip-ai-digital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chip-ai-digital-authentication.yml
- group: design
  href: https://artifacts.apis.io/chip-ai-digital/lifecycle/chip-ai-digital-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chip-ai-digital-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/chip-ai-digital/mcp/chip-ai-digital-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chip-ai-digital-mcp.yml
- group: other
  href: https://artifacts.apis.io/chip-ai-digital/hosts/chip-ai-digital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chip-ai-digital-hosts.yml
- group: build
  href: https://artifacts.apis.io/chip-ai-digital/integrations/chip-ai-digital-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chip-ai-digital-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/chip-ai-digital/packages/chip-ai-digital-packages.yml
  title: ''
  type: SDKs
  url: packages/chip-ai-digital-packages.yml
- group: build
  href: https://artifacts.apis.io/chip-ai-digital/packages/chip-ai-digital-packages.yml
  title: ''
  type: Packages
  url: packages/chip-ai-digital-packages.yml
- group: auth
  href: https://artifacts.apis.io/chip-ai-digital/security/chip-ai-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chip-ai-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chip-ai.digital/
- group: docs
  title: ''
  type: Documentation
  url: https://chip-ai.digital/guides
- group: company
  title: ''
  type: Blog
  url: https://chip-ai.digital/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://chip-ai.digital/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.chip-ai.digital/register
- group: start
  title: ''
  type: Login
  url: https://my.chip-ai.digital/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chip-ai.digital/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chip-ai.digital/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chip-ai.digital/privacy
- group: commercial
  href: https://artifacts.apis.io/chip-ai-digital/terms/chip-ai-digital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chip-ai-digital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chip-ai-digital/privacy/chip-ai-digital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chip-ai-digital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chip-ai-digital/eligibility/chip-ai-digital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chip-ai-digital-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chip-ai-digital/data-license/chip-ai-digital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chip-ai-digital-data-license.yml
created: '2026-11-03'
description: Чип (Chip AI) is a Russian-language AI assistant service at chip-ai.digital, available on the web and as a Telegram bot (@ChipAI_robot). It answers questions with web search and cited sources, analyzes photos, generates images, sets reminders and remembers user context, and can convene several agents at a 'table' for complex questions. It also offers a community of user-authored agents and an MCP server that gives coding agents such as Claude Code and Cursor persistent project memory (decisions, tasks, knowledge map), with free and paid plans billed in rubles.
examples:
- key_count: 3
  name: Чип (Chip AI) Mcp Tools List
  slug: chip-ai-digital-mcp-tools-list
image: https://chip-ai.digital/og.png
json_schemas:
- name: Chip MCP tool input schemas
  property_count: 0
  slug: chip-ai-digital-mcp-tool-inputs
layout: provider
mcp_servers:
- description: Remote MCP server at chip-ai.digital over streamable HTTP requiring an API key; 32 tools listed.
  name: Чип (Chip AI) MCP Server
  slug: chip
modified: '2026-11-03'
name: Чип (Chip AI)
nav: Providers
network: true
overview: 'Чип (Chip AI) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Assistant, Chatbots, and Telegram.


  Чип (Chip AI)''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Чип (Chip AI) Plans Pricing
  plan_count: 5
  slug: chip-ai-digital-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Чип (Chip AI) Rate Limits
  slug: chip-ai-digital-rate-limits
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 41.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.4
    catalog_earned_first_party: 24.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chip-ai-digital/chip-ai-digital-2026-12-08T195942.png
security:
- kind: authentication
  name: Чип (Chip AI) Authentication
  slug: chip-ai-digital-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Чип (Chip AI) Domain Security
  slug: chip-ai-digital-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: finish
  slug: chip-ai-digital-finish
  url: https://artifacts.apis.io/chip-ai-digital/skills/chip-ai-digital-finish.md
- name: start
  slug: chip-ai-digital-start
  url: https://artifacts.apis.io/chip-ai-digital/skills/chip-ai-digital-start.md
slug: chip-ai-digital
tags:
- Company
- Artificial Intelligence
- AI Assistant
- Chatbots
- Telegram
- MCP
- Agents
- Russian
website: https://chip-ai.digital/
---
