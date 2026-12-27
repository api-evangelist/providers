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
  href: https://artifacts.apis.io/tapshots/security/tapshots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapshots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videokits.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tapshot-inc-
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/tapshot
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/videokits-pro/id913396081
created: '2026-07-17'
description: Tapshot, Inc. (marketed as Videokits) is a Cupertino, California company founded in 2012 that builds a mobile-first video capture and survey platform. Its Videokits Pro apps guide users through structured "kits" of survey questions and shot lists to capture video interviews and NPS/demographic survey responses in the field, then upload them to a web portal for storage, transcoding, streaming, and analysis. The company was surfaced as a 500 Global portfolio company and added to the API Evangelist network for enrichment. As of this pass the public website (videokits.com) does not respond and no developer/API surface (OpenAPI, SDK, developer portal, or GitHub organization) could be found; the iOS/iPad app was last updated June 2023, indicating a dormant product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tapshots.png
layout: provider
modified: '2026-07-21'
name: Tapshots
nav: Providers
network: true
overview: Tapshots is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Mobile, Video Capture, and Surveys.
random_paper: 6
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 2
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tapshots Domain Security
  slug: tapshots-domain-security
  summary_line: DNSSEC
slug: tapshots
tags:
- Company
- Video
- Mobile
- Video Capture
- Surveys
- Market Research
- Video Production
website: https://videokits.com
---
