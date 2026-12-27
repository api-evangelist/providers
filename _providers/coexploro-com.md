---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    openapi_examples: false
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
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (Streamable HTTP, no sign-in, no API key) that lets AI agents read coExploro sample product teardowns and corpus scorecards.
  name: coExploro MCP Server
  slug: coexploro-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/coexploro-com/rate-limits/coexploro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coexploro-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coexploro-com/plans/coexploro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coexploro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coexploro-com/conventions/coexploro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coexploro-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coexploro-com/authentication/coexploro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coexploro-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coexploro-com/llms/coexploro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coexploro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coexploro-com/mcp/coexploro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coexploro-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/coexploro-com/hosts/coexploro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coexploro-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coexploro-com/integrations/coexploro-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coexploro-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/coexploro-com/security/coexploro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coexploro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coexploro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coexploro.com/mcp
- group: docs
  title: ''
  type: Guides
  url: https://coexploro.com/guides
- group: company
  title: ''
  type: About
  url: https://coexploro.com/about
- group: other
  title: ''
  type: Methodology
  url: https://coexploro.com/methodology
- group: commercial
  title: ''
  type: Pricing
  url: https://coexploro.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@coexploro.com
- group: start
  title: ''
  type: SignUp
  url: https://coexploro.com/register
- group: start
  title: ''
  type: Login
  url: https://coexploro.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coexploro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coexploro.com/privacy
- group: commercial
  href: https://artifacts.apis.io/coexploro-com/terms/coexploro-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coexploro-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coexploro-com/privacy/coexploro-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coexploro-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coexploro-com/eligibility/coexploro-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coexploro-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coexploro-com/ai-preferences/coexploro-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coexploro-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coexploro.com/.well-known/skills/index.json
created: '2026-11-04'
description: coExploro is an independent, founder-run SaaS product for AI competitor analysis and UX audits. Paste a competitor URL and four AI analysts (PM, Marketing, UX and Designer) read screenshots of the live product's public pages and return a dated product teardown with scored findings across six UX dimensions, plus Compare, Deep Report and Watch modes. It publishes a public remote MCP server (Streamable HTTP at https://api.coexploro.com/mcp, no sign-in or API key) that lets agents such as Claude, ChatGPT and Cursor read coExploro sample teardowns and corpus scorecards.
image: https://coexploro.com/og/home
layout: provider
mcp_servers:
- description: 'Read coExploro product teardowns: overall, UX and persona scores and top findings.'
  name: coExploro MCP Server
  slug: coexploro
modified: '2026-11-04'
name: coExploro
nav: Providers
network: true
overview: 'coExploro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Competitor Analysis, UX Audit, Product Teardown, and Artificial Intelligence.


  coExploro''s developer surface includes authentication, documentation, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: coExploro Plans Pricing
  plan_count: 5
  slug: coexploro-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: coExploro Rate Limits
  slug: coexploro-com-rate-limits
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: coExploro Authentication
  slug: coexploro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: coExploro Domain Security
  slug: coexploro-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coexploro-com
tags:
- Company
- Competitor Analysis
- UX Audit
- Product Teardown
- Artificial Intelligence
- MCP
- Software-as-a-Service
website: https://coexploro.com/
---
