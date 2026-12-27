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
- group: agent
  href: https://artifacts.apis.io/accurx/well-known/accurx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accurx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/accurx/well-known/accurx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accurx-security.txt
- group: agent
  href: https://artifacts.apis.io/accurx/llms/accurx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accurx-llms.txt
- group: auth
  href: https://artifacts.apis.io/accurx/security/accurx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accurx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accurx/security/accurx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accurx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accurx.com/
- group: auth
  title: ''
  type: Security
  url: https://www.accurx.com/security
- group: operate
  title: ''
  type: Support
  url: https://support.accurx.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accurx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.accurx.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accurx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accurx.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accurx.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.accurx.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/accurx/terms/accurx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accurx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accurx/privacy/accurx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accurx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accurx/eligibility/accurx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accurx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accurx/ai-preferences/accurx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accurx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accurx/data-license/accurx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accurx-data-license.yml
created: '2026-07-24'
description: 'Accurx is a United Kingdom clinical communication and workflow company, founded in 2016 and headquartered in London, whose software is used across NHS primary care, secondary care, and community and mental health services to message patients, run patient triage, batch-message cohorts, book and remind appointments, and (via its Scribe product) draft clinical notes with AI. Accurx integrates around the NHS as an assured IM1 live supplier, using NHS Digital''s interoperability standards for primary care and connecting bi-directionally to the GP clinical-system duopoly (EMIS Health, TPP SystmOne) and Vision, plus NHS national services including the Personal Demographics Service (PDS), NHS Single Sign-On, NHS Login, and the NHS App. Accurx is a consumer and integrator of NHS FHIR and IM1 interfaces rather than a publisher of its own public developer API: as of this review it operates no public developer portal, no self-serve REST/FHIR API, and no downloadable OpenAPI or FHIR CapabilityStatement.
  Third-party and trust integrations are arranged through its partnerships and integration teams under partner agreement.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Accurx
nav: Providers
network: true
overview: 'Accurx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United Kingdom, Clinical Communication, NHS, and National Health System.


  Accurx''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 14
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
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accurx/accurx-2026-07-25T181445.png
security:
- kind: domain-security
  name: Accurx Domain Security
  slug: accurx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Accurx Vulnerability Disclosure
  slug: accurx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: accurx
tags:
- Healthcare
- United Kingdom
- Clinical Communication
- NHS
- National Health System
- Interoperability
- FHIR
- HL7
- Primary Care
- Clinical AI
- Patient Engagement
- Telehealth
website: https://www.accurx.com/
---
