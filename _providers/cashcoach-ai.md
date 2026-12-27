---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server that lets an external AI assistant (Claude, ChatGPT, Gemini, Grok, Perplexity) ask read-only questions about a user''s CashCoach spending, goals, recurring payments and transactions. '
  name: CashCoach MCP Server
  slug: cashcoach-mcp
- description: 'Public, anonymous MCP server (serverInfo cashcoach-tools 1.0.0, "CashCoach calculators") exposing stateless US and Canadian mortgage, affordability, savings, credit card payoff, refinance, FIRE, rent '
  name: CashCoach Calculators MCP Server
  slug: cashcoach-tools-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/cashcoach-ai/rate-limits/cashcoach-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cashcoach-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/cashcoach-ai/changelog/cashcoach-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cashcoach-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/cashcoach-ai/conventions/cashcoach-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cashcoach-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cashcoach-ai/authentication/cashcoach-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cashcoach-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cashcoach-ai/scopes/cashcoach-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cashcoach-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cashcoach-ai/lifecycle/cashcoach-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cashcoach-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cashcoach-ai/lifecycle/cashcoach-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cashcoach-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cashcoach-ai/conformance/cashcoach-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cashcoach-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cashcoach-ai/llms/cashcoach-ai-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashcoach-ai-www-llms.txt
- group: agent
  href: https://artifacts.apis.io/cashcoach-ai/llms/cashcoach-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashcoach-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cashcoach-ai/well-known/cashcoach-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cashcoach-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cashcoach-ai/hosts/cashcoach-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cashcoach-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cashcoach-ai/integrations/cashcoach-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cashcoach-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cashcoach.ai/
- group: auth
  href: https://artifacts.apis.io/cashcoach-ai/security/cashcoach-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashcoach-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cashcoach.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cashcoach.ai/start/first-steps/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cashcoach.ai/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.cashcoach.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.cashcoach.ai/sign-in
- group: operate
  title: ''
  type: Support
  url: https://www.cashcoach.ai/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.cashcoach.ai/faq
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.cashcoach.ai/llms.txt
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://docs.cashcoach.ai/ai/mcp/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cashcoach.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashcoach.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cashcoach-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/cashcoachai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CashCoachAI
created: '2026-12-24'
description: CashCoach (also published as Cash Coach AI in the app stores) is an AI budgeting app and personal money coach operated by KT Financial Corp., a Delaware company. Users connect bank accounts through Plaid to track spending, budgets, savings goals and recurring payments on web and mobile, get advice from a built-in AI coach, and can connect their own AI assistant (Claude, ChatGPT, Gemini, Grok, Perplexity) to their CashCoach data via MCP (Model Context Protocol).
examples:
- key_count: 3
  name: CashCoach Tools Mcp Tools List
  slug: cashcoach-ai-tools-mcp-tools-list
image: https://www.cashcoach.ai/media/og/index.png
layout: provider
mcp_servers:
- description: ''
  name: CashCoach MCP Server
  slug: mcp
- description: ''
  name: CashCoach MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: CashCoach
nav: Providers
network: true
overview: 'CashCoach is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Budgeting, Artificial Intelligence, and MCP.


  CashCoach''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, support, FAQ, and 22 more developer resources.'
plans:
- name: CashCoach Plans Pricing
  plan_count: 0
  slug: cashcoach-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: CashCoach Rate Limits
  slug: cashcoach-ai-rate-limits
scopes:
- name: CashCoach Scopes
  scope_count: 6
  slug: cashcoach-ai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 30.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CashCoach Authentication
  slug: cashcoach-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CashCoach Domain Security
  slug: cashcoach-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cashcoach-ai
tags:
- Company
- Personal Finance
- Budgeting
- Artificial Intelligence
- MCP
- Fintech
- Consumer
website: https://www.cashcoach.ai/
---
