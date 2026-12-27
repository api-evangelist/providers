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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HashIQ Agentic Access
  operation_count: 16
  slug: hashiq-io-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, stateless JSON-RPC) exposing HashIQ's TikTok Shop verdicts, radar, videos, competitors, product history, ledger and watchlist as tools. Clients sign in with OAuth 2
  name: HashIQ MCP Server
  slug: hashiq-mcp-server
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Called It API from HashIQ, for called it.
  name: HashIQ Called It API
  slug: hashiq-io-called-it-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Explain API from HashIQ, for explain.
  name: HashIQ Explain API
  slug: hashiq-io-explain-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Lookup API from HashIQ, for lookup.
  name: HashIQ Lookup API
  slug: hashiq-io-lookup-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Mcp API from HashIQ, for mcp.
  name: HashIQ MCP API
  slug: hashiq-io-mcp-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Me API from HashIQ, for me.
  name: HashIQ Me API
  slug: hashiq-io-me-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Products API from HashIQ, for products.
  name: HashIQ Products API
  slug: hashiq-io-products-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Radar API from HashIQ, for radar.
  name: HashIQ Radar API
  slug: hashiq-io-radar-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Score API from HashIQ, for score.
  name: HashIQ Score API
  slug: hashiq-io-score-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Shop API from HashIQ, for shop.
  name: HashIQ Shop API
  slug: hashiq-io-shop-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Top API from HashIQ, for top.
  name: HashIQ Top API
  slug: hashiq-io-top-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Verdict API from HashIQ, for verdict.
  name: HashIQ Verdict API
  slug: hashiq-io-verdict-api
- baseURL: https://hashiq.io
  baseurl_source: declared
  description: The Watchlist API from HashIQ, for watchlist.
  name: HashIQ Watchlist API
  slug: hashiq-io-watchlist-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/hashiq-io/agentic-access/hashiq-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hashiq-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hashiq-io/rate-limits/hashiq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hashiq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hashiq-io/plans/hashiq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hashiq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hashiq-io/rules/hashiq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hashiq-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/hashiq-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hashiq-io/changelog/hashiq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hashiq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hashiq-io/conventions/hashiq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hashiq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hashiq-io/lifecycle/hashiq-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hashiq-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hashiq-io/errors/hashiq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hashiq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hashiq-io/conformance/hashiq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hashiq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hashiq-io/llms/hashiq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashiq-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hashiq-io/mcp/hashiq-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hashiq-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hashiq-io/mcp/hashiq-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hashiq-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hashiq-io/well-known/hashiq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hashiq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hashiq-io/hosts/hashiq-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hashiq-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hashiq-io/integrations/hashiq-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hashiq-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hashiq-io/vendors/hashiq-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hashiq-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hashiq-io/scopes/hashiq-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hashiq-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hashiq-io/authentication/hashiq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hashiq-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hashiq.io/
- group: auth
  href: https://artifacts.apis.io/hashiq-io/security/hashiq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashiq-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hashiq.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://hashiq.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://hashiq.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://hashiq.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hashiq.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hashiq.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://hashiq.io/contact
- group: other
  title: ''
  type: X-Methodology
  url: https://hashiq.io/methodology
- group: other
  title: ''
  type: X-DataSources
  url: https://hashiq.io/data-sources
- group: build
  title: ''
  type: X-BrowserExtension
  url: https://hashiq.io/extension
- group: company
  title: ''
  type: X-Partners
  url: https://hashiq.io/partners
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hashiq.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://hashiq.io/privacy
created: '2026-12-25'
description: HashIQ, run by RayCapture LLC, reads real TikTok Shop (US) products every day from TikTok Shop's public pages and tells affiliates, creators and sellers which ones are starting to sell. Each scored product gets a HashIQ Score (0-100) and a Go, Wait or Skip verdict with the reason in the review counts read, and every call is published to a Called-it ledger before its outcome is known, anchored on Base mainnet. HashIQ exposes the same data as a credit-metered REST API with a published OpenAPI and as a remote Streamable HTTP MCP server with OAuth 2.1 sign-in.
layout: provider
mcp_servers:
- description: Remote MCP server at hashiq.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: HashIQ MCP Server
  slug: io-hashiq-hashiq
modified: '2026-12-25'
name: HashIQ
nav: Providers
network: true
overview: 'HashIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Called It API, Explain API, Lookup API, and 10 more. Tagged areas include Company, TikTok Shop, E-Commerce, Affiliate Marketing, and Product Research.


  The HashIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  HashIQ''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 28 more developer resources.'
plans:
- name: HashIQ Plans Pricing
  plan_count: 9
  slug: hashiq-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: HashIQ Rate Limits
  slug: hashiq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: HashIQ API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: hashiq-io-rules
scopes:
- name: HashIQ Scopes
  scope_count: 2
  slug: hashiq-io-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 57.7
    developer_ergonomics: 34.3
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HashIQ Authentication
  slug: hashiq-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HashIQ Domain Security
  slug: hashiq-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: check-product-verdict
  slug: hashiq-io-check-product-verdict
  url: https://artifacts.apis.io/hashiq-io/skills/hashiq-io-check-product-verdict.md
- name: compare-competitors
  slug: hashiq-io-compare-competitors
  url: https://artifacts.apis.io/hashiq-io/skills/hashiq-io-compare-competitors.md
- name: find-rising-products
  slug: hashiq-io-find-rising-products
  url: https://artifacts.apis.io/hashiq-io/skills/hashiq-io-find-rising-products.md
- name: verify-called-it
  slug: hashiq-io-verify-called-it
  url: https://artifacts.apis.io/hashiq-io/skills/hashiq-io-verify-called-it.md
slug: hashiq-io
tags:
- Company
- TikTok Shop
- E-Commerce
- Affiliate Marketing
- Product Research
- Creator Economy
- Analytics
- MCP
website: https://hashiq.io/
---
