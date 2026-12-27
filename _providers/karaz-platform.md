---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Early-stage REST API for the Karaz platform exposing Karaz App resources (e.g. gamification Badges) and Karaz Care resources (e.g. Appointments), plus shared chat (WebSocket) events. HTTPS, version-pr
  name: Karaz API
  slug: karaz-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://karaz.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.karaz.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.karaz.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.karaz.app/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karaz.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karaz.app/privacy
- group: auth
  href: https://artifacts.apis.io/karaz-platform/authentication/karaz-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karaz-platform-authentication.yml
- group: design
  href: https://artifacts.apis.io/karaz-platform/conventions/karaz-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karaz-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/karaz-platform/conformance/karaz-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karaz-platform-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://karaz.app
- group: design
  href: https://artifacts.apis.io/karaz-platform/lifecycle/karaz-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karaz-platform-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/karaz-platform/well-known/karaz-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karaz-platform-well-known.yml
- group: auth
  href: https://artifacts.apis.io/karaz-platform/security/karaz-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karaz-platform-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/karaz-platform/llms/karaz-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karaz-platform-llms.txt
- group: commercial
  href: https://artifacts.apis.io/karaz-platform/terms/karaz-platform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karaz-platform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karaz-platform/privacy/karaz-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karaz-platform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karaz-platform/eligibility/karaz-platform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karaz-platform-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/karaz-platform/data-license/karaz-platform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karaz-platform-data-license.yml
created: '2026-07-17'
description: Karaz is an AI-driven Electronic Health Record (EHR) platform based in Saudi Arabia that connects healthcare practitioners, patients, insurance providers, and wellness vendors in a unified health-management ecosystem. It provides real-time biometric and continuous-glucose (CGM) monitoring, AI-driven treatment insights, patient and provider mobile apps, analytics and reporting, rewards and community engagement, and a health-vendor marketplace, with integrations across Apple, Abbott, Medtronic, Dexcom, Roche, Google, and Omron. The Karaz developer API (early-stage) exposes Karaz App and Karaz Care resources over HTTPS with Bearer-token authentication. Surfaced as a portfolio company of 500 Global and enriched by the API Evangelist pipeline from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karaz-platform.png
layout: provider
modified: '2026-07-20'
name: Karaz Platform
nav: Providers
network: true
overview: 'Karaz Platform is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Electronic Health Records, Health, and Remote Patient Monitoring.


  Karaz Platform''s developer surface includes documentation, getting-started guide, authentication, and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 12.1
      score: 17.7
      weight: 0.15
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 26.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karaz-platform/karaz-platform-2026-07-25T223502.png
security:
- kind: authentication
  name: Karaz Platform Authentication
  slug: karaz-platform-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Karaz Platform Domain Security
  slug: karaz-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: karaz-platform
tags:
- Company
- Healthcare
- Electronic Health Records
- Health
- Remote Patient Monitoring
- Appointments
- Artificial Intelligence
- Saudi Arabia
website: https://karaz.app
---
