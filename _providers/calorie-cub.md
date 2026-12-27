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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless) that lets Claude, ChatGPT, Gemini, Grok, Cursor and other MCP clients search the verified food catalog, log, edit, copy and delete dia
  name: Calorie Cub MCP Server
  slug: calorie-cub-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/calorie-cub/rate-limits/calorie-cub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calorie-cub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calorie-cub/plans/calorie-cub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calorie-cub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/conventions/calorie-cub-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/calorie-cub-conventions.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/conventions/calorie-cub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calorie-cub-conventions.yml
- group: auth
  href: https://artifacts.apis.io/calorie-cub/scopes/calorie-cub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calorie-cub-scopes.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/errors/calorie-cub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/calorie-cub-error-codes.yml
- group: build
  href: https://artifacts.apis.io/calorie-cub/mcp/calorie-cub-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/calorie-cub-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/rules/calorie-cub-rules.yml
  title: ''
  type: Spectral
  url: rules/calorie-cub-rules.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/json-ld/calorie-cub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/calorie-cub-context.jsonld
- group: design
  href: https://artifacts.apis.io/calorie-cub/vocabulary/calorie-cub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/calorie-cub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/calorie-cub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/data-model/calorie-cub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/calorie-cub-data-model.yml
- group: auth
  href: https://artifacts.apis.io/calorie-cub/authentication/calorie-cub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calorie-cub-authentication.yml
- group: design
  href: https://artifacts.apis.io/calorie-cub/conformance/calorie-cub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calorie-cub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calorie-cub/llms/calorie-cub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calorie-cub-llms.txt
- group: agent
  href: https://artifacts.apis.io/calorie-cub/mcp/calorie-cub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calorie-cub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/calorie-cub/well-known/calorie-cub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calorie-cub-well-known.yml
- group: other
  href: https://artifacts.apis.io/calorie-cub/hosts/calorie-cub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calorie-cub-hosts.yml
- group: other
  href: https://artifacts.apis.io/calorie-cub/vendors/calorie-cub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calorie-cub-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://caloriecub.com/sign-in
- group: auth
  href: https://artifacts.apis.io/calorie-cub/security/calorie-cub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calorie-cub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caloriecub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://caloriecub.com/calorie-tracker-mcp-server
- group: operate
  title: ''
  type: Support
  url: https://caloriecub.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caloriecub.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caloriecub.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://caloriecub.com/pro
- group: start
  title: ''
  type: SignUp
  url: https://caloriecub.com/sign-in
- group: agent
  title: ''
  type: LLMsTxt
  url: https://caloriecub.com/llms.txt
- group: company
  title: ''
  type: About
  url: https://caloriecub.com/about
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://caloriecub.com/.well-known/agent-skills/index.json
created: '2026-12-04'
description: Calorie Cub, from Intuico Digital, LLC, is an agent-first calorie and macro diary. A remote MCP server at mcp.caloriecub.com lets Claude, ChatGPT, Gemini, Grok and other MCP clients search a verified food catalog (USDA data and US restaurant chain menus, each food labeled official, reviewed or estimated), log and edit meals, read totals, save recipes, set goals and track weight. Sign-in is OAuth 2.1 with PKCE and scopes, or a personal API key; tracking and reads are free and chat logging is part of Pro.
image: https://caloriecub.com/og.png
json_schemas:
- name: PostApiAuthOauth2RegisterRequest
  property_count: 3
  slug: calorie-cub-post-api-auth-oauth2-register-request
jsonld:
- class_count: 1
  name: Calorie Cub Context
  property_count: 3
  slug: calorie-cub-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server for Calorie Cub (Intuico Digital, LLC): search the verified food catalog, log and edit diary entries, read daily totals, save foods and recipes, set goals and log weight.'
  name: Calorie Cub MCP Server
  slug: calorie-cub-mcp-server
modified: '2026-12-06'
name: Calorie Cub
nav: Providers
network: true
overview: 'Calorie Cub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Nutrition, Health, and MCP.


  The Calorie Cub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Calorie Cub''s developer surface includes authentication, documentation, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Calorie Cub Plans Pricing
  plan_count: 2
  slug: calorie-cub-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Calorie Cub Rate Limits
  slug: calorie-cub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Calorie Cub API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: calorie-cub-rules
scopes:
- name: Calorie Cub Scopes
  scope_count: 5
  slug: calorie-cub-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    base: 33.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 9.9
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 35.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calorie-cub/calorie-cub-2026-12-08T195237.png
security:
- kind: authentication
  name: Calorie Cub Authentication
  slug: calorie-cub-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Calorie Cub Domain Security
  slug: calorie-cub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: authentication
  slug: calorie-cub-authentication-skill
  url: https://artifacts.apis.io/calorie-cub/skills/calorie-cub-authentication-skill.md
- name: calorie-cub
  slug: calorie-cub-provider-skill
  url: https://artifacts.apis.io/calorie-cub/skills/calorie-cub-provider-skill.md
slug: calorie-cub
tags:
- Company
- Artificial Intelligence
- Nutrition
- Health
- MCP
website: https://caloriecub.com/
---
