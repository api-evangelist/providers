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
- description: IP/domain/URL reputation
  name: AlienVault Open Threat Exchange (OTX)
  slug: alienvault-open-threat-exchange-otx
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://otx.alienvault.com/blog/
- group: auth
  href: https://artifacts.apis.io/alienvault-open-threat-exchange-otx/security/alienvault-open-threat-exchange-otx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alienvault-open-threat-exchange-otx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otx.alienvault.com/api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: IP/domain/URL reputation
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alienvault-open-threat-exchange-otx.png
layout: provider
modified: '2026-10-06'
name: AlienVault Open Threat Exchange (OTX)
nav: Providers
network: true
overview: 'AlienVault Open Threat Exchange (OTX) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Anti Malware and Public APIs.


  AlienVault Open Threat Exchange (OTX)''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alienvault-open-threat-exchange-otx/alienvault-open-threat-exchange-otx-2026-06-20T171520.png
security:
- kind: domain-security
  name: AlienVault Open Threat Exchange (OTX) Domain Security
  slug: alienvault-open-threat-exchange-otx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alienvault-open-threat-exchange-otx
tags:
- Anti Malware
- Public APIs
website: https://otx.alienvault.com/api
---
