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
  href: https://artifacts.apis.io/omsignal/security/omsignal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omsignal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omsignal.com
created: '2026-07-17'
description: 'OMsignal was a Montreal-based biometric smart-apparel startup, backed by Bessemer Venture Partners, that built compression shirts and the OMbra sports bra with embedded textile sensors streaming heart-rate, breathing, and activity data to a companion mobile app. The brand no longer operates independently: the omsignal.com domain now 301-redirects to hexoskin.com (Carre Technologies / Hexoskin), the biometric smart-clothing company that absorbed the product line. As of this enrichment pass OMsignal publishes no independent developer portal, API, or documentation of its own, and omsignal.com itself serves no API artifacts or well-known metadata.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omsignal.png
layout: provider
modified: '2026-09-15'
name: OMsignal
nav: Providers
network: true
overview: OMsignal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Wearables, Biometrics, and Smart Clothing.
random_paper: 18
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omsignal/omsignal-2026-08-07T190204.png
security:
- kind: domain-security
  name: OMsignal Domain Security
  slug: omsignal-domain-security
  summary_line: TLSv1.3
slug: omsignal
tags:
- Company
- Consumer
- Wearables
- Biometrics
- Smart Clothing
- Health
- Defunct
website: https://www.omsignal.com
---
