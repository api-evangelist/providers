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
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mapmelon provides a developer portal with documentation for its coliving platform APIs.
  name: Mapmelon API
  slug: mapmelon-api
artifact_total: 3
common:
- group: operate
  title: ''
  type: Support
  url: https://www.mapmelon.com/help
- group: agent
  href: https://artifacts.apis.io/mapmelon-com/llms/mapmelon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapmelon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mapmelon-com/mcp/mapmelon-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapmelon-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mapmelon-com/well-known/mapmelon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapmelon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapmelon-com/hosts/mapmelon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapmelon-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.mapmelon.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.mapmelon.com/docs
- group: auth
  href: https://artifacts.apis.io/mapmelon-com/security/mapmelon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapmelon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mapmelon.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mapmelon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapmelon.com/terms-of-service
coverage:
  checked: '2026-11-17'
  detail: Documentation pages exist but provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.mapmelon.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Mapmelon is a coliving platform that helps remote workers and digital nomads discover, book, and connect with community‑verified coliving spaces worldwide. The service curates listings, provides detailed reviews, and offers tools for long‑stay deals, events, and community engagement, aiming to make remote work life comfortable and socially rich.
image: https://www.mapmelon.com/images/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.mapmelon.com.
  name: Mapmelon MCP Server
  slug: mapmelon-com-mcp-yml
modified: '2026-11-17'
name: Mapmelon
nav: Providers
network: true
overview: 'Mapmelon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Co-Living, Remote Work, Community, Travel, and Housing.


  Mapmelon''s developer surface includes support, documentation, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 13.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapmelon-com/mapmelon-com-2026-12-08T230045.png
security:
- kind: domain-security
  name: Mapmelon Domain Security
  slug: mapmelon-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mapmelon-com
tags:
- Co-Living
- Remote Work
- Community
- Travel
- Housing
website: https://www.mapmelon.com/
---
