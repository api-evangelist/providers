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
    agentic_access: derived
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chop it AI Ltd Agentic Access
  operation_count: 4
  slug: chopit-app-agentic-access
  summary_line: 4 operations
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
artifact_total: 12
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
  href: https://chopit.app/
  title: ''
  type: Website
  url: https://chopit.app/?utm_source=apis_io&utm_medium=referral&utm_campaign=directory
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
modified: '2026-12-19'
name: Chop it AI Ltd
nav: Providers
network: true
overview: 'Chop it AI Ltd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Chop it Public REST API, and 1 more. Tagged areas include Recipes, Meal Planning, Food, Search, and MCP.


  The Chop it AI Ltd catalog on APIs.io includes 1 Spectral governance ruleset.


  Chop it AI Ltd''s developer surface includes changelog, authentication, documentation, engineering blog, support, getting-started guide, and 18 more developer resources.'
plans:
- name: Chop it AI Ltd Plans Pricing
  plan_count: 2
  slug: chopit-app-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Chop it AI Ltd Rate Limits
  slug: chopit-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Chop it AI Ltd API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: chopit-app-rules
scopes:
- name: Chop it AI Ltd Scopes
  scope_count: 5
  slug: chopit-app-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 39.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 38.9
    developer_ergonomics: 46.5
    discoverability: 91.7
    operational_transparency: 14.3
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Chop it AI Ltd Authentication
  slug: chopit-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chop it AI Ltd Domain Security
  slug: chopit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: chop-it-shopper
  slug: chopit-app-chop-it-shopper
  url: https://artifacts.apis.io/chopit-app/skills/chopit-app-chop-it-shopper.md
- name: chopit-api-discovery
  slug: chopit-app-chopit-api-discovery
  url: https://artifacts.apis.io/chopit-app/skills/chopit-app-chopit-api-discovery.md
slug: chopit-app
tags:
- Recipes
- Meal Planning
- Food
- Search
- MCP
- Shopping Lists
- Consumer
website: https://chopit.app/
---
