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
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/youtubestudiomcp-com/well-known/youtubestudiomcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youtubestudiomcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/youtubestudiomcp-com/hosts/youtubestudiomcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youtubestudiomcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/youtubestudiomcp-com/vendors/youtubestudiomcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youtubestudiomcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.youtubestudiomcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.youtubestudiomcp.com/privacy
- group: auth
  href: https://artifacts.apis.io/youtubestudiomcp-com/security/youtubestudiomcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youtubestudiomcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youtubestudiomcp.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://youtubestudiomcp.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Video To Blog MCP is a hosted Managed Cloud Platform (MCP) that enables AI clients to interact with YouTube Studio. It allows connecting a YouTube channel once, then AI agents can analyze analytics, update metadata, manage playlists, moderate comments, and operate the channel through the official YouTube APIs, providing a seamless automation layer for content creators.
image: https://connect.videotoblog.ai/opengraph-image?9e803cdfece7d656
layout: provider
modified: '2026-11-28'
name: Video To Blog MCP
nav: Providers
network: true
overview: Video To Blog MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, YouTube, Artificial Intelligence, Automation, and MCP.
random_paper: 9
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Video To Blog MCP Domain Security
  slug: youtubestudiomcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: youtubestudiomcp-com
tags:
- Video
- YouTube
- Artificial Intelligence
- Automation
- MCP
website: https://youtubestudiomcp.com/
---
