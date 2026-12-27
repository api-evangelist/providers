---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.northwoodspace.io/
- group: company
  title: ''
  type: Careers
  url: https://www.northwoodspace.io/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Northwood-Space
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/northwood-stock
- group: agent
  href: https://artifacts.apis.io/northwood-space/well-known/northwood-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northwood-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/northwood-space/a2a/northwood-space-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/northwood-space-a2a.yml
- group: agent
  href: https://artifacts.apis.io/northwood-space/mcp/northwood-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/northwood-space-mcp.yml
- group: agent
  href: https://artifacts.apis.io/northwood-space/llms/northwood-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northwood-space-llms.txt
- group: commercial
  href: https://artifacts.apis.io/northwood-space/plans/northwood-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/northwood-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/northwood-space/rate-limits/northwood-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northwood-space-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/northwood-space/security/northwood-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northwood-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northwoodspace.io/
- group: company
  title: ''
  type: Blog
  url: https://www.northwoodspace.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northwoodspace.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/northwood-space/privacy/northwood-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/northwood-space-privacy-policy.yml
created: '2026-07-17'
description: Northwood Space is an El Segundo, California ground-infrastructure company for the space industry, founded in 2022 by Bridgit Mendler (CEO), Griffin Cleverly (CTO), and Shaurya Luthra. It designs and delivers rapidly deployable satellite ground stations built on electronically steerable phased-array antennas that track many satellites at once with no moving parts, paired with software ("Portal") that orchestrates every contact, automates scheduling, and moves data from spacecraft to customer. Northwood aims to turn ground infrastructure into cloud-like, on-demand global capacity for defense and commercial operators. The company's software stack is described as developer-oriented with modern APIs and integration hooks, but it publishes no public developer portal, API documentation, or SDKs at this time. Backed by Andreessen Horowitz (a16z), Founders Fund, Washington Harbour Partners, and Alpine Space Ventures; raised a $100M Series B and won a $50M Space Force contract in early
  2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northwood-space.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.northwoodspace.io over streamable HTTP requiring OAuth.
  name: Northwood Space MCP Server
  slug: northwood-docs
modified: '2026-07-20'
name: Northwood Space
nav: Providers
network: true
overview: 'Northwood Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Satellite, Ground Station, and Aerospace.


  Northwood Space''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Northwood Space Plans Pricing
  plan_count: 0
  slug: northwood-space-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Northwood Space Rate Limits
  slug: northwood-space-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northwood-space/northwood-space-2026-10-11T111839.png
security:
- kind: domain-security
  name: Northwood Space Domain Security
  slug: northwood-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northwood-space
tags:
- Company
- Space
- Satellite
- Ground Station
- Aerospace
- Defense
- Infrastructure
- Communications
- A2A
website: https://www.northwoodspace.io/
---
