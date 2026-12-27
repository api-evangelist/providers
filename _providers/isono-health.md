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
- group: company
  title: ''
  type: Website
  url: https://isonohealth.com
- group: operate
  title: ''
  type: Support
  url: https://isonohealth.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/isono-health/security/isono-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isono-health-domain-security.yml
created: '2026-07-17'
description: iSono Health is a Sunnyvale, California medical device company behind ATUSA, described as the first AI-driven portable and automated 3D breast ultrasound scanner. ATUSA performs fully automated whole-breast imaging in about two minutes per breast without a trained sonographer, pairing a 3D ultrasound scanner and wearable accessory with a Windows desktop/tablet application and HIPAA-compliant cloud storage for real-time 2D and 3D visualization, lesion localization, and remote monitoring. The system is FDA 510(k) cleared and targets more accessible point-of-care breast cancer screening and monitoring. iSono Health is a Y Combinator-backed company. No public developer API, SDK, or documentation surface is currently published.
image: https://isonohealth.com/wp-content/uploads/2025/11/Atusa_rgb_blue.png
layout: provider
modified: '2026-07-19'
name: Isono Health
nav: Providers
network: true
overview: 'Isono Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Imaging, Breast Imaging, and Ultrasound.


  Isono Health''s developer surface includes support and 2 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.08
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isono-health/isono-health-2026-07-25T222947.png
security:
- kind: domain-security
  name: Isono Health Domain Security
  slug: isono-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: isono-health
tags:
- Company
- Medical Devices
- Medical Imaging
- Breast Imaging
- Ultrasound
- Women's Health
- Diagnostics
- Health
- FDA Cleared
- Y Combinator
website: https://isonohealth.com
---
