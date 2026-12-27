---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.telepatia.ai/en/for-doctors
- group: commercial
  href: https://artifacts.apis.io/telepatia-ai/plans/telepatia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telepatia-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/telepatia-ai/security/telepatia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telepatia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telepatia.ai/en
- group: start
  title: ''
  type: SignUp
  url: https://scribe.telepatia.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://scribe.telepatia.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telepatia.ai/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telepatia.ai/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.telepatia.ai/en/news
- group: other
  href: https://artifacts.apis.io/telepatia-ai/privacy/telepatia-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telepatia-ai-privacy-policy.yml
created: '2026-07-17'
description: Telepatia is an AI-native clinical platform built for Latin American healthcare. It listens to doctor-patient consultations and generates clinical documentation in real time (AI Writer), surfaces evidence-based clinical recommendations during the visit (AI Advisor), integrates with 50+ electronic health record and hospital systems such as Epic, TASY, iClinic and MV (AI Integrator), and produces analytics on protocol adherence and clinical performance (AI Business Intelligence). Founded by Nicolas Abad and backed by a16z with a $33M Series A, the platform has deployed across 25+ hospital systems in Brazil, Colombia and Mexico. As of this enrichment pass Telepatia exposes a product and web application but publishes no public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telepatia-ai.png
layout: provider
modified: '2026-07-21'
name: Telepatia AI
nav: Providers
network: true
overview: 'Telepatia AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Documentation, and Medical Scribe.


  Telepatia AI''s developer surface includes pricing, signup flow, engineering blog, and 7 more developer resources.'
plans:
- name: Telepatia AI Plans Pricing
  plan_count: 3
  slug: telepatia-ai-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telepatia-ai/telepatia-ai-2026-09-02T162737.png
security:
- kind: domain-security
  name: Telepatia AI Domain Security
  slug: telepatia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telepatia-ai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Documentation
- Medical Scribe
- Electronic Health Records
- Latin America
- Clinical Decision Support
website: https://www.telepatia.ai/en
---
