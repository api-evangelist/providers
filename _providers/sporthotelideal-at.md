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
- description: Live availability, pricing and booking links for Sporthotel IDEAL Hochgurgl as provided by the MCP endpoint.
  name: Sporthotel IDEAL API
  slug: sporthotel-ideal-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sporthotelideal-at/well-known/sporthotelideal-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sporthotelideal-at-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sporthotelideal-at/llms/sporthotelideal-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sporthotelideal-at-llms.txt
- group: agent
  href: https://artifacts.apis.io/sporthotelideal-at/mcp/sporthotelideal-at-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sporthotelideal-at-mcp.yml
- group: other
  href: https://artifacts.apis.io/sporthotelideal-at/hosts/sporthotelideal-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sporthotelideal-at-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sporthotelideal.at/en/terms-of-website.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sporthotelideal.at/de/datenschutz.php?iframe=1
- group: auth
  href: https://artifacts.apis.io/sporthotelideal-at/security/sporthotelideal-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sporthotelideal-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sporthotelideal.at/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sporthotelideal.at/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.sporthotelideal.at/openapi.json
  - status: 0
    url: https://api.sporthotelideal.at/openapi.yaml
  - status: 200
    url: https://booking.sporthotelideal.at/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sporthotel IDEAL is a luxury hotel located in Obergurgl-Hochgurgl, Tyrol, Austria. It offers ski-in/ski-out accommodation, various room types, wellness facilities, dining options, and event spaces. The hotel provides online booking, detailed information on services, and multilingual support for guests planning vacations in the Ötztal region.
image: https://www.sporthotelideal.at/bilder/useruploads/mediums/hotel-ideal7.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at booking.sporthotelideal.at.
  name: Sporthotel IDEAL MCP Server
  slug: sporthotelideal-at-mcp-yml
modified: '2026-11-25'
name: Sporthotel IDEAL
nav: Providers
network: true
overview: 'Sporthotel IDEAL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Tourism, Austria, and Ski.


  Sporthotel IDEAL''s developer surface includes documentation and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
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
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sporthotel IDEAL Domain Security
  slug: sporthotelideal-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sporthotelideal-at
tags:
- Hospitality
- Hotels
- Tourism
- Austria
- Ski
website: https://sporthotelideal.at/
---
