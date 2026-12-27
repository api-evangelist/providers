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
    consent_identity: signal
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/humanoid/security/humanoid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanoid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speakertext.com
created: '2026-07-17'
description: Humanoid was surfaced as a portfolio company of 500-global and added to the API Evangelist network as a stub for enrichment. As of the 2026-07-19 enrichment pass its associated domain speakertext.com no longer serves a live product. The domain resolves (HTTP 200) but sits on GoDaddy parking infrastructure (IPs 15.197.148.33 / 3.33.130.190, ns65/ns66.domaincontrol.com nameservers) and every path — including /.well-known/* and fabricated paths — returns an identical parking lander that redirects to /lander (wildcard soft-404). No API, developer portal, documentation, OpenAPI, SDKs, or discovery surface could be found. The company appears defunct/inactive; there is no enrichable API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/humanoid.png
layout: provider
modified: '2026-09-15'
name: Humanoid
nav: Providers
network: true
overview: Humanoid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 500 Global, Parked Domain, and Defunct.
random_paper: 13
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanoid/humanoid-2026-10-11T185834.png
security:
- kind: domain-security
  name: Humanoid Domain Security
  slug: humanoid-domain-security
  summary_line: TLSv1.3
slug: humanoid
tags:
- Company
- 500 Global
- Parked Domain
- Defunct
website: https://speakertext.com
---
