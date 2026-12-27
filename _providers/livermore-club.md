---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/livermore-club/llms/livermore-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livermore-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/livermore-club/mcp/livermore-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livermore-club-mcp.yml
- group: other
  href: https://artifacts.apis.io/livermore-club/hosts/livermore-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livermore-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/livermore-club/vendors/livermore-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livermore-club-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unitedstates
- group: start
  title: ''
  type: DeveloperPortal
  url: https://livermore.club/en/developers
- group: auth
  href: https://artifacts.apis.io/livermore-club/security/livermore-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livermore-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livermore.club/
created: '2026-10-30'
description: Livermore Club provides free, bilingual access to SEC-derived data, including insider trades from over 950,000 Form 4 filings, institutional 13F holdings for thousands of institutions, and super‑investor activity. Updated daily, the platform offers searchable data for U.S. and Taiwan markets, empowering investors and analysts with transparent, up‑to‑date financial disclosures.
image: https://livermore.club/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at livermore.club.
  name: livermore-club MCP Server
  slug: livermore-club-mcp-yml
modified: '2026-10-30'
name: livermore-club
nav: Providers
network: true
overview: livermore-club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, Insider Trading, and Investment.
random_paper: 8
rate_limits:
- limit_count: 0
  name: livermore-club Rate Limits
  slug: livermore-club-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livermore-club/livermore-club-2026-11-03T134947.png
security:
- kind: authentication
  name: livermore-club Authentication
  slug: livermore-club-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: livermore-club Domain Security
  slug: livermore-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: livermore-club
tags:
- Company
- Finance
- Data
- Insider Trading
- Investment
website: https://livermore.club/
---
