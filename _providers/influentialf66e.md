---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/influentialf66e/mcp/influentialf66e-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/influentialf66e-mcp.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://influential.co/terms
- group: operate
  title: ''
  type: Support
  url: https://help.influential.co/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://influential.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://influential.co/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.influential.co/
- group: other
  href: https://artifacts.apis.io/influentialf66e/hosts/influentialf66e-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/influentialf66e-hosts.yml
- group: other
  href: https://artifacts.apis.io/influentialf66e/vendors/influentialf66e-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/influentialf66e-vendors.yml
- group: auth
  href: https://artifacts.apis.io/influentialf66e/security/influentialf66e-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influentialf66e-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://influential.co
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://equityzen.com/company/influentialf66e
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Influential provides an AI‑powered influencer marketing platform that connects brands with creators to run campaigns and measure business impact. The service offers creator discovery, audience analysis, real‑time reporting and optimization for enterprise clients, including Fortune 500 companies. It also emphasizes diversity by facilitating payouts to under‑represented creators.
image: https://cdn.sanity.io/images/dyzc6tci/production/1690e834188dcfd3154246a252a86ccc1ebda1bb-1200x630.png?w=1200&h=630
layout: provider
mcp_servers:
- description: Remote MCP server at help.influential.co.
  name: Influentialf66e MCP Server
  slug: influentialf66e-mcp-yml
modified: '2026-12-04'
name: Influentialf66e
nav: Providers
network: true
overview: 'Influentialf66e is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Influencer Marketing, AI Platform, Creator Discovery, Campaign Management, and Data Analytics.


  Influentialf66e''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/influentialf66e/influentialf66e-2026-12-08T220503.png
security:
- kind: domain-security
  name: Influentialf66e Domain Security
  slug: influentialf66e-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: influentialf66e
tags:
- Influencer Marketing
- AI Platform
- Creator Discovery
- Campaign Management
- Data Analytics
- Diversity Inclusion
website: https://influential.co
---
