---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spytrend Agentic Access
  operation_count: 14
  slug: spytrend-com-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://mcp.spytrend.com
  baseurl_source: declared
  description: Search and fetch ads
  name: Spytrend Ads API
  slug: spytrend-com-ads-api
- baseURL: https://mcp.spytrend.com
  baseurl_source: declared
  description: Advertisers, webmasters and creatives
  name: Spytrend Entities API
  slug: spytrend-com-entities-api
- baseURL: https://mcp.spytrend.com
  baseurl_source: declared
  description: Aggregated trend rankings
  name: Spytrend Trends API
  slug: spytrend-com-trends-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/spytrend-com/capabilities/spytrend-com-capability-edges.yml
  title: Spytrend Business Capability Map
  type: CapabilityMap
  url: capabilities/spytrend-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spytrend-com/agentic-access/spytrend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spytrend-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/spytrend-com/plans/spytrend-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spytrend-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spytrend-com/rules/spytrend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spytrend-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spytrend-com/json-ld/spytrend-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spytrend-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spytrend-com/vocabulary/spytrend-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spytrend-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spytrend-com/data-model/spytrend-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spytrend-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spytrend-com/conformance/spytrend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spytrend-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spytrend-com/llms/spytrend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spytrend-com-llms.txt
- group: other
  href: https://artifacts.apis.io/spytrend-com/a2a/spytrend-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spytrend-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spytrend-com/mcp/spytrend-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spytrend-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spytrend-com/well-known/spytrend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spytrend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spytrend-com/hosts/spytrend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spytrend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spytrend-com/vendors/spytrend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spytrend-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/spytrend-com/packages/spytrend-com-packages.yml
  title: ''
  type: SDKs
  url: packages/spytrend-com-packages.yml
- group: build
  href: https://artifacts.apis.io/spytrend-com/packages/spytrend-com-packages.yml
  title: ''
  type: Packages
  url: packages/spytrend-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spytrend.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spytrend.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://spytrend.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://spytrend.com/press/
- group: start
  title: ''
  type: Login
  url: https://spytrend.com/login
- group: company
  title: ''
  type: Blog
  url: https://spytrend.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spytrend
- group: auth
  href: https://artifacts.apis.io/spytrend-com/scopes/spytrend-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spytrend-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/spytrend-com/authentication/spytrend-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spytrend-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spytrend-com/security/spytrend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spytrend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spytrend.com/
created: '2026-11-25'
description: Spytrend provides a suite of advertising intelligence tools that let media buyers, affiliates and webmasters view competitor ad campaigns across Facebook, Instagram and TikTok, as well as related landing pages, pixels and domains. The platform also offers content AI for viral video scripts, influencer databases, e‑commerce shop and product data, search‑arbitrage ad templates, and startup funding and traffic information. Users can monitor real‑time ad activity, filter by days active, and receive alerts via a Telegram bot.
image: https://spytrend.com/images/og-cover-v6-ads-en.png
json_schemas:
- name: AdsPage
  property_count: 2
  slug: spytrend-com-ads-page
jsonld:
- class_count: 2
  name: Spytrend Com Context
  property_count: 18
  slug: spytrend-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.spytrend.com requiring OAuth.
  name: Spytrend MCP Server
  slug: spytrend-com-mcp-yml
modified: '2026-11-25'
name: Spytrend
nav: Providers
network: true
overview: 'Spytrend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ads API, Entities API, and Trends API. Tagged areas include Ad research, Media Buying, Ad Spy, Content AI, and Influencer Data.


  The Spytrend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spytrend''s developer surface includes pricing, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: Spytrend Plans Pricing
  plan_count: 3
  slug: spytrend-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Spytrend API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: spytrend-com-rules
scopes:
- name: Spytrend Scopes
  scope_count: 1
  slug: spytrend-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 44.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 20.9
    discoverability: 86.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Spytrend Authentication
  slug: spytrend-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Spytrend Domain Security
  slug: spytrend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spytrend-com
tags:
- Ad research
- Media Buying
- Ad Spy
- Content AI
- Influencer Data
- E-commerce Intelligence
- Search arbitrage
- Startup Intelligence
website: https://spytrend.com/
---
