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
- group: company
  title: ''
  type: Website
  url: https://aledade.com
- group: company
  title: ''
  type: Blog
  url: https://aledade.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.aledade.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aledade.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aledade.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/aledade/security/aledade-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aledade-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.aledade.com/
- group: auth
  href: https://artifacts.apis.io/aledade/security/aledade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aledade-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aledade/terms/aledade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aledade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aledade/privacy/aledade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aledade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aledade/eligibility/aledade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aledade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aledade/ai-preferences/aledade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aledade-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aledade/data-license/aledade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aledade-data-license.yml
created: '2026-07-17'
description: Aledade is a physician-led public benefit corporation and national leader in value-based care, partnering with independent primary care practices, community health centers, and health systems. It pairs data analytics, guided clinical workflows, integrated care solutions, and payer contracts to help primary care organizations succeed in accountable care organizations (ACOs) and value-based payment models, improving patient outcomes while supporting the business sustainability of independent practices. Added to the API Evangelist network as a portfolio company of gv, ivp, and lightspeed-venture-partners.
image: https://aledade.com/hubfs/Aledade%20Icon_Blue.png
layout: provider
modified: '2026-07-17'
name: Aledade
nav: Providers
network: true
overview: 'Aledade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Value-Based Care, and Primary Care.


  Aledade''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aledade/aledade-2026-07-25T195556.png
security:
- kind: domain-security
  name: Aledade Domain Security
  slug: aledade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aledade Trust Center
  slug: aledade-trust-center
  summary_line: HIPAA, NIST
slug: aledade
tags:
- Company
- Life Sciences
- Healthcare
- Value-Based Care
- Primary Care
- Accountable Care
- Population Health
- Health Data
website: https://aledade.com
---
