---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public remote MCP server (Streamable HTTP, no sign-in) for searching German real-estate listings aggregated from many portals: find places (orte_suchen), search listings for rent, temporary living or '
  name: AreaOne MCP Server
  slug: areaone-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/areaone-io/rate-limits/areaone-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/areaone-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/areaone-io/plans/areaone-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/areaone-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/areaone-io/conventions/areaone-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/areaone-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/areaone-io/authentication/areaone-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/areaone-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.areaone.io/
- group: design
  href: https://artifacts.apis.io/areaone-io/lifecycle/areaone-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/areaone-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/areaone-io/llms/areaone-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/areaone-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/areaone-io/mcp/areaone-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/areaone-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/areaone-io/hosts/areaone-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/areaone-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/areaone-io/integrations/areaone-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/areaone-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.areaone.io/
- group: auth
  href: https://artifacts.apis.io/areaone-io/security/areaone-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/areaone-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.areaone.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.areaone.io/blog/areaone-in-claude-und-chatgpt/
- group: company
  title: ''
  type: Blog
  url: https://www.areaone.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.areaone.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.areaone.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.areaone.io/data-protection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.areaone.io/agb
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AreaOne
- group: other
  title: ''
  type: DataResidency
  url: https://www.areaone.io/data-protection
created: '2026-12-24'
description: AreaOne (AreaOne Technologies GmbH, Berlin; a TU Berlin spin-out founded 2019) runs a German real-estate meta search engine that searches rental, temporary furnished (Wohnen auf Zeit) and for-sale listings from many property portals at once, merges duplicates and ranks results by location criteria such as commute time, nearby schools, parks and transit. It publishes a public, sign-in-free remote MCP server (Streamable HTTP) so AI assistants like Claude and ChatGPT can search places and listings and fetch listing details; subscribers can use a personal token for higher limits and to manage search orders.
image: https://www.areaone.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.areaone.io over streamable HTTP; 6 tools listed.
  name: AreaOne
  slug: areaone
modified: '2026-12-24'
name: AreaOne
nav: Providers
network: true
overview: 'AreaOne is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Search, Germany, and MCP.


  AreaOne''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: AreaOne Plans Pricing
  plan_count: 6
  slug: areaone-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: AreaOne Rate Limits
  slug: areaone-io-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AreaOne Authentication
  slug: areaone-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AreaOne Domain Security
  slug: areaone-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: areaone-io
tags:
- Company
- Real Estate
- Property Search
- Germany
- MCP
- Search
- Rentals
website: https://www.areaone.io/
---
