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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to the openwein.de directory of German winemakers via the Model Context Protocol (MCP).
  name: Openwein API
  slug: openwein-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/openwein-de/llms/openwein-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwein-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/openwein-de/mcp/openwein-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwein-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/openwein-de/hosts/openwein-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwein-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/openwein-de/security/openwein-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwein-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwein.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openwein.de/impressum/
coverage:
  checked: '2026-11-20'
  detail: The provider's documentation site renders content via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://www.openwein.de/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: openwein.de is an open directory of German winemakers, offering a comprehensive overview of wineries, vineyards, and wine-related businesses across Germany. The portal allows users to discover wineries, explore wine regions, and share experiences, fostering a community of wine enthusiasts. It provides listings of wine farms, tasting rooms, accommodations, and events, supporting both consumers and producers in the German wine landscape.
image: https://www.openwein.de/images/bg/02.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.openwein.de.
  name: openwein.de MCP Server
  slug: openwein-de-mcp-yml
modified: '2026-11-20'
name: openwein.de
nav: Providers
network: true
overview: openwein.de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wine, Directory, Community, Germany, and Winemakers.
random_paper: 35
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: openwein.de Domain Security
  slug: openwein-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: openwein-de
tags:
- Wine
- Directory
- Community
- Germany
- Winemakers
website: https://openwein.de/
---
