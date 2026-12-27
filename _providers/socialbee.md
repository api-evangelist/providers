---
access_model:
  confidence: high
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SocialBee platform API for managing social media posts, content categories, scheduling, recycling evergreen content, and accessing analytics across major social networks. Currently accessible via Zapi
  name: SocialBee API
  slug: socialbee-api
- description: Undocumented but live first-party Model Context Protocol server mounted in the WordPress REST namespace of socialbee.com. Discoverable entirely through standards — an RFC 9728 protected resource metad
  name: SocialBee MCP Server
  slug: socialbee-mcp
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/socialbee/security/socialbee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialbee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialbee/security/socialbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialbee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialbee.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.socialbee.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SocialBee-Labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socialbeehq/
- group: company
  title: ''
  type: Blog
  url: https://socialbee.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://socialbee.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socialbee.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/SocialBeeHQ
- group: commercial
  href: https://artifacts.apis.io/socialbee/plans/socialbee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialbee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/socialbee/rate-limits/socialbee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socialbee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/socialbee/finops/socialbee-finops.yml
  title: ''
  type: FinOps
  url: finops/socialbee-finops.yml
- group: agent
  href: https://artifacts.apis.io/socialbee/mcp/socialbee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialbee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/socialbee/well-known/socialbee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialbee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/socialbee/well-known/socialbee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialbee-security.txt
- group: auth
  href: https://artifacts.apis.io/socialbee/security/socialbee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/socialbee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialbee/authentication/socialbee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialbee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socialbee/scopes/socialbee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/socialbee-scopes.yml
- group: design
  href: https://artifacts.apis.io/socialbee/conformance/socialbee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialbee-conformance.yml
- group: design
  href: https://artifacts.apis.io/socialbee/errors/socialbee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialbee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialbee/lifecycle/socialbee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/socialbee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/socialbee/conventions/socialbee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socialbee-conventions.yml
- group: operate
  href: https://artifacts.apis.io/socialbee/changelog/socialbee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socialbee-changelog.yml
- group: build
  href: https://artifacts.apis.io/socialbee/packages/socialbee-packages.yml
  title: ''
  type: Packages
  url: packages/socialbee-packages.yml
- group: agent
  href: https://artifacts.apis.io/socialbee/llms/socialbee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialbee-llms.txt
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.socialbee.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialbee.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialbee.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.socialbee.com/login
- group: build
  title: ''
  type: Integrations
  url: https://socialbee.com/integrations/
- group: other
  href: https://artifacts.apis.io/socialbee/privacy/socialbee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/socialbee-privacy-policy.yml
created: '2026-06-13'
description: SocialBee is an AI-powered social media management platform for creating, scheduling, recycling and analyzing content across Facebook, Instagram, X (Twitter), LinkedIn, TikTok, Pinterest, YouTube, Threads, Bluesky and Google Business Profiles, built around content categories and evergreen post recycling with AI caption generation. SocialBee publishes NO public REST API — its own help center states a public API is on the long-term roadmap with no committed timeline, and programmatic access is brokered through Zapier, Make and Pabbly connectors. It does, however, operate an undocumented but fully standards-discoverable Model Context Protocol server at socialbee.com/wp-json/mcp/mcp-oauth-server, guarded by OAuth 2.1 with PKCE and advertised via RFC 8414 and RFC 9728 metadata under /.well-known/. SocialBee was acquired by WebPros in August 2024.
finops:
- has_sources: true
  method: derived
  name: SocialBee Finops
  primary_unit: workspace
  service_category: ''
  slug: socialbee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/socialbee.png
layout: provider
mcp_servers:
- description: 'SocialBee operates a live, first-party Model Context Protocol server at https://socialbee.com/wp-json/mcp/mcp-oauth-server. It is discoverable entirely through standards: an RFC 9728 Protected Resourc'
  name: SocialBee MCP Server
  slug: socialbee-mcp-server
modified: '2026-08-13'
name: SocialBee
nav: Providers
network: true
overview: 'SocialBee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Management, Content Scheduling, Content Recycling, Social Media Analytics, and AI Caption Generation.


  SocialBee''s developer surface includes documentation, engineering blog, pricing, authentication, changelog, and 27 more developer resources.'
plans:
- name: SocialBee Plans Pricing
  plan_count: 11
  slug: socialbee-plans-pricing
- name: SocialBee Price Estimates
  plan_count: 0
  slug: socialbee-price-estimates
random_paper: 15
rate_limits:
- limit_count: 6
  name: SocialBee Rate Limits
  slug: socialbee-rate-limits
scopes:
- name: SocialBee Scopes
  scope_count: 1
  slug: socialbee-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 42.8
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/socialbee/socialbee-2026-06-20T194123.png
security:
- kind: authentication
  name: SocialBee Authentication
  slug: socialbee-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SocialBee Domain Security
  slug: socialbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SocialBee Vulnerability Disclosure
  slug: socialbee-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: socialbee
tags:
- Social Media Management
- Content Scheduling
- Content Recycling
- Social Media Analytics
- AI Caption Generation
- Social Media Publishing
- MCP
- Marketing Automation
- Software-as-a-Service
- Scheduling
website: https://socialbee.com
---
