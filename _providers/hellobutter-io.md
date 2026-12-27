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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server that lets an AI agent read a Butter user's workspaces, accounts and analytics, organize and upload content, configure templates and the repurposing engine, and schedu
  name: Butter MCP Server
  slug: butter-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hellobutter-io/plans/hellobutter-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hellobutter-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hellobutter-io/changelog/hellobutter-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hellobutter-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hellobutter-io/authentication/hellobutter-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hellobutter-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hellobutter-io/scopes/hellobutter-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hellobutter-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hellobutter-io/llms/hellobutter-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hellobutter-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hellobutter-io/well-known/hellobutter-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hellobutter-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hellobutter-io/hosts/hellobutter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hellobutter-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hellobutter-io/integrations/hellobutter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hellobutter-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hellobutter-io/vendors/hellobutter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hellobutter-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hellobutter-io/security/hellobutter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellobutter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellobutter.io/
- group: company
  title: ''
  type: Blog
  url: https://hellobutter.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hellobutter.io/blog/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.hellobutter.io/getstarted/
- group: docs
  title: ''
  type: Documentation
  url: https://help.hellobutter.io/
- group: start
  title: ''
  type: Login
  url: https://app.hellobutter.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.hellobutter.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://hellobutter.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellobutter.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.hellobutter.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellobutter.io/terms-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hellobutter.io/privacy-policy
created: '2026-12-25'
description: Butter is a content automation platform that turns one piece of source content into many platform-native variants and distributes them across multiple TikTok, Instagram, Threads, X and YouTube Shorts accounts, for creators, ecommerce brands, clipping teams, coaches and agencies. It has no public REST API; its programmatic surface is a hosted remote MCP server at mcp.hellobutter.io secured with OAuth 2.1 and dynamic client registration, available on every plan including Free.
image: https://hellobutter.io/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hellobutter.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Butter MCP
  slug: io-hellobutter-mcp
modified: '2026-12-25'
name: Butter
nav: Providers
network: true
overview: 'Butter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Video, Content Automation, and Short-Form Video.


  Butter''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, signup flow, pricing, and 15 more developer resources.'
plans:
- name: Butter Plans Pricing
  plan_count: 7
  slug: hellobutter-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Butter Rate Limits
  slug: hellobutter-io-rate-limits
scopes:
- name: Butter Scopes
  scope_count: 2
  slug: hellobutter-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 15.1
      score: 27.0
      weight: 0.15
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Butter Authentication
  slug: hellobutter-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Butter Domain Security
  slug: hellobutter-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hellobutter-io
tags:
- Company
- Social Media
- Video
- Content Automation
- Short-Form Video
- MCP
- Marketing
website: https://hellobutter.io/
---
