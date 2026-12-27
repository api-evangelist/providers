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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/stand/security/stand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.standshoes.com/
- group: operate
  title: ''
  type: Support
  url: https://www.standshoes.com/pages/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.standshoes.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.standshoes.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/stand/terms/stand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stand/privacy/stand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stand/eligibility/stand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stand-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stand/ai-preferences/stand-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stand-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stand/data-license/stand-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stand-data-license.yml
created: '2026-07-17'
description: STAND+ is a Techstars-backed footwear company making biomechanically engineered "energy-recovery" shoes for people who spend long hours standing or walking - healthcare workers, frontline and workforce professionals, athletes, and everyday movers. Its proprietary midsole is designed to dissipate and disperse impact energy outward rather than returning it into the joints, which the company markets for fatigue and pain reduction. The product lineup includes the AntiGrav1, AntiGrav2, and AG3 recovery shoes, the Gales Pro and Gales Frontline workforce and healthcare lines, and standalone recovery insoles. STAND+ is APMA (American Podiatric Medical Association) certified and HSA/FSA eligible through a Truemed partnership. This is a direct-to-consumer e-commerce brand (standshoes.com) with no public developer API, SDK, or integration surface at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stand.png
layout: provider
modified: '2026-07-21'
name: STAND+
nav: Providers
network: true
overview: 'STAND+ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Footwear, Consumer Products, E-Commerce, and Health.


  STAND+''s developer surface includes support and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/stand/stand-2026-09-02T160742.png
security:
- kind: domain-security
  name: STAND+ Domain Security
  slug: stand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stand
tags:
- Company
- Footwear
- Consumer Products
- E-Commerce
- Health
- Wearables
- Recovery
- Retail
website: https://www.standshoes.com/
---
