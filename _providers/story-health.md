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
  href: https://artifacts.apis.io/story-health/security/story-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/story-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storyhealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storyhealth.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/story-health/privacy/story-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/story-health-privacy-policy.yml
created: '2026-07-17'
description: Story Health was a virtual specialty care company founded in 2020 by Tom Stanis (a Google Verily co-founder), Nikhil Roy, and cardiologist Dr. Ashul Govil. Its platform went beyond video visits to give specialty clinicians digital tools for continuous, protocol-driven care at scale, focusing initially on cardiology with care-plan optimization, therapy titration, and evidence-based adjustments between visits. The company raised roughly $27M (a $4M seed in 2020 and a $22.6M Series A in 2022) from investors including General Catalyst and Define Ventures, and was acquired by Innovaccer in September 2025. It operates a marketing web presence but publishes no public developer, API, or documentation surface.
image: https://cdn.prod.website-files.com/5fa9c92d737a4a6a5e872672/5fac6ed49afd8b8d676c355d_SH_logo_badge_256px%401x.png
layout: provider
modified: '2026-07-21'
name: Story Health
nav: Providers
network: true
overview: Story Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Virtual Care, and Specialty Care.
random_paper: 12
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/story-health/story-health-2026-09-02T160943.png
security:
- kind: domain-security
  name: Story Health Domain Security
  slug: story-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: story-health
tags:
- Company
- Healthcare
- Digital Health
- Virtual Care
- Specialty Care
- Cardiology
- Telehealth
website: https://www.storyhealth.com
---
