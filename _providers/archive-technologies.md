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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Archive''s public GraphQL API for programmatic access to creator and UGC workspace data — creators, social profiles, items (posts/reels/stories/videos), engagement history, content views, collections, '
  name: Archive API
  slug: archive-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.archive.com/
- group: auth
  href: https://artifacts.apis.io/archive-technologies/security/archive-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archive-technologies-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.archive.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.archive.com
- group: docs
  title: ''
  type: APIReference
  url: https://app.archive.com/api/v2/docs
- group: operate
  title: ''
  type: Support
  url: https://help.archive.com/en/
- group: company
  title: ''
  type: Blog
  url: https://archive.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.archive.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archive.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archive.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://archive.instatus.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.archive.com/changelog
- group: agent
  href: https://artifacts.apis.io/archive-technologies/mcp/archive-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archive-technologies-mcp.yml
- group: auth
  href: https://artifacts.apis.io/archive-technologies/authentication/archive-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archive-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/archive-technologies/scopes/archive-technologies-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archive-technologies-scopes.yml
- group: design
  href: https://artifacts.apis.io/archive-technologies/conventions/archive-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archive-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/archive-technologies/errors/archive-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/archive-technologies-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/archive-technologies/rate-limits/archive-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/archive-technologies-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/archive-technologies/lifecycle/archive-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archive-technologies-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/archive-technologies/changelog/archive-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/archive-technologies-changelog.yml
- group: agent
  href: https://artifacts.apis.io/archive-technologies/well-known/archive-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archive-technologies-well-known.yml
- group: design
  href: https://artifacts.apis.io/archive-technologies/conformance/archive-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archive-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/archive-technologies/data-model/archive-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/archive-technologies-data-model.yml
- group: agent
  href: https://artifacts.apis.io/archive-technologies/llms/archive-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archive-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/archive-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.archive.com/getting-started
- group: operate
  title: ''
  type: Roadmap
  url: https://api-docs.archive.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://archive.com/pricing
- group: commercial
  href: https://artifacts.apis.io/archive-technologies/plans/archive-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archive-technologies-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/archive-technologies/examples/archive-technologies-graphql-examples.yml
  title: ''
  type: Examples
  url: examples/archive-technologies-graphql-examples.yml
- group: build
  href: https://artifacts.apis.io/archive-technologies/mcp/archive-technologies-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/archive-technologies-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/archive-technologies/graphql/archive-technologies.graphql
  title: Archive API GraphQL schema (SDL)
  type: GraphQL
  url: graphql/archive-technologies.graphql
- group: commercial
  href: https://artifacts.apis.io/archive-technologies/terms/archive-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archive-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archive-technologies/privacy/archive-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archive-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archive-technologies/eligibility/archive-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archive-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/archive-technologies/data-license/archive-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archive-technologies-data-license.yml
created: '2026-07-17'
description: Archive (Archive Technologies, Inc.) is an AI-powered creator and community marketing platform for e-commerce brands, founded in 2021 and headquartered in Miami, FL. Archive automates social listening across TikTok, Instagram, and YouTube, creator discovery, UGC rights and repurposing, campaign tracking, and reporting. Its public developer surface is the Archive API — a GraphQL API at POST https://app.archive.com/api/v2 that gives teams programmatic access to workspace data (creators, social profiles, UGC items, engagement history, content views, collections, campaigns, and competitor brands) authenticated with a workspace-scoped bearer token plus a WORKSPACE-ID header. The schema is published as a full reference (53 operations — 29 queries and 24 mutations — over 135 types) even though runtime introspection is disabled. Archive also operates an OAuth-protected remote MCP server at https://app.archive.com/api/v2/mcp whose 53 tools map 1:1 to those GraphQL operations, and both
  surfaces draw on the same per-workspace credit budget alongside a flat 5 requests/second ceiling, signalled at runtime with IETF ratelimit headers. Archive is backed by Battery Ventures among others.
finops:
- has_sources: true
  method: derived
  name: Archive Technologies Finops
  primary_unit: ''
  service_category: ''
  slug: archive-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/archive-technologies.png
layout: provider
mcp_servers:
- description: Archive operates an official hosted remote MCP server at https://app.archive.com/api/v2/mcp, discoverable via RFC 9728 protected-resource metadata (well-known/archive-technologies-oauth-protected-reso
  name: Archive Technologies MCP Server
  slug: archive
modified: '2026-08-13'
name: Archive Technologies
nav: Providers
network: true
overview: 'Archive Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Marketing, Influencer Marketing, Social Listening, and User Generated Content.


  Archive Technologies'' developer surface includes documentation, API reference, support, engineering blog, changelog, authentication, getting-started guide, and 29 more developer resources.'
plans:
- name: Archive Technologies Plans Pricing
  plan_count: 3
  slug: archive-technologies-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Archive Technologies Rate Limits
  slug: archive-technologies-rate-limits
scopes:
- name: Archive Technologies Scopes
  scope_count: 1
  slug: archive-technologies-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 52.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.91
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 4.5
    contract_quality: 51.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archive-technologies/archive-technologies-2026-07-25T201038.png
security:
- kind: authentication
  name: Archive Technologies Authentication
  slug: archive-technologies-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Archive Technologies Domain Security
  slug: archive-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Export a workspace's content or creators without burning the credit budget
  slug: archive-technologies-budget-aware-export
  url: https://artifacts.apis.io/archive-technologies/skills/archive-technologies-budget-aware-export.md
- name: Curate a collection of UGC items
  slug: archive-technologies-curate-collection
  url: https://artifacts.apis.io/archive-technologies/skills/archive-technologies-curate-collection.md
- name: Discover a creator's UGC and engagement
  slug: archive-technologies-discover-creator-ugc
  url: https://artifacts.apis.io/archive-technologies/skills/archive-technologies-discover-creator-ugc.md
- name: Save a search as a view and organise the workspace sidebar
  slug: archive-technologies-manage-saved-views
  url: https://artifacts.apis.io/archive-technologies/skills/archive-technologies-manage-saved-views.md
slug: archive-technologies
tags:
- Company
- Creator Marketing
- Influencer Marketing
- Social Listening
- User Generated Content
- E-Commerce
- GraphQL
- MCP
website: https://www.archive.com/
---
