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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Stashr Agentic Access
  operation_count: 17
  slug: stashr-me-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://stashr.me
  baseurl_source: declared
  description: The authenticated account
  name: Stashr Account API
  slug: stashr-me-account-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Save, read, update, archive, and restore bookmarks
  name: Stashr Bookmarks API
  slug: stashr-me-bookmarks-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Saved filter rules
  name: Stashr Collections API
  slug: stashr-me-collections-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Unauthenticated API description
  name: Stashr Meta API
  slug: stashr-me-meta-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Hybrid semantic + keyword search
  name: Stashr Search API
  slug: stashr-me-search-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Library-wide counts
  name: Stashr Stats API
  slug: stashr-me-stats-api
- baseURL: https://stashr.me
  baseurl_source: declared
  description: Tag catalog
  name: Stashr Tags API
  slug: stashr-me-tags-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/stashr-me/agentic-access/stashr-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stashr-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stashr-me/plans/stashr-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stashr-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stashr-me/rules/stashr-me-rules.yml
  title: ''
  type: Spectral
  url: rules/stashr-me-rules.yml
- group: design
  href: https://artifacts.apis.io/stashr-me/json-ld/stashr-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stashr-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/stashr-me/vocabulary/stashr-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stashr-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stashr-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stashr-me/data-model/stashr-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stashr-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/stashr-me/cli/stashr-me-cli.yml
  title: ''
  type: CLI
  url: cli/stashr-me-cli.yml
- group: operate
  href: https://artifacts.apis.io/stashr-me/changelog/stashr-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stashr-me-changelog.yml
- group: auth
  href: https://artifacts.apis.io/stashr-me/authentication/stashr-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stashr-me-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://stashr.me/docs/api-versioning.md
- group: design
  href: https://artifacts.apis.io/stashr-me/lifecycle/stashr-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stashr-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stashr-me/errors/stashr-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stashr-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stashr-me/conformance/stashr-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stashr-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stashr-me/llms/stashr-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stashr-me-llms.txt
- group: other
  href: https://artifacts.apis.io/stashr-me/a2a/stashr-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stashr-me-a2a.yml
- group: build
  href: https://artifacts.apis.io/stashr-me/mcp/stashr-me-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/stashr-me-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stashr-me/mcp/stashr-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stashr-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stashr-me/well-known/stashr-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stashr-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/stashr-me/hosts/stashr-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stashr-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/stashr-me/vendors/stashr-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stashr-me-vendors.yml
- group: build
  href: https://artifacts.apis.io/stashr-me/packages/stashr-me-packages.yml
  title: ''
  type: SDKs
  url: packages/stashr-me-packages.yml
- group: build
  href: https://artifacts.apis.io/stashr-me/packages/stashr-me-packages.yml
  title: ''
  type: Packages
  url: packages/stashr-me-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stashr.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stashr.me/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeckardGer
- group: docs
  title: ''
  type: Documentation
  url: https://stashr.me/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stashr.me/developers
- group: company
  title: ''
  type: Blog
  url: https://stashr.me/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://stashr.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://stashr.me/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://stashr.me/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://stashr.me/docs/api
- group: auth
  href: https://artifacts.apis.io/stashr-me/security/stashr-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stashr-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stashr.me/
created: '2026-11-25'
description: Stashr is a bookmark manager that captures saves from social platforms like X, Reddit, TikTok, Instagram, Facebook, GitHub, LinkedIn, and Hacker News. It stores full content, AI‑tags each save for semantic search, and offers a searchable library accessible via web, browser extension, CLI, and API. The service provides free and paid plans, with features such as auto‑capture, cross‑platform syncing, and privacy controls.
image: https://stashr.me/branding/og-image.jpg
json_schemas:
- name: Account
  property_count: 5
  slug: stashr-me-account
- name: BookmarkFilters
  property_count: 19
  slug: stashr-me-bookmark-filters
- name: BookmarkPage
  property_count: 3
  slug: stashr-me-bookmark-page
- name: Bookmark
  property_count: 15
  slug: stashr-me-bookmark
- name: BookmarkStats
  property_count: 8
  slug: stashr-me-bookmark-stats
- name: BookmarkSummaryPage
  property_count: 5
  slug: stashr-me-bookmark-summary-page
jsonld:
- class_count: 13
  name: Stashr Me Context
  property_count: 74
  slug: stashr-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at stashr.me requiring OAuth.
  name: Stashr MCP Server
  slug: stashr-me-mcp-yml
modified: '2026-11-25'
name: Stashr
nav: Providers
network: true
overview: 'Stashr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Bookmarks API, Collections API, and 4 more. Tagged areas include Bookmark Manager, Artificial Intelligence, Social Media, and Browser Extension.


  The Stashr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stashr''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Stashr Plans Pricing
  plan_count: 4
  slug: stashr-me-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Stashr API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: stashr-me-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.39
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Stashr Authentication
  slug: stashr-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stashr Domain Security
  slug: stashr-me-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: search
  slug: stashr-me-search
  url: https://artifacts.apis.io/stashr-me/skills/stashr-me-search.md
slug: stashr-me
tags:
- Bookmark Manager
- Artificial Intelligence
- Social Media
- Browser Extension
website: https://stashr.me/
---
