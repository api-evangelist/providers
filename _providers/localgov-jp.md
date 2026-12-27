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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Japan grants and subsidies (central J-Grants + 1,916 municipalities)
  name: LocalGov.jp
  slug: localgovjp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/localgov-jp/security/localgov-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localgov-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localgov.jp/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://localgov.jp/blog
created: '2026-05-28'
description: Japan grants and subsidies (central J-Grants + 1,916 municipalities)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/localgov-jp.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.localgov.jp over HTTP; 8 tools listed.
  name: LocalGov.jp MCP Server
  slug: localgov-jp
modified: '2026-05-28'
name: LocalGov.jp
nav: Providers
network: true
overview: 'LocalGov.jp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government and Public APIs.


  LocalGov.jp''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 38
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
screenshot: https://apis.io/screenshots/localgov-jp/localgov-jp-2026-06-20T184633.png
security:
- kind: domain-security
  name: LocalGov.jp Domain Security
  slug: localgov-jp-domain-security
  summary_line: TLSv1.3
slug: localgov-jp
tags:
- Government
- Public APIs
website: https://localgov.jp/
---
