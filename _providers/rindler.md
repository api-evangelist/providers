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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted MCP server (https://mcp.rindler.ai) that exposes mapped websites as deterministic, typed agent tools over HTTP with OAuth 2.0 PKCE. Core tools: start_session, dispatch_action, extract_content, '
  name: Rindler MCP Server
  slug: rindler-mcp-server
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://rindler.com/blog
- group: company
  title: ''
  type: Website
  url: https://rindler.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rindler.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://rindler.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rindler.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://rindler.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://chat.rindler.ai/?from=rindler-site
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rindler.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rindler.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://rindler.ai/faq
- group: agent
  href: https://artifacts.apis.io/rindler/llms/rindler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rindler-llms.txt
- group: agent
  href: https://artifacts.apis.io/rindler/mcp/rindler-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rindler-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rindler/authentication/rindler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rindler-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rindler/scopes/rindler-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rindler-scopes.yml
- group: design
  href: https://artifacts.apis.io/rindler/conventions/rindler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rindler-conventions.yml
- group: agent
  href: https://artifacts.apis.io/rindler/well-known/rindler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rindler-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rindler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rindler/security/rindler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rindler-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rindler/terms/rindler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rindler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rindler/privacy/rindler-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rindler-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rindler/eligibility/rindler-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rindler-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rindler/ai-preferences/rindler-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rindler-ai-preferences.yml
created: '2026-07-17'
description: Rindler is a Y Combinator (Summer 2026) company that operates a hosted Model Context Protocol (MCP) server turning any pre-onboarded website — including sites that have no API — into a deterministic, typed set of tools that AI agents can reliably use. Agents open a session against a mapped site, dispatch a semantic action (search, add to cart, submit a form, move a candidate, pull a statement), and receive structured JSON records instead of raw HTML, accessibility trees, or DOM selectors. Rindler handles authentication, 2FA, pop-ups, bot defenses, navigation, retries, and error recovery server-side, and re-verifies each site mapping against the real site before shipping it. It targets legacy portals, private SaaS dashboards, government registries, healthcare/insurance portals, ATS systems, and bank/brokerage sites.
image: https://rindler.ai/logo.png
layout: provider
mcp_servers:
- description: Hosted MCP server that turns any pre-onboarded website, including sites without an API, into a deterministic, typed set of agent tools. Agents open a session on a mapped site, dispatch a semantic acti
  name: Rindler MCP Server
  slug: rindler
modified: '2026-10-06'
name: Rindler
nav: Providers
network: true
overview: 'Rindler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Browser Automation, and Structured Data.


  Rindler''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, authentication, and 15 more developer resources.'
random_paper: 32
scopes:
- name: Rindler Scopes
  scope_count: 3
  slug: rindler-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/rindler/rindler-2026-09-02T153829.png
security:
- kind: authentication
  name: Rindler Authentication
  slug: rindler-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Rindler Domain Security
  slug: rindler-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: Pull structured records from a mapped site with Rindler
  slug: rindler-pull-structured-records
  url: https://artifacts.apis.io/rindler/skills/rindler-pull-structured-records.md
slug: rindler
tags:
- Company
- MCP
- AI Agents
- Browser Automation
- Structured Data
- Website to API
- Agent Tools
- Y Combinator
website: https://rindler.ai
---
