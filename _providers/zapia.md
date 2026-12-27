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
  href: https://artifacts.apis.io/zapia/security/zapia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zapia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zapia.com
- group: company
  title: ''
  type: Blog
  url: https://zapia.com/blog?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zapia.com/terms?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zapia.com/privacy?lang=en
- group: start
  title: ''
  type: SignUp
  url: https://app.zapia.com
- group: other
  title: ''
  type: Company
  url: https://brainlogic.ai
- group: commercial
  href: https://artifacts.apis.io/zapia/terms/zapia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zapia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zapia/privacy/zapia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zapia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zapia/eligibility/zapia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zapia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zapia/ai-preferences/zapia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zapia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zapia/data-license/zapia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zapia-data-license.yml
created: '2026-07-17'
description: 'Zapia is a personal AI assistant built for Latin America by BrainLogic AI (a Uruguay/Silicon Valley startup), delivered inside WhatsApp and as native Android and iOS apps plus a Flutter web app at app.zapia.com. It engages consumers in hyper-localized, natural-language conversations to compare prices, reply to and transcribe WhatsApp messages and voice notes, organize calendars (with Google Calendar sync), make reservations, and discover nearby businesses using BrainLogic''s database of millions of Latin American business WhatsApp numbers. Zapia runs on Claude via Google Cloud Vertex AI and has surpassed 5.5 million users across the region, backed by seed funding led by Prosus Ventures. It is a consumer (B2C) product: as of this pass it publishes no public developer API, OpenAPI specification, SDKs, or developer portal — this profile captures its public identity and consumer-facing surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zapia.png
layout: provider
modified: '2026-07-21'
name: Zapia
nav: Providers
network: true
overview: 'Zapia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Assistant, Conversational AI, and WhatsApp.


  Zapia''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zapia/zapia-2026-09-02T171448.png
security:
- kind: domain-security
  name: Zapia Domain Security
  slug: zapia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zapia
tags:
- Company
- Artificial Intelligence
- Assistant
- Conversational AI
- WhatsApp
- Consumer
- Latin America
- Messaging
website: https://zapia.com
---
