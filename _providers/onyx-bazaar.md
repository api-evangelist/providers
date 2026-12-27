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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free public leaderboard of x402 paid HTTP services indexed from Coinbase CDP discovery API
  name: Onyx Bazaar
  slug: onyx-bazaar
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://onyx-actions.onrender.com/news
- group: auth
  href: https://artifacts.apis.io/onyx-bazaar/security/onyx-bazaar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onyx-bazaar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onyx-actions.onrender.com/bazaar
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Free public leaderboard of x402 paid HTTP services indexed from Coinbase CDP discovery API
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onyx-bazaar.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onrender.com over HTTP.
  name: Onyx Bazaar MCP Server
  slug: onyx-bazaar
modified: '2026-10-06'
name: Onyx Bazaar
nav: Providers
network: true
overview: 'Onyx Bazaar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data and Public APIs.


  Onyx Bazaar''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onyx-bazaar/onyx-bazaar-2026-06-20T190723.png
security:
- kind: domain-security
  name: Onyx Bazaar Domain Security
  slug: onyx-bazaar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: onyx-bazaar
tags:
- Open Data
- Public APIs
website: https://onyx-actions.onrender.com/bazaar
---
