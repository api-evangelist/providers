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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.caresense.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caresense.ai/terms-and-condition
- group: operate
  title: ''
  type: Support
  url: https://www.caresense.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://web.caresense.ai/app
- group: auth
  href: https://artifacts.apis.io/caresense-pte-ltd/security/caresense-pte-ltd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/caresense-pte-ltd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/caresense-pte-ltd/security/caresense-pte-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caresense-pte-ltd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/caresense-pte-ltd/llms/caresense-pte-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caresense-pte-ltd-llms.txt
- group: company
  title: ''
  type: About
  url: https://www.caresense.ai/about
- group: other
  title: ''
  type: Resources
  url: https://www.caresense.ai/resources
- group: company
  title: ''
  type: LinkedIn
  url: https://sg.linkedin.com/company/caresense
- group: other
  title: CareSense.ai for Android
  type: Application
  url: https://play.google.com/store/apps/details?id=com.caresenseai.caresenseai
- group: other
  title: CareSense.ai web app
  type: Application
  url: https://web.caresense.ai/app
- group: commercial
  href: https://artifacts.apis.io/caresense-pte-ltd/terms/caresense-pte-ltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caresense-pte-ltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caresense-pte-ltd/eligibility/caresense-pte-ltd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caresense-pte-ltd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caresense-pte-ltd/ai-preferences/caresense-pte-ltd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caresense-pte-ltd-ai-preferences.yml
created: '2026-07-17'
description: 'CareSense Pte. Ltd. (CareSense.ai) is a Singapore-based preventive digital health company building AI-powered health coaching. Its flagship product is Mandy, a 24/7 AI health coach delivered over chat and voice, paired with the CareSense.ai app — a personal health dashboard covering nutrition, exercise, sleep and stress — and integrated health services including blood testing and telemedicine. The company sells both to individuals and to enterprise teams as a workplace wellbeing programme. CareSense was incorporated in Singapore on 14 June 2024 (UEN 202424008M), registered at 160 Robinson Road #14-04, and was founded by Lucas Ngoo, co-founder of Carousell, and Julian Koo, founder of the home-care platform Jaga-Me. As of this enrichment pass CareSense publishes no public API, developer portal, API documentation or SDKs; its technology surface is consumer and enterprise applications fronted by a Vanta-hosted trust center.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caresense-pte-ltd.png
layout: provider
modified: '2026-07-20'
name: Caresense
nav: Providers
network: true
overview: 'Caresense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Artificial Intelligence, and Health Coaching.


  Caresense''s developer surface includes support, signup flow, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caresense-pte-ltd/caresense-pte-ltd-2026-07-25T204555.png
security:
- kind: domain-security
  name: Caresense Domain Security
  slug: caresense-pte-ltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Caresense Trust Center
  slug: caresense-pte-ltd-trust-center
  summary_line: trust center published
slug: caresense-pte-ltd
tags:
- Company
- Health
- Digital Health
- Artificial Intelligence
- Health Coaching
- Preventive Health
- Telehealth
- Wellness
- Singapore
- Mobile App
website: https://www.caresense.ai/
---
