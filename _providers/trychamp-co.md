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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Champ's AI SDR application, served from Champ's app host and advertised by its OAuth protected-resource metadata. It requires an OAuth bearer token (scopes mcp
  name: Champ MCP Server
  slug: champ-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/trychamp-co/authentication/trychamp-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trychamp-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trychamp-co/scopes/trychamp-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trychamp-co-scopes.yml
- group: agent
  href: https://artifacts.apis.io/trychamp-co/well-known/trychamp-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trychamp-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/trychamp-co/hosts/trychamp-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trychamp-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/trychamp-co/vendors/trychamp-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trychamp-co-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://trychamp.co/
- group: auth
  href: https://artifacts.apis.io/trychamp-co/security/trychamp-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trychamp-co-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://trychamp.co/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.trychamp.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trychamp.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trychamp.co/terms-and-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trychamp.co/privacy-policy
created: '2026-12-24'
description: Champ (trychamp.co, operated by Paigo Inc. doing business as Champ, San Francisco; Y Combinator Summer 2022) sells an AI SDR - an AI sales development representative that researches prospects, writes personalized outbound email, runs follow-up and nurture sequences, and books qualified sales meetings onto the customer's calendar. It publishes no public developer documentation or OpenAPI contract; its only machine surface is a remote Model Context Protocol server on its app host, advertised by an RFC 9728 protected-resource document and gated behind Champ's own OAuth 2.1 authorization server. Y Combinator's directory lists the company as inactive while the site and app host still answer.
layout: provider
mcp_servers:
- description: Remote MCP server at app.trychamp.co over streamable HTTP requiring OAuth.
  name: Champ MCP server
  slug: champ-mcp-server
modified: '2026-12-24'
name: Champ
nav: Providers
network: true
overview: 'Champ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI SDR, Sales, Sales Automation, and Outbound Email.


  Champ''s developer surface includes authentication, engineering blog, and 10 more developer resources.'
plans:
- name: Champ Plans Pricing
  plan_count: 0
  slug: trychamp-co-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Champ Rate Limits
  slug: trychamp-co-rate-limits
scopes:
- name: Champ Scopes
  scope_count: 5
  slug: trychamp-co-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Champ Authentication
  slug: trychamp-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Champ Domain Security
  slug: trychamp-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trychamp-co
tags:
- Company
- AI SDR
- Sales
- Sales Automation
- Outbound Email
- Lead Generation
- Artificial Intelligence
- MCP
website: https://trychamp.co/
---
