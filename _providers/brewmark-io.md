---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: BrewMark Agentic Access
  operation_count: 84
  slug: brewmark-io-agentic-access
  summary_line: 84 operations · 36 acting
api_count: 2
apis:
- description: 'A remote, unauthenticated MCP server (streamable HTTP, JSON-RPC 2.0) exposing grind conversion to AI assistants: convert a setting between grinders, fetch a grinder chart, dial-in advice, find a grind'
  name: BrewMark MCP Server
  slug: brewmark-mcp-server
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Recipe adaptation and recommendations
  name: BrewMark Adaptation API
  slug: brewmark-io-adaptation-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Authentication and session management
  name: BrewMark Auth API
  slug: brewmark-io-auth-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Brew logging and history
  name: BrewMark Brew Logs API
  slug: brewmark-io-brew-logs-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Coffee profiles and catalog
  name: BrewMark Coffees API
  slug: brewmark-io-coffees-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: User recipe collections
  name: BrewMark Collections API
  slug: brewmark-io-collections-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Embeddable widget API for roaster websites
  name: BrewMark Embed API
  slug: brewmark-io-embed-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Grinders, machines, filters, and brew methods
  name: BrewMark Equipment API
  slug: brewmark-io-equipment-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Roaster follow system and feed
  name: BrewMark Following API
  slug: brewmark-io-following-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: The grinder catalogue.
  name: BrewMark Grinders API
  slug: brewmark-io-grinders-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: System health checks
  name: BrewMark Health API
  slug: brewmark-io-health-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: API keys. Optional for lookups.
  name: BrewMark Keys API
  slug: brewmark-io-keys-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: Owners' particle-size readings of their own grinders, held for review (protocol/measurement.md).
  name: BrewMark Measurements API
  slug: brewmark-io-measurements-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: 'Open Brew Profiles published under a short code: the code on the bag.'
  name: BrewMark Profiles API
  slug: brewmark-io-profiles-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: Anonymous first-cup ratings, and their aggregates for a profile's publisher.
  name: BrewMark Ratings API
  slug: brewmark-io-ratings-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Community recipes and search
  name: BrewMark Recipes API
  slug: brewmark-io-recipes-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Roaster management endpoints (requires roaster membership)
  name: BrewMark Roaster Portal API
  slug: brewmark-io-roaster-portal-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Roaster profiles and discovery
  name: BrewMark Roasters API
  slug: brewmark-io-roasters-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: Analytics and page view tracking
  name: BrewMark Tracking API
  slug: brewmark-io-tracking-api
- baseURL: https://brewmark.io/api/v1
  baseurl_source: declared
  description: BGI targets and profiles to grinder settings.
  name: BrewMark Translate API
  slug: brewmark-io-translate-api
- baseURL: https://brewmark.io
  baseurl_source: declared
  description: User profile, equipment, and preferences
  name: BrewMark User API
  slug: brewmark-io-user-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/brewmark-io/agentic-access/brewmark-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brewmark-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/brewmark-io/rate-limits/brewmark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brewmark-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brewmark-io/plans/brewmark-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brewmark-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/rules/brewmark-io-rules.yml
  title: ''
  type: Spectral
  url: rules/brewmark-io-rules.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/json-ld/brewmark-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brewmark-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/brewmark-io/vocabulary/brewmark-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brewmark-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/brewmark-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/data-model/brewmark-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brewmark-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/components/brewmark-io-components.yml
  title: ''
  type: Components
  url: components/brewmark-io-components.yml
- group: operate
  href: https://artifacts.apis.io/brewmark-io/changelog/brewmark-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brewmark-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/conventions/brewmark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brewmark-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/lifecycle/brewmark-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brewmark-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/errors/brewmark-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brewmark-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brewmark-io/conformance/brewmark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brewmark-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brewmark-io/llms/brewmark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brewmark-io-llms.txt
