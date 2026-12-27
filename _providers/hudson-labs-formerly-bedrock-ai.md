---
access_model:
  confidence: high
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP connector that exposes Hudson Labs Co-Analyst (public-company research, screening such as start_screen, SEC filings, transcripts, guidance and forensic risk) to Claude. It authenticates wit
  name: Hudson Labs Co-Analyst MCP Server
  slug: hudson-labs-co-analyst-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/rate-limits/hudson-labs-formerly-bedrock-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hudson-labs-formerly-bedrock-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/plans/hudson-labs-formerly-bedrock-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hudson-labs-formerly-bedrock-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/authentication/hudson-labs-formerly-bedrock-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hudson-labs-formerly-bedrock-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/scopes/hudson-labs-formerly-bedrock-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hudson-labs-formerly-bedrock-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/conformance/hudson-labs-formerly-bedrock-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hudson-labs-formerly-bedrock-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/llms/hudson-labs-formerly-bedrock-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hudson-labs-formerly-bedrock-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/well-known/hudson-labs-formerly-bedrock-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hudson-labs-formerly-bedrock-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/hosts/hudson-labs-formerly-bedrock-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hudson-labs-formerly-bedrock-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/integrations/hudson-labs-formerly-bedrock-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hudson-labs-formerly-bedrock-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.hudson-labs.com/
- group: auth
  href: https://artifacts.apis.io/hudson-labs-formerly-bedrock-ai/security/hudson-labs-formerly-bedrock-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hudson-labs-formerly-bedrock-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hudson-labs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hudson-labs.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.hudson-labs.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://platform.hudson-labs.com/
- group: auth
  title: ''
  type: Security
  url: https://www.hudson-labs.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hudson-labs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hudson-labs.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.hudson-labs.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hudson-labs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/HudsonLabs
coverage:
  checked: '2026-12-16'
  detail: Hudson Labs documents only a remote MCP connector at platform.hudson-labs.com/api/mcp (OAuth, Institutional plans only, answers 401 anonymously) and routes its "API and data feeds" offering to Book a demo, with no public API reference, OpenAPI, GraphQL or AsyncAPI contract on www.hudson-labs.com or platform.hudson-labs.com.
  evidence:
  - status: 200
    url: https://www.hudson-labs.com/
  - status: 200
    url: https://www.hudson-labs.com/blog/mcp-in-claude
  - status: 401
    url: https://platform.hudson-labs.com/api/mcp
  - status: 200
    url: https://platform.hudson-labs.com/.well-known/oauth-protected-resource
  reason: sales-gate
  state: gated
created: '2026-12-16'
description: Hudson Labs (formerly Bedrock AI) is a Y Combinator-backed AI equity research platform for institutional investors, founded in 2019 as one of the first finance-specific products built on language models. Its AI co-analyst covers earnings call and guidance analysis, SEC filing search, peer screening, catalysts and forensic accounting risk scores, serving investment firms, corporate strategy, securities litigation, D&O insurers and investor relations teams, and it offers an MCP connection for use in Claude.
image: https://www.hudson-labs.com/android-chrome-512x512.png
layout: provider
modified: '2026-12-16'
name: Hudson Labs
nav: Providers
network: true
overview: 'Hudson Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Research, Equity Research, and SEC Filings.


  Hudson Labs'' developer surface includes authentication, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Hudson Labs Plans Pricing
  plan_count: 2
  slug: hudson-labs-formerly-bedrock-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Hudson Labs Rate Limits
  slug: hudson-labs-formerly-bedrock-ai-rate-limits
scopes:
- name: Hudson Labs Scopes
  scope_count: 2
  slug: hudson-labs-formerly-bedrock-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.5
      facet: regulatory
      mean: 20.6
      score: 37.3
      weight: 0.15
    base: 28.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.7
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hudson Labs Authentication
  slug: hudson-labs-formerly-bedrock-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hudson Labs Domain Security
  slug: hudson-labs-formerly-bedrock-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hudson-labs-formerly-bedrock-ai
tags:
- Company
- Artificial Intelligence
- Financial Research
- Equity Research
- SEC Filings
- Investment Analysis
- Fintech
website: https://www.hudson-labs.com/
---
