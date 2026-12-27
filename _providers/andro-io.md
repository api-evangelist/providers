---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Andro.io Agentic Access
  operation_count: 6
  slug: andro-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP that gives AI assistants read-only access to the Andro.io Android app catalog as tools for searching apps, reading app details, category top c
  name: Andro.io MCP Server
  slug: andro-io-mcp-server
- baseURL: https://api.andro.io/v1
  baseurl_source: declared
  description: The Apps API from Andro.io, for apps.
  name: Andro.io Apps API
  slug: andro-io-apps-api
- baseURL: https://api.andro.io/v1
  baseurl_source: declared
  description: The Categories API from Andro.io, for categories.
  name: Andro.io Categories API
  slug: andro-io-categories-api
- baseURL: https://api.andro.io/v1
  baseurl_source: declared
  description: The Developers API from Andro.io, for developers.
  name: Andro.io Developers API
  slug: andro-io-developers-api
artifact_total: 21
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.andro.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.andro.io/
- group: agent
  href: https://artifacts.apis.io/andro-io/agentic-access/andro-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/andro-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/andro-io/rate-limits/andro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/andro-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/andro-io/plans/andro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andro-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/andro-io/rules/andro-io-rules.yml
  title: ''
  type: Spectral
  url: rules/andro-io-rules.yml
- group: design
  href: https://artifacts.apis.io/andro-io/json-ld/andro-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/andro-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/andro-io/vocabulary/andro-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/andro-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/andro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/andro-io/data-model/andro-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/andro-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/andro-io/conventions/andro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andro-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/andro-io/lifecycle/andro-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/andro-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/andro-io/errors/andro-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andro-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andro-io/conformance/andro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/andro-io/llms/andro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andro-io-llms.txt
- group: build
  href: https://artifacts.apis.io/andro-io/mcp/andro-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/andro-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/andro-io/mcp/andro-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andro-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/andro-io/hosts/andro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/andro-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/andro-io/vendors/andro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/andro-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/andro-io/authentication/andro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andro-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://andro.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://andro.io/for-developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.andro.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.andro.io/
- group: company
  title: ''
  type: Blog
  url: https://andro.io/blog
- group: operate
  title: ''
  type: Support
  url: https://andro.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/androio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andro.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andro.io/privacy
- group: company
  title: ''
  type: About
  url: https://andro.io/about
- group: auth
  href: https://artifacts.apis.io/andro-io/security/andro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andro-io-domain-security.yml
- group: other
  title: ''
  type: NoticeAndAction
  url: https://andro.io/dmca
created: '2026-12-24'
description: Andro.io is an independent Android app directory that catalogs Google Play apps, games, categories, top charts and developers, refreshed by crawlers from public Google Play pages. It publishes a free, read-only REST API (JSON, OpenAPI 3.1) at api.andro.io/v1 for searching apps, reading app details, browsing category charts and the Developer Power Index ranking, plus a remote MCP server (Streamable HTTP) at mcp.andro.io/mcp exposing the same data as tools for AI assistants. Both work without registration at a per-IP rate limit, with API keys available on request for higher limits.
image: https://cdn.andro.io/static/imgs/logo-io_512.png
json_schemas:
- name: AppDetail
  property_count: 18
  slug: andro-io-app-detail
- name: CategoryApps
  property_count: 5
  slug: andro-io-category-apps
- name: Category
  property_count: 5
  slug: andro-io-category
- name: DeveloperDetail
  property_count: 10
  slug: andro-io-developer-detail
- name: DeveloperList
  property_count: 4
  slug: andro-io-developer-list
- name: SearchResult
  property_count: 5
  slug: andro-io-search-result
jsonld:
- class_count: 6
  name: Andro Io Context
  property_count: 26
  slug: andro-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.andro.io over streamable HTTP; 6 tools listed.
  name: Andro.io MCP Server
  slug: andro-io
modified: '2026-12-24'
name: Andro.io
nav: Providers
network: true
overview: 'Andro.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Apps API, Categories API, Developers API, and 1 more. Tagged areas include Android, Mobile App, App Catalog, Google Play, and App Discovery.


  The Andro.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Andro.io''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 27 more developer resources.'
plans:
- name: Andro.io Plans Pricing
  plan_count: 2
  slug: andro-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Andro.io Rate Limits
  slug: andro-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Andro.io API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 2
  slug: andro-io-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 15.1
      score: 27.0
      weight: 0.15
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Andro.io Authentication
  slug: andro-io-authentication
  summary_line: apiKey/none · 2 schemes
- kind: domain-security
  name: Andro.io Domain Security
  slug: andro-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: andro-io-category-top-chart
  slug: andro-io-category-top-chart
  url: https://artifacts.apis.io/andro-io/skills/andro-io-category-top-chart.md
- name: andro-io-developer-power-index
  slug: andro-io-developer-power-index
  url: https://artifacts.apis.io/andro-io/skills/andro-io-developer-power-index.md
- name: andro-io-find-android-app
  slug: andro-io-find-android-app
  url: https://artifacts.apis.io/andro-io/skills/andro-io-find-android-app.md
slug: andro-io
tags:
- Android
- Mobile App
- App Catalog
- Google Play
- App Discovery
- Developers
- MCP
- Read Only
website: https://andro.io/
---
