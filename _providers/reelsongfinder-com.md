---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reelsongfinder-com/plans/reelsongfinder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelsongfinder-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reelsongfinder-com/llms/reelsongfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reelsongfinder-com-llms.txt
- group: build
  href: https://artifacts.apis.io/reelsongfinder-com/mcp/reelsongfinder-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/reelsongfinder-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reelsongfinder-com/mcp/reelsongfinder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reelsongfinder-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/reelsongfinder-com/hosts/reelsongfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelsongfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reelsongfinder-com/vendors/reelsongfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reelsongfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelsongfinder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelsongfinder.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://reelsongfinder.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://reelsongfinder.com/guides
- group: auth
  href: https://artifacts.apis.io/reelsongfinder-com/security/reelsongfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelsongfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelsongfinder.com/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.reelsongfinder.com/openapi.json
  - status: 404
    url: https://reelsongfinder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: ReelSongFinder offers a service that identifies the original song in public Instagram Reels, TikTok, or X videos by fingerprinting the audio against major catalogs. Users can paste a public link or upload a screen recording, then receive the title, artist, cover art, a 30‑second preview and store links after payment. The service is sold on a per‑identification basis ($4.99 for 20 songs) or via a yearly pass for up to 1,200 identifications.
image: https://reelsongfinder.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at reelsongfinder.com.
  name: ReelSongFinder MCP Server
  slug: reelsongfinder-com-mcp-yml
modified: '2026-11-22'
name: ReelSongFinder
nav: Providers
network: true
overview: 'ReelSongFinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Song Identification and Music Metadata.


  ReelSongFinder''s developer surface includes pricing, documentation, and 10 more developer resources.'
plans:
- name: ReelSongFinder Plans Pricing
  plan_count: 4
  slug: reelsongfinder-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReelSongFinder Domain Security
  slug: reelsongfinder-com-domain-security
  summary_line: TLSv1.3
slug: reelsongfinder-com
tags:
- Song Identification
- Music Metadata
website: https://reelsongfinder.com/
---
