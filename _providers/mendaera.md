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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mendaera/security/mendaera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendaera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mendaera.com/
- group: company
  title: ''
  type: About
  url: https://www.mendaera.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.mendaera.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.mendaera.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mendaera.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mendaera.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/mendaera/terms/mendaera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mendaera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mendaera/privacy/mendaera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mendaera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mendaera/eligibility/mendaera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mendaera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mendaera/ai-preferences/mendaera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mendaera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mendaera/data-license/mendaera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mendaera-data-license.yml
created: '2026-07-17'
description: Mendaera is a healthcare robotics company building the Focalist handheld robotic system, which combines robotics, real-time ultrasound imaging, and software to guide needle-based medical procedures with greater precision and consistency. The FDA-cleared platform is preparing for broad commercial launch in 2026. Mendaera is backed by Lux Capital, Threshold Ventures, Founders Fund, PFM Health Sciences, and Puma Venture Capital. The company is focused on medical devices rather than a developer-facing platform; as of this profile it publishes no public API, developer portal, SDK, or technical documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mendaera.png
layout: provider
modified: '2026-07-20'
name: Mendaera
nav: Providers
network: true
overview: 'Mendaera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Robotics, Medical Devices, and Ultrasound.


  Mendaera''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mendaera/mendaera-2026-08-07T172512.png
security:
- kind: domain-security
  name: Mendaera Domain Security
  slug: mendaera-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mendaera
tags:
- Company
- Healthcare
- Robotics
- Medical Devices
- Ultrasound
- Surgery
- Medical Technology
- Health
website: https://www.mendaera.com/
---
