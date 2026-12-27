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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Free, read-only remote MCP server (streamable HTTP, no sign-in) that lets AI apps search indie software affiliate programs, get a program's details, list categories and rates, and estimate affiliate e
  name: Indie Affiliate MCP Server
  slug: mcp
- description: OAuth-protected remote MCP server for program owners. After they sign in and choose Allow, an AI app can read the owner's program views and clicks, import a program from an affiliate page, edit a draf
  name: Indie Affiliate Owner MCP Server
  slug: mcp-owner
- description: Every program in the directory published as a static JSON file (and as CSV), listed as items in the provider's RFC 9727 API catalog at /.well-known/api-catalog.
  name: Indie Affiliate Program Directory Data
  slug: programs-data
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/indieaffiliate-io/rate-limits/indieaffiliate-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indieaffiliate-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/indieaffiliate-io/plans/indieaffiliate-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indieaffiliate-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indieaffiliate-io/conventions/indieaffiliate-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indieaffiliate-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/security/indieaffiliate-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/indieaffiliate-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/authentication/indieaffiliate-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indieaffiliate-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/scopes/indieaffiliate-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/indieaffiliate-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/indieaffiliate-io/conformance/indieaffiliate-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indieaffiliate-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indieaffiliate-io/llms/indieaffiliate-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indieaffiliate-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/indieaffiliate-io/mcp/indieaffiliate-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indieaffiliate-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/well-known/indieaffiliate-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indieaffiliate-io-security.txt
- group: agent
  href: https://artifacts.apis.io/indieaffiliate-io/well-known/indieaffiliate-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indieaffiliate-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/indieaffiliate-io/hosts/indieaffiliate-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/indieaffiliate-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/indieaffiliate-io/vendors/indieaffiliate-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/indieaffiliate-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://indieaffiliate.io/affiliates/help-center
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/security/indieaffiliate-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indieaffiliate-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indieaffiliate-io/security/indieaffiliate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indieaffiliate-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indieaffiliate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://indieaffiliate.io/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://indieaffiliate.io/blog
- group: start
  title: ''
  type: Login
  url: https://indieaffiliate.io/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indieaffiliate.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indieaffiliate.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/indieaffiliate/
- group: other
  title: ''
  type: X
  url: https://x.com/_IndieAffiliate
created: '2026-12-24'
description: Indie Affiliate is a directory of affiliate programs from independent software companies, letting affiliates and creators compare commission rates, payout terms, cookie length, recurring or lifetime durations and product fit before they apply. It offers category and commission browsing, founder interviews, an affiliate commission calculator, program submission for software makers, and a free remote MCP server at https://indieaffiliate.io/mcp that lets AI apps search programs, look up program details, list categories and estimate affiliate earnings.
image: https://indieaffiliate.io/social-card.png
layout: provider
mcp_servers:
- description: Official, free, read-only remote MCP server from Indie Affiliate (854 Labs LLC). No sign-in. Searches indie software affiliate programs, returns program details, lists categories and rates, and estima
  name: Indie Affiliate MCP Server
  slug: indie-affiliate-mcp-server
modified: '2026-12-24'
name: Indie Affiliate
nav: Providers
network: true
overview: 'Indie Affiliate is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliate Marketing, Affiliate Programs, Directory, Indie Software, and Software-as-a-Service.


  Indie Affiliate''s developer surface includes authentication, support, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Indie Affiliate Plans Pricing
  plan_count: 2
  slug: indieaffiliate-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Indie Affiliate Rate Limits
  slug: indieaffiliate-io-rate-limits
scopes:
- name: Indie Affiliate Scopes
  scope_count: 4
  slug: indieaffiliate-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 30.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 90.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Indie Affiliate Authentication
  slug: indieaffiliate-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Indie Affiliate Domain Security
  slug: indieaffiliate-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Indie Affiliate Vulnerability Disclosure
  slug: indieaffiliate-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: indieaffiliate-io
tags:
- Affiliate Marketing
- Affiliate Programs
- Directory
- Indie Software
- Software-as-a-Service
- MCP
- Creator Economy
website: https://indieaffiliate.io/
---
