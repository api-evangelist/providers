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
  href: https://artifacts.apis.io/canopy-aerospace/security/canopy-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canopy-aerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canopy-ad.com/
- group: company
  title: ''
  type: Blog
  url: https://www.canopy-ad.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.canopy-ad.com/#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canopy-ad.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canopy-ad.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canopy-aerospace-defense
- group: agent
  href: https://artifacts.apis.io/canopy-aerospace/llms/canopy-aerospace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canopy-aerospace-llms.txt
- group: commercial
  href: https://artifacts.apis.io/canopy-aerospace/terms/canopy-aerospace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canopy-aerospace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canopy-aerospace/privacy/canopy-aerospace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canopy-aerospace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canopy-aerospace/eligibility/canopy-aerospace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canopy-aerospace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/canopy-aerospace/ai-preferences/canopy-aerospace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/canopy-aerospace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/canopy-aerospace/data-license/canopy-aerospace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canopy-aerospace-data-license.yml
created: '2026-07-17'
description: Canopy Aerospace & Defense (Canopy A&D) is a vertically integrated advanced materials platform serving the aerospace, defense, space, maritime, and power-electronics industries. The company manufactures and delivers highly specialized materials with exceptional insulative, absorptive, and signal-reducing characteristics, including thermal protection systems (TPS), ultra-high-temperature ceramics, additive-manufactured ceramic components, multi-layer insulation and soft goods, and composite structures. Formed by Trive Capital through the combination of Canopy Aerospace, Hera Technologies, and MSM Industries, Canopy partners with OEMs from initial design and R&D through turnkey manufacturing and refurbishment of reusable platforms, operating facilities across the US, UK, and Netherlands. This is a physical materials manufacturer and publishes no public developer API; this profile captures its web and identity surface.
image: https://www.canopy-ad.com/
layout: provider
modified: '2026-07-18'
name: Canopy Aerospace & Defense
nav: Providers
network: true
overview: 'Canopy Aerospace & Defense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Defense, Space, and Advanced Materials.


  Canopy Aerospace & Defense''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 11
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
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canopy-aerospace/canopy-aerospace-2026-07-25T204348.png
security:
- kind: domain-security
  name: Canopy Aerospace & Defense Domain Security
  slug: canopy-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: canopy-aerospace
tags:
- Company
- Aerospace
- Defense
- Space
- Advanced Materials
- Thermal Protection Systems
- Hypersonics
- 3D Printing
- Ceramics
website: https://www.canopy-ad.com/
---
