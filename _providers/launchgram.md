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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/launchgram/security/launchgram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchgram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchgram.com
created: '2026-07-17'
description: 'LaunchGram entered the API Evangelist network from the 500 Global (500 Startups) portfolio listing at 500.co/portfolio, which remains the only sourced record of the company. A July 2026 enrichment probe found no live company presence behind the name: launchgram.com no longer serves a company site but a Spaceship domain-marketplace parking page offering the domain itself for sale (listed at $2,588 outright, or lease-to-own), the domain publishes no MX records, and none of the conventional developer subdomains (api, docs, developer, developers, app, status) resolve. No developer portal, documentation, API reference, OpenAPI or other machine-readable definition, SDK, or package-registry client library could be found, and requests to the /.well-known/ discovery paths return no response at all. This profile is retained in the API Evangelist network as an identity record for a defunct 500 Global portfolio lead; there is no API surface to enrich, and no artifacts have been generated
  for it.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/launchgram.png
layout: provider
modified: '2026-07-19'
name: LaunchGram
nav: Providers
network: true
overview: LaunchGram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Startups, Portfolio, Defunct, and Domain Parked.
random_paper: 18
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchgram/launchgram-2026-07-25T224629.png
security:
- kind: domain-security
  name: LaunchGram Domain Security
  slug: launchgram-domain-security
  summary_line: TLSv1.3
slug: launchgram
tags:
- Company
- Startups
- Portfolio
- Defunct
- Domain Parked
website: https://launchgram.com
---
