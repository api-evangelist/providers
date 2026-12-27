---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Model Context Protocol server for tday, and the agent-facing entry point to the platform. It ships in two deployments that front the same nine tools: a hosted remote endpoint at https://tday.com/api/m'
  name: tday MCP Server
  slug: tday-mcp-server
artifact_total: 12
common:
- group: company
  title: ''
  type: Blog
  url: https://tday.com/news
- group: auth
  href: https://artifacts.apis.io/tdaycom/security/tdaycom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tdaycom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tday.com
- group: docs
  title: ''
  type: Documentation
  url: https://tday.com/mcp
- group: start
  title: ''
  type: Login
  url: https://tday.com/login
- group: start
  title: ''
  type: SignUp
  url: https://tday.com/signup
- group: operate
  title: ''
  type: Support
  url: https://tday.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://tday.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://tday.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tday.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tday.com/terms
- group: agent
  href: https://artifacts.apis.io/tdaycom/mcp/tdaycom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tdaycom-mcp.yml
- group: build
  href: https://artifacts.apis.io/tdaycom/mcp/tdaycom-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tdaycom-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tdaycom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tdaycom/well-known/tdaycom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tdaycom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tdaycom/authentication/tdaycom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tdaycom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tdaycom/scopes/tdaycom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tdaycom-scopes.yml
- group: build
  href: https://artifacts.apis.io/tdaycom/packages/tdaycom-packages.yml
  title: ''
  type: Packages
  url: packages/tdaycom-packages.yml
- group: build
  href: https://artifacts.apis.io/tdaycom/cli/tdaycom-cli.yml
  title: ''
  type: CLI
  url: cli/tdaycom-cli.yml
- group: design
  href: https://artifacts.apis.io/tdaycom/conventions/tdaycom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tdaycom-conventions.yml
- group: design
  href: https://artifacts.apis.io/tdaycom/errors/tdaycom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tdaycom-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/tdaycom/rate-limits/tdaycom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tdaycom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tdaycom/data-model/tdaycom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tdaycom-data-model.yml
- group: design
  href: https://artifacts.apis.io/tdaycom/conformance/tdaycom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tdaycom-conformance.yml
- group: design
  href: https://artifacts.apis.io/tdaycom/lifecycle/tdaycom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tdaycom-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tdaycom/changelog/tdaycom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tdaycom-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/tdaycom/plans/tdaycom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tdaycom-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tdaycom/llms/tdaycom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tdaycom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tdaycom/terms/tdaycom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tdaycom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tdaycom/privacy/tdaycom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tdaycom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tdaycom/eligibility/tdaycom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tdaycom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tdaycom/ai-preferences/tdaycom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tdaycom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tdaycom/data-license/tdaycom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tdaycom-data-license.yml
created: '2026-07-17'
description: 'tday (tday.com) is a Y Combinator-backed (Spring 2026) AI platform, operated by Altacomm Technologies Pty. Ltd. of Adelaide, South Australia, that turns what a software team ships into on-brand creative. It connects to a company''s GitHub repository or drives a live site through the browser like a user, and on every release produces a launch package — an end-to-end demo video recorded from real product flows, a promotional feature showcase, and on-brand social graphics — then publishes that creative to social channels and measures how it performs. A second surface generates brand-aware still designs from a text prompt against a stored brand, where a brand is created from a website URL and its colors, fonts and logos are extracted automatically. tday operates with no SDK embedded in the customer''s product, using isolated per-run workspaces and database branches, scoped repository access, secure credential storage, and secret redaction. Its developer surface is agent-shaped
  rather than REST-shaped: tday publishes no OpenAPI, and instead ships a hosted Model Context Protocol server at https://tday.com/api/mcp secured with OAuth 2.1 (PKCE, dynamic client registration, RFC 8414 / RFC 9728 discovery), a local stdio MCP server distributed on npm as @designtday/mcp, and five of its own packaged agent skills.'
image: https://tday.com/logo.svg
layout: provider
mcp_servers:
- description: 'Official hosted Model Context Protocol server for tday, the agent-facing surface of the tday design/launch-content platform. tday.com/mcp documents two ways in: a local stdio server installed from npm'
  name: Tdaycom MCP Server
  slug: tday
modified: '2026-10-06'
name: Tdaycom
nav: Providers
network: true
overview: 'Tdaycom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Content Generation, and Design.


  Tdaycom''s developer surface includes engineering blog, documentation, signup flow, support, pricing, changelog, authentication, and 26 more developer resources.'
plans:
- name: Tdaycom Plans Pricing
  plan_count: 3
  slug: tdaycom-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Tdaycom Rate Limits
  slug: tdaycom-rate-limits
scopes:
- name: Tdaycom Scopes
  scope_count: 1
  slug: tdaycom-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/tdaycom/tdaycom-2026-10-11T130719.png
security:
- kind: authentication
  name: Tdaycom Authentication
  slug: tdaycom-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: Tdaycom Domain Security
  slug: tdaycom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: tday-brand
  slug: tdaycom-tday-brand
  url: https://artifacts.apis.io/tdaycom/skills/tdaycom-tday-brand.md
- name: tday-credits
  slug: tdaycom-tday-credits
  url: https://artifacts.apis.io/tdaycom/skills/tdaycom-tday-credits.md
- name: tday-design
  slug: tdaycom-tday-design
  url: https://artifacts.apis.io/tdaycom/skills/tdaycom-tday-design.md
- name: tday-ideas
  slug: tdaycom-tday-ideas
  url: https://artifacts.apis.io/tdaycom/skills/tdaycom-tday-ideas.md
- name: tday
  slug: tdaycom-tday
  url: https://artifacts.apis.io/tdaycom/skills/tdaycom-tday.md
slug: tdaycom
tags:
- Company
- Marketing
- Artificial Intelligence
- Content Generation
- Design
- Video
- Social Media
- Developer Tools
- MCP
- Agents
- Y Combinator
website: https://tday.com
---
