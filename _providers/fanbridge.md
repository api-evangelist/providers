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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fanbridge/security/fanbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fanbridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fanbridge.com
- group: company
  title: Kit (formerly ConvertKit) - FanBridge successor
  type: SuccessorWebsite
  url: https://kit.com/fanbridge
created: '2026-07-17'
description: FanBridge was an email and SMS marketing platform for musicians, artists, bands, and creators, letting them grow and message their fan mailing lists, run newsletters, and capture subscribers from shows and social channels. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network as a stub. Enrichment (2026-07-19) confirmed FanBridge is defunct - it was acquired by Kit (formerly ConvertKit) and ceased operations on April 11, 2022, with active accounts migrated to the Kit platform. The domain fanbridge.com now 302-redirects to kit.com/fanbridge. There is no standalone FanBridge developer API, documentation, SDK, or event surface; the developer docs linked from the destination site belong to Kit, not FanBridge.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fanbridge.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.kit.com over HTTP.
  name: Fanbridge MCP Server
  slug: fanbridge
modified: '2026-09-15'
name: Fanbridge
nav: Providers
network: true
overview: Fanbridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Marketing, SMS Marketing, Music, and Musicians.
random_paper: 10
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/fanbridge/fanbridge-2026-10-11T184857.png
security:
- kind: domain-security
  name: Fanbridge Domain Security
  slug: fanbridge-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fanbridge
tags:
- Company
- Email Marketing
- SMS Marketing
- Music
- Musicians
- Fan Engagement
- Marketing
- Newsletters
- Defunct
website: https://fanbridge.com
---
