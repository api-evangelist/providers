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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Moorish Times Agentic Access
  operation_count: 11
  slug: moorish-cloud-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: 'Public remote MCP server (Streamable HTTP) to search, read, cite and follow The Moorish Times: keyword and semantic search, full-text fetch, what is new, site map, series, timelines, related pieces, e'
  name: The Moorish Times MCP Server
  slug: mcp-server
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Articles API from The Moorish Times, for articles.
  name: The Moorish Times Articles API
  slug: moorish-cloud-articles-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Catalog API from The Moorish Times, for catalog.
  name: The Moorish Times Catalog API
  slug: moorish-cloud-catalog-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Changes API from The Moorish Times, for changes.
  name: The Moorish Times Changes API
  slug: moorish-cloud-changes-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Full API from The Moorish Times, for full.
  name: The Moorish Times Full API
  slug: moorish-cloud-full-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Health API from The Moorish Times, for health.
  name: The Moorish Times Health API
  slug: moorish-cloud-health-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Home API from The Moorish Times, for home.
  name: The Moorish Times Home API
  slug: moorish-cloud-home-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Item API from The Moorish Times, for item.
  name: The Moorish Times Item API
  slug: moorish-cloud-item-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Listings API from The Moorish Times, for listings.
  name: The Moorish Times Listings API
  slug: moorish-cloud-listings-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The News API from The Moorish Times, for news.
  name: The Moorish Times News API
  slug: moorish-cloud-news-api
- baseURL: https://moorishtimes.com/app-api/v1
  baseurl_source: declared
  description: The Search API from The Moorish Times, for search.
  name: The Moorish Times Search API
  slug: moorish-cloud-search-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/moorish-cloud/agentic-access/moorish-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moorish-cloud-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/moorish-cloud/rate-limits/moorish-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moorish-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moorish-cloud/plans/moorish-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moorish-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/rules/moorish-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/moorish-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/json-ld/moorish-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moorish-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/moorish-cloud/vocabulary/moorish-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moorish-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moorish-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/data-model/moorish-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moorish-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/conventions/moorish-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moorish-cloud-conventions.yml
- group: auth
  href: https://artifacts.apis.io/moorish-cloud/authentication/moorish-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moorish-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moorish-cloud/scopes/moorish-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moorish-cloud-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.moorish.cloud/health
- group: design
  href: https://artifacts.apis.io/moorish-cloud/lifecycle/moorish-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moorish-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/errors/moorish-cloud-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/moorish-cloud-error-codes.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/errors/moorish-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moorish-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moorish-cloud/conformance/moorish-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moorish-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moorish-cloud/llms/moorish-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moorish-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/moorish-cloud/a2a/moorish-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moorish-cloud-a2a.yml
- group: build
  href: https://artifacts.apis.io/moorish-cloud/mcp/moorish-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/moorish-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moorish-cloud/mcp/moorish-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moorish-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moorish-cloud/well-known/moorish-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moorish-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/moorish-cloud/hosts/moorish-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moorish-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/moorish-cloud/vendors/moorish-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moorish-cloud-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://moorishtimes.com/
- group: auth
  href: https://artifacts.apis.io/moorish-cloud/security/moorish-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moorish-cloud-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://moorishtimes.com/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moorishtimes.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://moorishtimes.com/app-api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://moorishtimes.com/auth.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moorishtimes.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://moorishtimes.com/en/contact
- group: company
  title: ''
  type: About
  url: https://moorishtimes.com/en/about
- group: company
  title: ''
  type: BlogFeed
  url: https://moorishtimes.com/en/feed
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/id6794403905
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/7yJFDTcpUr
- group: other
  title: ''
  type: X
  url: https://x.com/MoorishTimes
- group: company
  title: ''
  type: Facebook
  url: https://facebook.com/MoorishTimes
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/MoorishTimes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moorishtimes.com/en/privacy
created: '2026-12-23'
description: The Moorish Times is a bilingual French and English magazine on Moroccan history, heritage, culture and current affairs, published at moorishtimes.com. It opens its archive to software and AI agents with a keyless read-only JSON API described in OpenAPI 3.1 and advertised through an RFC 9727 api-catalog, a public remote MCP server for searching, reading, citing and following stories, an A2A agent card, llms.txt indexes, JSON Feeds and Markdown versions of every page, plus an anonymous agent registration flow (OAuth JWT-bearer) that lets an agent message the newsroom.
image: https://cdn.prod.website-files.com/603218b0b7c47aa6470d49b0/60741701d222cb1e775a938a_Social%20Share.jpg
json_schemas:
- name: CatalogItem
  property_count: 20
  slug: moorish-cloud-catalog-item
- name: DetailPayload
  property_count: 19
  slug: moorish-cloud-detail-payload
jsonld:
- class_count: 11
  name: Moorish Cloud Context
  property_count: 46
  slug: moorish-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.moorish.cloud over streamable HTTP; 12 tools listed.
  name: The Moorish Times MCP Server
  slug: moorish-times
- description: ''
  name: The Moorish Times MCP Server
  slug: server-card-json
modified: '2026-12-23'
name: The Moorish Times
nav: Providers
network: true
overview: 'The Moorish Times publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Articles API, Catalog API, Changes API, and 8 more. Tagged areas include Company, Media, News, Publishing, and Morocco.


  The The Moorish Times catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Moorish Times'' developer surface includes authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: The Moorish Times Plans Pricing
  plan_count: 1
  slug: moorish-cloud-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: The Moorish Times Rate Limits
  slug: moorish-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: The Moorish Times API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: moorish-cloud-rules
scopes:
- name: The Moorish Times Scopes
  scope_count: 1
  slug: moorish-cloud-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 48.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: The Moorish Times Authentication
  slug: moorish-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: The Moorish Times Domain Security
  slug: moorish-cloud-domain-security
  summary_line: DMARC
skill_count: 3
skills:
- name: read-latest-moroccan-news
  slug: moorish-cloud-read-latest-news
  url: https://artifacts.apis.io/moorish-cloud/skills/moorish-cloud-read-latest-news.md
- name: search-moorish-times-archive
  slug: moorish-cloud-search-archive
  url: https://artifacts.apis.io/moorish-cloud/skills/moorish-cloud-search-archive.md
- name: sync-moorish-times-archive
  slug: moorish-cloud-sync-archive
  url: https://artifacts.apis.io/moorish-cloud/skills/moorish-cloud-sync-archive.md
slug: moorish-cloud
tags:
- Company
- Media
- News
- Publishing
- Morocco
- Culture
- History
- MCP
- A2A
- Agents
website: https://moorishtimes.com/
---
