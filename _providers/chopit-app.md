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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://chopit.app
  baseurl_source: declared
  description: Keyless public REST API to search public recipes, weekly meal plans and cooking guides (Markdown passages with links to the source page), look up published recipes by UUID or share code, batch-look up
  name: Chop it Public REST API
  slug: chopit-app-public-rest-api
- description: 'Remote Streamable HTTP MCP server used by the ChatGPT integration and custom connectors: anonymous recipe search plus OAuth-gated account tools for This Week planning, saved weeks, pantry, recipes, fo'
  name: Chop it MCP Server
  slug: chopit-app-mcp-server
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/chopit-app/plans/chopit-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chopit-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chopit-app/rules/chopit-app-rules.yml
  title: ''
  type: Spectral
  url: rules/chopit-app-rules.yml
- group: agent
  href: https://artifacts.apis.io/chopit-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/chopit-app/changelog/chopit-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chopit-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/chopit-app/authentication/chopit-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chopit-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chopit-app/scopes/chopit-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chopit-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/chopit-app/errors/chopit-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chopit-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chopit-app/conformance/chopit-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chopit-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chopit-app/llms/chopit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chopit-app-llms.txt
- group: other
  href: https://artifacts.apis.io/chopit-app/a2a/chopit-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chopit-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/chopit-app/mcp/chopit-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chopit-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chopit-app/mcp/chopit-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chopit-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chopit-app/well-known/chopit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chopit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/chopit-app/hosts/chopit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chopit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/chopit-app/vendors/chopit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chopit-app-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://chopit.app
- group: docs
  title: ''
  type: Documentation
  url: https://chopit.app/api/docs
- group: other
  title: ''
  type: APIsJSON
  url: https://chopit.app/apis.json
- group: company
  title: ''
  type: Blog
  url: https://chopit.app/blog
- group: operate
  title: ''
  type: Support
  url: https://chopit.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chopit.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chopit.app/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://chopit.app/agents.md
- group: auth
  href: https://artifacts.apis.io/chopit-app/security/chopit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chopit-app-domain-security.yml
created: '2026-12-11'
description: 'Chop it (Chop it AI Ltd) is a meal planning app for households in the UK and US: pick a week of dinners, use what is in the pantry and build an aisle-grouped shopping list that opens as searches at UK supermarkets. It runs on iPhone, Android and inside ChatGPT. It publishes a keyless public REST API for searching and looking up public recipes, meal plans and cooking guides, and a remote Streamable HTTP MCP server with OAuth (PKCE, dynamic client registration) for account tools.'
image: https://chopit.app/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at chopit.app requiring OAuth; 33 tools listed.
  name: Chop it MCP Server
  slug: chopit
modified: '2026-12-11'
name: Chop it
nav: Providers
network: true
overview: 'Chop it publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public REST API, and 1 more. Tagged areas include Recipes, Meal Planning, Food, Search, and MCP.


  The Chop it catalog on APIs.io includes 1 Spectral governance ruleset.


  Chop it''s developer surface includes changelog, authentication, documentation, engineering blog, support, getting-started guide, and 18 more developer resources.'
plans:
- name: Chop it Plans Pricing
  plan_count: 2
  slug: chopit-app-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Chop it Rate Limits
  slug: chopit-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Chop it API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: chopit-app-rules
scopes:
- name: Chop it Scopes
  scope_count: 5
  slug: chopit-app-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 41.3
    developer_ergonomics: 46.5
    discoverability: 91.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Chop it Authentication
  slug: chopit-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chop it Domain Security
  slug: chopit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: chop-it-shopper
  slug: chopit-app-chop-it-shopper
- name: chopit-api-discovery
  slug: chopit-app-chopit-api-discovery
slug: chopit-app
tags:
- Recipes
- Meal Planning
- Food
- Search
- MCP
- Shopping Lists
- Consumer
website: https://chopit.app
---
