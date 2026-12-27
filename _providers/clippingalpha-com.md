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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Streamable HTTP MCP server for ChatGPT, Claude, Cursor, VS Code and other MCP apps that searches, ranks and compares live paid clipping and UGC campaigns (search_campaigns, get_campaign, top_alpha_now
  name: ClippingAlpha MCP Server
  slug: clippingalpha-mcp-server
- description: Free CC BY 4.0 clipping market data published as static CSV and JSON files (daily market JSON with live counts, budget left and pay per 1,000 views by platform, type, app and niche; monthly CPM index,
  name: ClippingAlpha Open Market Data
  slug: clippingalpha-open-data
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/clippingalpha-com/plans/clippingalpha-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clippingalpha-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clippingalpha-com/conventions/clippingalpha-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clippingalpha-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clippingalpha-com/conventions/clippingalpha-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clippingalpha-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/authentication/clippingalpha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clippingalpha-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/scopes/clippingalpha-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clippingalpha-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clippingalpha-com/lifecycle/clippingalpha-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clippingalpha-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clippingalpha-com/lifecycle/clippingalpha-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clippingalpha-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/clippingalpha-com/llms/clippingalpha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clippingalpha-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clippingalpha-com/mcp/clippingalpha-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clippingalpha-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/well-known/clippingalpha-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clippingalpha-com-security.txt
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/well-known/clippingalpha-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clippingalpha-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/clippingalpha-com/well-known/clippingalpha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clippingalpha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clippingalpha-com/hosts/clippingalpha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clippingalpha-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clippingalpha-com/integrations/clippingalpha-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clippingalpha-com-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.clippingalpha.com/
- group: company
  title: ''
  type: Website
  url: https://clippingalpha.com/
- group: company
  title: ''
  type: About
  url: https://clippingalpha.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://clippingalpha.com/learn/clippingalpha-mcp-setup
- group: start
  title: ''
  type: GettingStarted
  url: https://clippingalpha.com/clip-with-ai
- group: other
  title: ''
  type: OpenData
  url: https://clippingalpha.com/data
- group: agent
  title: ''
  type: LLMsTxt
  url: https://clippingalpha.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://clippingalpha.com/news
- group: start
  title: ''
  type: SignUp
  url: https://clippingalpha.com/alphaclub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClippingAlpha
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ClippingAlpha
- group: other
  title: ''
  type: X
  url: https://x.com/ClippingAlpha
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clippingalpha.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clippingalpha.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://clippingalpha.com/security
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/security/clippingalpha-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clippingalpha-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clippingalpha-com/security/clippingalpha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clippingalpha-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clippingalpha-com/terms/clippingalpha-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clippingalpha-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clippingalpha-com/privacy/clippingalpha-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clippingalpha-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clippingalpha-com/eligibility/clippingalpha-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clippingalpha-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clippingalpha-com/ai-preferences/clippingalpha-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clippingalpha-com-ai-preferences.yml
created: '2026-11-04'
description: ClippingAlpha (clippingalpha.com) lists and ranks paid clipping and UGC campaigns from public clipping platforms (Content Rewards, Clipster, Promote.fun, Clipstake, Vyro, Discord and Evangelist), showing each campaign's pay per 1,000 views, budget left, rules and the platform's payout record, and scoring every live campaign with a 0-100 Alpha Score. It publishes a Streamable HTTP MCP server (clippingalpha.com/mcp) for ChatGPT, Claude, Cursor and VS Code, free CC BY 4.0 CSV market data and an llms.txt index. Operated by Momentist, Inc., New York, NY; launched 22 September 2026.
image: https://clippingalpha.com/og/site/736600cc.png
json_schemas:
- name: Clippingalpha Com Mcp Initialize
  property_count: 0
  slug: clippingalpha-com-mcp-initialize
- name: ClippingAlpha MCP tool input/output schemas
  property_count: 0
  slug: clippingalpha-com-mcp-tool-schemas
- name: Clippingalpha Com Mcp Tools List
  property_count: 0
  slug: clippingalpha-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Remote MCP server at clippingalpha.com over streamable HTTP requiring OAuth; 23 tools listed.
  name: ClippingAlpha MCP Server
  slug: clippingalpha
modified: '2026-11-04'
name: ClippingAlpha
nav: Providers
network: true
overview: 'ClippingAlpha is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clipping, UGC, Creator Economy, and Influencer Marketing.


  ClippingAlpha''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, YouTube channel, and 29 more developer resources.'
plans:
- name: ClippingAlpha Plans Pricing
  plan_count: 1
  slug: clippingalpha-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ClippingAlpha Rate Limits
  slug: clippingalpha-com-rate-limits
scopes:
- name: ClippingAlpha Scopes
  scope_count: 1
  slug: clippingalpha-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.16
      facet: regulatory
      mean: 13.3
      score: 34.4
      weight: 0.15
    base: 34.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.51
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 8.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClippingAlpha Authentication
  slug: clippingalpha-com-authentication
  summary_line: none/oauth2 · 2 schemes
- kind: domain-security
  name: ClippingAlpha Domain Security
  slug: clippingalpha-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ClippingAlpha Vulnerability Disclosure
  slug: clippingalpha-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clippingalpha-com
tags:
- Company
- Clipping
- UGC
- Creator Economy
- Influencer Marketing
- Campaigns
- MCP
- Open Data
- Short-Form Video
website: https://clippingalpha.com/
---