- group: build
  href: https://artifacts.apis.io/brewmark-io/mcp/brewmark-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/brewmark-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/brewmark-io/mcp/brewmark-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brewmark-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/brewmark-io/hosts/brewmark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brewmark-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brewmark-io/integrations/brewmark-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brewmark-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brewmark-io/vendors/brewmark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brewmark-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/brewmark-io/packages/brewmark-io-packages.yml
  title: ''
  type: SDKs
  url: packages/brewmark-io-packages.yml
- group: build
  href: https://artifacts.apis.io/brewmark-io/packages/brewmark-io-packages.yml
  title: ''
  type: Packages
  url: packages/brewmark-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/brewmark-io/authentication/brewmark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brewmark-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://brewmark.io/
- group: auth
  href: https://artifacts.apis.io/brewmark-io/security/brewmark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brewmark-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://brewmark.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://brewmark.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://brewmark.io/developers/api-docs
- group: company
  title: ''
  type: Blog
  url: https://brewmark.io/blog
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/jeffreygluck/brewmark-protocol
- group: operate
  title: ''
  type: Support
  url: https://brewmark.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://brewmark.io/faq
- group: start
  title: ''
  type: SignUp
  url: https://brewmark.io/protocol/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brewmark.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brewmark.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://brewmark.io/changelog
- group: other
  title: ''
  type: X-AgentPolicy
  url: https://brewmark.io/protocol/agents
- group: other
  title: ''
  type: X-MobileApp
  url: https://apps.apple.com/us/app/brewmark/id6759349623
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://brewmark.io/privacy
created: '2026-12-24'
description: BrewMark is a coffee grind-settings reference and brewing recipe platform. It maps every grinder in its catalog onto a shared 0-100 BrewMark Grind Index, so a recipe's grind target converts to the actual number on a specific grinder's dial. It publishes a public, MIT-licensed protocol API (translate, convert, grinders, Open Brew Profiles, ratings, measurements) at brewmark.io/api/v1, the REST API that powers its iOS app, web platform and roaster embed widgets, a no-auth remote MCP server exposing grind-conversion tools to AI assistants, and an embeddable recipe widget for specialty roasters.
image: https://brewmark.io/api/og/default
json_schemas:
- name: Coffee
  property_count: 8
  slug: brewmark-io-coffee
- name: Grinder
  property_count: 7
  slug: brewmark-io-grinder
- name: Open Brew Profile 0.1
  property_count: 17
  slug: brewmark-io-open-brew-profile-0.1
- name: Roaster
  property_count: 12
  slug: brewmark-io-roaster
- name: User
  property_count: 3
  slug: brewmark-io-user
jsonld:
- class_count: 30
  name: Brewmark Io Context
  property_count: 97
  slug: brewmark-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at brewmark.io over streamable HTTP; 6 tools listed.
  name: BrewMark MCP Server
  slug: brewmark-mcp-server
modified: '2026-12-24'
name: BrewMark
nav: Providers
network: true
overview: 'BrewMark publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Adaptation API, Auth API, Brew Logs API, and 18 more. Tagged areas include Coffee, Food and Beverage, Grind Settings, Recipes, and MCP.


  The BrewMark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BrewMark''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, support, FAQ, and 32 more developer resources.'
plans:
- name: BrewMark Plans Pricing
  plan_count: 3
  slug: brewmark-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 13
  name: BrewMark Rate Limits
  slug: brewmark-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: BrewMark API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 9
  slug: brewmark-io-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 65.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BrewMark Authentication
  slug: brewmark-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BrewMark Domain Security
  slug: brewmark-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: publish-brew-profile
  slug: brewmark-io-publish-brew-profile
  url: https://artifacts.apis.io/brewmark-io/skills/brewmark-io-publish-brew-profile.md
- name: translate-grind-setting
  slug: brewmark-io-translate-grind-setting
  url: https://artifacts.apis.io/brewmark-io/skills/brewmark-io-translate-grind-setting.md
slug: brewmark-io
tags:
- Coffee
- Food and Beverage
- Grind Settings
- Recipes
- MCP
- Consumer App
- Embed
website: https://brewmark.io/
---
