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
  href: https://artifacts.apis.io/kidas/security/kidas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kidas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getkidas.com/
- group: company
  title: ''
  type: Blog
  url: https://getkidas.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getkidas.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getkidas.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://gaming.getkidas.com/login/
- group: commercial
  href: https://artifacts.apis.io/kidas/terms/kidas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kidas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kidas/privacy/kidas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kidas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kidas/eligibility/kidas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kidas-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kidas/data-license/kidas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kidas-data-license.yml
created: '2026-07-17'
description: Kidas is a Techstars-backed trust-and-safety company that builds white-label scam detection and online-protection solutions for enterprises and consumers. Its ProtectMe platform monitors PC gaming and Discord voice and text channels for cyberbullying, predators, phishing, and scams, and its broader suite adds SMS scam detection, email protection, a scam-screening chatbot, and deepfake/impersonation defense that integrate into existing customer channels. Kidas markets custom builds and lists Aura, Comcast, Overwolf, Razer, Walmart, Intel, and Best Buy among its customers. No public developer API, OpenAPI, or SDK surface is published as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kidas.png
layout: provider
modified: '2026-07-19'
name: Kidas
nav: Providers
network: true
overview: 'Kidas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust and Safety, Scam Detection, Fraud Prevention, and Cybersecurity.


  Kidas'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 8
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
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kidas/kidas-2026-07-25T223723.png
security:
- kind: domain-security
  name: Kidas Domain Security
  slug: kidas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kidas
tags:
- Company
- Trust and Safety
- Scam Detection
- Fraud Prevention
- Cybersecurity
- Gaming
- Deepfake Protection
- Discord
website: https://getkidas.com/
---
