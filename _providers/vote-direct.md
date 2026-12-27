---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: vote.direct provides a secure online voting platform for homeowners associations, churches, nonprofits, clubs, and unions.
  name: vote-direct
  slug: vote-direct
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/vote-direct/plans/vote-direct-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vote-direct-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vote.direct/security
- group: agent
  href: https://artifacts.apis.io/vote-direct/llms/vote-direct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vote-direct-llms.txt
- group: other
  href: https://artifacts.apis.io/vote-direct/a2a/vote-direct-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vote-direct-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vote-direct/mcp/vote-direct-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vote-direct-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vote-direct/well-known/vote-direct-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vote-direct-security.txt
- group: agent
  href: https://artifacts.apis.io/vote-direct/well-known/vote-direct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vote-direct-well-known.yml
- group: other
  href: https://artifacts.apis.io/vote-direct/hosts/vote-direct-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vote-direct-hosts.yml
- group: other
  href: https://artifacts.apis.io/vote-direct/vendors/vote-direct-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vote-direct-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vote.direct/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://vote.direct/status
- group: auth
  title: ''
  type: Security
  url: https://vote.direct/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vote.direct/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://vote.direct/press
- group: start
  title: ''
  type: Login
  url: https://vote.direct/login
- group: auth
  href: https://artifacts.apis.io/vote-direct/security/vote-direct-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vote-direct-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vote-direct/security/vote-direct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vote-direct-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vote-direct/security/vote-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vote-direct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vote.direct/
- group: docs
  title: ''
  type: Documentation
  url: https://vote.direct/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://vote.direct/pricing
- group: company
  title: ''
  type: Blog
  url: https://vote.direct/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://vote.direct/use-cases
- group: operate
  title: ''
  type: Support
  url: https://vote.direct/contact
created: '2026-11-28'
description: vote.direct provides a secure online voting platform for homeowners associations, churches, nonprofits, clubs, and unions. It offers mailed ballot handling, digital voting, audit trails, and optional full election management starting at $199. Features include biometric verification, SMS polls, and embeddable voting widgets, supporting up to 25 free voters per election.
image: https://vote.direct/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at vote.direct.
  name: vote.direct MCP Server
  slug: vote-direct-mcp-yml
modified: '2026-11-28'
name: vote.direct
nav: Providers
network: true
overview: 'vote.direct is listed with 1 API on the [APIs.io](https://apis.io/) network: vote-direct. Tagged areas include Voting, Platform, HOA, Non-Profit, and Secure.


  vote.direct''s developer surface includes documentation, pricing, engineering blog, getting-started guide, support, and 19 more developer resources.'
plans:
- name: vote.direct Plans Pricing
  plan_count: 6
  slug: vote-direct-plans-pricing
random_paper: 6
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 38.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: vote.direct Domain Security
  slug: vote-direct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: vote.direct Vulnerability Disclosure
  slug: vote-direct-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: vote.direct Trust Center
  slug: vote-direct-trust-center
  summary_line: SOC 2, ISO 27001
slug: vote-direct
tags:
- Voting
- Platform
- HOA
- Non-Profit
- Secure
website: https://vote.direct/
---
