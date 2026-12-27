---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Steel Agentic Access
  operation_count: 17
  slug: steel-dev-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.steel.dev/v1
  baseurl_source: declared
  description: Manage files inside a session's browser context.
  name: Steel Files API
  slug: steel-dev-files-api
- baseURL: https://api.steel.dev/v1
  baseurl_source: declared
  description: Stateless one-off scrape, screenshot, PDF, and search.
  name: Steel Quick Actions API
  slug: steel-dev-quick-actions-api
- baseURL: https://api.steel.dev/v1
  baseurl_source: declared
  description: Scrape, screenshot, and PDF the page in a running session.
  name: Steel Session Actions API
  slug: steel-dev-session-actions-api
- baseURL: https://api.steel.dev/v1
  baseurl_source: declared
  description: Launch, inspect, and release cloud browser sessions.
  name: Steel Sessions API
  slug: steel-dev-sessions-api
artifact_total: 16
collections:
- collection_type: open
  name: Steel Files API
  slug: open-steel-dev-files-api
- collection_type: open
  name: Steel Files Quick Actions API
  slug: open-steel-dev-quick-actions-api
- collection_type: open
  name: Steel Files Session Actions API
  slug: open-steel-dev-session-actions-api
- collection_type: open
  name: Steel Files Sessions API
  slug: open-steel-dev-sessions-api
- collection_type: open
  name: Steel API
  slug: open-steel-dev
common:
- group: company
  title: ''
  type: Blog
  url: https://steel.dev/blog
- group: agent
  href: https://artifacts.apis.io/steel-dev/agentic-access/steel-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steel-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/steel-dev/security/steel-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steel-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/steel-dev/authentication/steel-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steel-dev-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/steel-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/steel-dev
- group: company
  title: ''
  type: Website
  url: https://steel.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.steel.dev
- group: commercial
  href: https://artifacts.apis.io/steel-dev/plans/steel-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steel-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/steel-dev/rate-limits/steel-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/steel-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/steel-dev/finops/steel-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/steel-dev-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/steel-dev/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/steel-dev/awesome-web-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/steel-dev/leaderboard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/steel-dev/atlas
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://steel.dev/.well-known/agent-skills/index.json
created: '2026-06-20'
description: Steel is the open-source browser API for AI agents and apps. The Steel Cloud REST API (https://api.steel.dev/v1) launches and manages cloud browser sessions, runs stateless quick actions (scrape, screenshot, pdf, search), and exposes a live session viewer, while long-running automation connects to a per-session Chrome DevTools Protocol (CDP) WebSocket driven with Playwright, Puppeteer, or Selenium. The same surface ships self-hosted under Apache-2.0 as steel-browser.
finops:
- has_sources: true
  method: generated
  name: Steel Finops
  primary_unit: ''
  service_category: Web Automation and Browser Infrastructure
  slug: steel-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steel-dev.png
layout: provider
modified: '2026-10-06'
name: Steel
nav: Providers
network: true
overview: 'Steel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Files API, Quick Actions API, Session Actions API, and 1 more. Tagged areas include Browser, Browser Automation, Web Scraping, AI Agents, and Open Source.


  The Steel catalog on APIs.io includes 1 Spectral governance ruleset.


  Steel''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Steel Plans Pricing
  plan_count: 6
  slug: steel-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Steel Rate Limits
  slug: steel-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Steel API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: steel-dev-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.5
    developer_ergonomics: 21.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/steel-dev/steel-dev-2026-10-11T130356.png
security:
- kind: authentication
  name: Steel Authentication
  slug: steel-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Steel Domain Security
  slug: steel-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: steel-dev
tags:
- Browser
- Browser Automation
- Web Scraping
- AI Agents
- Open Source
website: https://steel.dev
---
