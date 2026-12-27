---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An undocumented Model Context Protocol server operated by Apollo Global Management on its own API host. Its existence is established by two first-party discovery documents fetched on 2026-09-04: RFC 8'
  name: Apollo MCP Server
  slug: apollo-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/apollo-global-management/security/apollo-global-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-global-management-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apollo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.apollo.com/insights-news
- group: operate
  title: ''
  type: Support
  url: https://www.apollo.com/aboutus/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apollo.com/governance/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apollo.com/governance/privacy-policy
- group: agent
  href: https://artifacts.apis.io/apollo-global-management/mcp/apollo-global-management-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apollo-global-management-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apollo-global-management/well-known/apollo-global-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apollo-global-management-well-known.yml
- group: auth
  href: https://artifacts.apis.io/apollo-global-management/authentication/apollo-global-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apollo-global-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apollo-global-management/scopes/apollo-global-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apollo-global-management-scopes.yml
- group: design
  href: https://artifacts.apis.io/apollo-global-management/conformance/apollo-global-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apollo-global-management-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-global-management/plans/apollo-global-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apollo-global-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apollo-global-management/rate-limits/apollo-global-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apollo-global-management-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/apollo-global-management/llms/apollo-global-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apollo-global-management-llms.txt
- group: commercial
  href: https://artifacts.apis.io/apollo-global-management/terms/apollo-global-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apollo-global-management-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apollo-global-management/privacy/apollo-global-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apollo-global-management-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apollo-global-management/eligibility/apollo-global-management-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apollo-global-management-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apollo-global-management/ai-preferences/apollo-global-management-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apollo-global-management-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-global-management/data-license/apollo-global-management-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apollo-global-management-data-license.yml
created: '2026-03-21'
description: 'Apollo Global Management (NYSE: APO) is a global alternative asset manager and retirement services provider, running private equity, credit and real assets strategies for institutional investors, family offices and global wealth channels, with over $840 billion in assets under management. Apollo runs no public developer program: it publishes no OpenAPI, GraphQL schema, AsyncAPI, SDK, developer portal or API documentation of any kind, and a full enumeration of its 4,784-URL sitemap contains no /api or /developer path. It does operate one machine-readable surface that was found by probe rather than by documentation — an OAuth 2.0 authorization server on api.apollo.com whose authorization, token and dynamic client registration endpoints sit under /mcp/, fronting a Model Context Protocol resource declared at https://api.apollo.com/.well-known/oauth-protected-resource/mcp. That endpoint is undocumented and not anonymously routable, so its tool surface is unknown.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apollo-global-management.png
layout: provider
mcp_servers:
- description: Apollo Global Management operates a Model Context Protocol server on its own API host. Nothing on any public Apollo page mentions it; it was found by probing api.apollo.com, which serves RFC 8414 auth
  name: Apollo MCP server (api.apollo.com)
  slug: apollo-mcp-server-api-apollo-com
modified: '2026-09-04'
name: Apollo Global Management
nav: Providers
network: true
overview: 'Apollo Global Management is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Alternative Investments, Asset Management, Credit, Finance, and Investment Management.


  Apollo Global Management''s developer surface includes engineering blog, support, authentication, and 16 more developer resources.'
plans:
- name: Apollo Global Management Plans Pricing
  plan_count: 0
  slug: apollo-global-management-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Apollo Global Management Rate Limits
  slug: apollo-global-management-rate-limits
scopes:
- name: Apollo Global Management Scopes
  scope_count: 4
  slug: apollo-global-management-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.0
  provenance:
    conformance: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apollo-global-management/apollo-global-management-2026-06-20T172312.png
security:
- kind: authentication
  name: Apollo Global Management Authentication
  slug: apollo-global-management-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Apollo Global Management Domain Security
  slug: apollo-global-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apollo-global-management
tags:
- Alternative Investments
- Asset Management
- Credit
- Finance
- Investment Management
- Private Equity
- Real Assets
website: https://www.apollo.com/
---
