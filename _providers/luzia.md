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
  url: https://luzia.com
- group: start
  title: ''
  type: SignUp
  url: https://chat.luzia.com/
- group: company
  title: ''
  type: Blog
  url: https://luzia.com/actualidad
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luzia.com/politica-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luzia.com/terminos-y-condiciones
- group: auth
  href: https://artifacts.apis.io/luzia/security/luzia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luzia-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/luzia/terms/luzia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luzia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luzia/privacy/luzia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luzia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luzia/eligibility/luzia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luzia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/luzia/data-license/luzia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luzia-data-license.yml
created: '2026-07-17'
description: 'Luzia is a consumer-facing artificial intelligence assistant serving 85M+ users across web, iOS, Android, desktop, and WhatsApp, with a strong presence in Spanish- and Portuguese-speaking markets where it ranks as the #1 app in several countries. The free assistant offers AI chat, image generation, PDF understanding, web search, and an agentic "LuziClaw" task mode, with a Luzia+ premium subscription adding advanced reasoning, custom AI characters, and higher generation limits. Luzia is a portfolio company of Prosus Ventures. As of this enrichment pass, Luzia publishes no public developer API, developer portal, or documentation surface; this profile captures its public identity and domain-security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luzia.png
layout: provider
modified: '2026-07-20'
name: Luzia
nav: Providers
network: true
overview: 'Luzia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Assistant, Chatbots, and Consumer.


  Luzia''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luzia/luzia-2026-07-25T225742.png
security:
- kind: domain-security
  name: Luzia Domain Security
  slug: luzia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: luzia
tags:
- Company
- Artificial Intelligence
- AI Assistant
- Chatbots
- Consumer
- Image Generation
- WhatsApp
website: https://luzia.com
---
