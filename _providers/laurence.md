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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Laurence MCP is a hosted, remote Model Context Protocol server that exposes a read-only set of nine tools over a customer''s Amazon Advertising and Amazon Marketing Stream data — allowed ads profiles, '
  name: Laurence MCP
  slug: mcp
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/laurence/well-known/laurence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laurence-well-known.yml
- group: agent
  href: https://artifacts.apis.io/laurence/llms/laurence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laurence-llms.txt
- group: agent
  href: https://artifacts.apis.io/laurence/mcp/laurence-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/laurence-mcp.yml
- group: auth
  href: https://artifacts.apis.io/laurence/authentication/laurence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laurence-authentication.yml
- group: auth
  href: https://artifacts.apis.io/laurence/scopes/laurence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/laurence-scopes.yml
- group: design
  href: https://artifacts.apis.io/laurence/conformance/laurence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laurence-conformance.yml
- group: design
  href: https://artifacts.apis.io/laurence/conventions/laurence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laurence-conventions.yml
- group: auth
  href: https://artifacts.apis.io/laurence/security/laurence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laurence-domain-security.yml
- group: build
  href: https://artifacts.apis.io/laurence/packages/laurence-packages.yml
  title: ''
  type: Packages
  url: packages/laurence-packages.yml
- group: commercial
  href: https://artifacts.apis.io/laurence/plans/laurence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laurence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/laurence/rate-limits/laurence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/laurence-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/laurence/errors/laurence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laurence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laurence/lifecycle/laurence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/laurence-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/laurence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.laurence.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.laurence.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.laurence.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.laurence.com/blog/feed.xml
- group: start
  title: ''
  type: SignUp
  url: https://www.laurence.com/audit
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laurence.com/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laurence.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.laurence.com/demo
- group: start
  title: ''
  type: Login
  url: https://www.laurence.com/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Laurence-AI
- group: other
  title: ''
  type: Sitemap
  url: https://www.laurence.com/sitemap.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/laurence-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/trylaurence
- group: commercial
  href: https://artifacts.apis.io/laurence/terms/laurence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laurence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laurence/privacy/laurence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laurence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laurence/eligibility/laurence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laurence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/laurence/ai-preferences/laurence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/laurence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/laurence/data-license/laurence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laurence-data-license.yml
created: '2026-07-17'
description: Laurence is a New York City based Y Combinator (Winter 2026) company that automates Amazon advertising and marketplace management for brands. The platform applies quantitative-trading methodology — hierarchical Bayesian bid optimization over Amazon Marketing Stream data landed in ClickHouse — to maximize contribution margin after margin and ad spend rather than optimizing to rules-of-thumb ACOS targets. Laurence ingests Amazon Advertising and Seller Central data, prices every keyword auction, and exposes the resulting data to customers through Ask Laurence and a hosted, OAuth-protected Model Context Protocol server that brings Amazon Ads data into Claude Code, Cursor, and Codex. The company raised a $5.8M seed round led by Susa Ventures and Box Group with participation from Y Combinator.
image: https://www.laurence.com/icon.png
layout: provider
mcp_servers:
- description: 'Laurence operates an official hosted, remote MCP server that brings a customer''s Amazon Advertising and Amazon Marketing Stream (AMS) data into Claude Code, Cursor, and Codex. The server is available '
  name: Laurence MCP Server
  slug: laurence
modified: '2026-08-13'
name: Laurence
nav: Providers
network: true
overview: 'Laurence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Amazon, E-Commerce, and Marketing.


  Laurence''s developer surface includes authentication, documentation, engineering blog, signup flow, support, and 27 more developer resources.'
plans:
- name: Laurence Plans Pricing
  plan_count: 0
  slug: laurence-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Laurence Rate Limits
  slug: laurence-rate-limits
scopes:
- name: Laurence Scopes
  scope_count: 4
  slug: laurence-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 21.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 23.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laurence/laurence-2026-07-25T224624.png
security:
- kind: authentication
  name: Laurence Authentication
  slug: laurence-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Laurence Domain Security
  slug: laurence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Connect to Laurence MCP and resolve your Amazon Ads scope
  slug: laurence-connect-and-scope
  url: https://artifacts.apis.io/laurence/skills/laurence-connect-and-scope.md
- name: Find wasted Amazon Ads spend from search terms and negatives
  slug: laurence-find-wasted-spend
  url: https://artifacts.apis.io/laurence/skills/laurence-find-wasted-spend.md
- name: Diagnose hourly Amazon Marketing Stream performance and bid moves
  slug: laurence-hourly-stream-diagnosis
  url: https://artifacts.apis.io/laurence/skills/laurence-hourly-stream-diagnosis.md
slug: laurence
tags:
- Company
- Advertising
- Amazon
- E-Commerce
- Marketing
- Machine Learning
- Retail Media
- MCP
website: https://www.laurence.com
---
