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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server with read-only research tools over public ad libraries: find Google Ads advertiser accounts by company or brand name, list the ads an advertiser or domain has run on '
  name: SteadyScrape Ads Intel MCP Server
  slug: ads-intel-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/steadyscrape-dev/rate-limits/steadyscrape-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/steadyscrape-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/steadyscrape-dev/plans/steadyscrape-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steadyscrape-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/steadyscrape-dev/conventions/steadyscrape-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/steadyscrape-dev-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://mcp.steadyscrape.dev/support
- group: auth
  href: https://artifacts.apis.io/steadyscrape-dev/security/steadyscrape-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steadyscrape-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steadyscrape-dev/authentication/steadyscrape-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steadyscrape-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/steadyscrape-dev/scopes/steadyscrape-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/steadyscrape-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/steadyscrape-dev/conformance/steadyscrape-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steadyscrape-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/steadyscrape-dev/llms/steadyscrape-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steadyscrape-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/steadyscrape-dev/mcp/steadyscrape-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steadyscrape-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/steadyscrape-dev/well-known/steadyscrape-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadyscrape-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/steadyscrape-dev/well-known/steadyscrape-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steadyscrape-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/steadyscrape-dev/hosts/steadyscrape-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/steadyscrape-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/steadyscrape-dev/integrations/steadyscrape-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/steadyscrape-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/steadyscrape-dev/vendors/steadyscrape-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/steadyscrape-dev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp.steadyscrape.dev/ads
- group: auth
  href: https://artifacts.apis.io/steadyscrape-dev/security/steadyscrape-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadyscrape-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp.steadyscrape.dev/ads
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.steadyscrape.dev/ads
- group: operate
  title: ''
  type: Support
  url: https://mcp.steadyscrape.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp.steadyscrape.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steadyscrape.dev/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mcp.steadyscrape.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://mcp.steadyscrape.dev/privacy
created: '2026-12-24'
description: 'SteadyScrape Ads Intel is a remote MCP server from SteadyScrape S.R.L. (Costa Rica) for competitive ad research: it looks up which Google Ads advertiser accounts a company uses and the ads it has run, as published in the Google Ads Transparency Center, and returns top-performing TikTok ads from Creative Center. Users sign in with their own Apify account (OAuth 2.1 with PKCE) and each call runs a SteadyScrape Actor in that account on pay-per-event pricing.'
image: https://steadyscrape.dev/assets/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.steadyscrape.dev over streamable HTTP requiring OAuth; 4 tools listed.
  name: SteadyScrape Ads Intel MCP Server
  slug: steadyscrape-ads-intel
modified: '2026-12-24'
name: SteadyScrape Ads Intel
nav: Providers
network: true
overview: 'SteadyScrape Ads Intel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Ad Intelligence, Competitive Intelligence, and MCP.


  SteadyScrape Ads Intel''s developer surface includes authentication, pricing, documentation, support, and 20 more developer resources.'
plans:
- name: SteadyScrape Ads Intel Plans Pricing
  plan_count: 4
  slug: steadyscrape-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: SteadyScrape Ads Intel Rate Limits
  slug: steadyscrape-dev-rate-limits
scopes:
- name: SteadyScrape Ads Intel Scopes
  scope_count: 1
  slug: steadyscrape-dev-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SteadyScrape Ads Intel Authentication
  slug: steadyscrape-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SteadyScrape Ads Intel Domain Security
  slug: steadyscrape-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SteadyScrape Ads Intel Vulnerability Disclosure
  slug: steadyscrape-dev-vulnerability-disclosure
  summary_line: contact published
slug: steadyscrape-dev
tags:
- Company
- Advertising
- Ad Intelligence
- Competitive Intelligence
- MCP
- Google Ads
- TikTok
- Marketing
website: https://mcp.steadyscrape.dev/ads
---
