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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing real-time transit data for US cities, documented at the provider's docs site.
  name: Transit MCP API
  slug: transit-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/transitmcp-com/llms/transitmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transitmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transitmcp-com/hosts/transitmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transitmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transitmcp-com/vendors/transitmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transitmcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transitmcp-com/security/transitmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transitmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transitmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://transitmcp.com/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transitmcp.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transitmcp.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://transitmcp.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aarekaz/transit-mcp
coverage:
  checked: '2026-11-27'
  detail: Provider docs are served as JavaScript-rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://transitmcp.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Transit MCP provides real-time transit data for major US cities, enabling AI assistants and applications to answer questions about train schedules, service disruptions, and route planning. The platform aggregates data from agencies such as WMATA, MTA, and the Bay Area transit authorities, offering a simple, unauthenticated HTTP endpoint that can be integrated into LLMs, chat plugins, and custom clients. It supports regions including New York, Washington DC, and the San Francisco Bay Area, and is openly documented with examples and tools for developers.
image: https://transitmcp.com/og-image.png
layout: provider
modified: '2026-11-26'
name: Transit MCP
nav: Providers
network: true
overview: 'Transit MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transit, Artificial Intelligence, Real-Time, Public APIs, and Transportation.


  Transit MCP''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transit MCP Domain Security
  slug: transitmcp-com-domain-security
  summary_line: TLSv1.3
slug: transitmcp-com
tags:
- Transit
- Artificial Intelligence
- Real-Time
- Public APIs
- Transportation
website: https://transitmcp.com/
---
