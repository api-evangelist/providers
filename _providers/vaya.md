---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://vaya.so/
- group: company
  title: ''
  type: Blog
  url: https://vaya.so/blog
- group: operate
  title: ''
  type: Support
  url: https://vaya.so/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaya.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaya.so/privacy
- group: agent
  href: https://artifacts.apis.io/vaya/llms/vaya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaya-llms.txt
- group: auth
  href: https://artifacts.apis.io/vaya/security/vaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vaya/terms/vaya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vaya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vaya/privacy/vaya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vaya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vaya/eligibility/vaya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vaya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vaya/ai-preferences/vaya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vaya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vaya/data-license/vaya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vaya-data-license.yml
created: '2026-07-17'
description: Vaya is an AI-powered Vedic astrology platform from Anuvaya Labs Technologies Pvt Ltd (New Delhi, India) that connects users with classically trained Parashari astrologers for live chat consultations, alongside free tools for Kundli (birth chart), horoscope, dasha, kundli matching, marriage prediction, navamsa, and panchang. Founded by Maahin Puri and Nitesh Kumar Niranjan (previously co-founders of Atlys), Vaya is backed by Accel, Arkam Ventures, and Weekend Fund, and ships as iOS and Android apps with no public API or developer program.
image: https://vaya.so/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Vaya
nav: Providers
network: true
overview: 'Vaya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Astrology, Vedic Astrology, and Consultations.


  Vaya''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vaya/vaya-2026-09-02T165514.png
security:
- kind: domain-security
  name: Vaya Domain Security
  slug: vaya-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vaya
tags:
- Company
- Artificial Intelligence
- Astrology
- Vedic Astrology
- Consultations
- Consumer App
- India
website: https://vaya.so/
---
