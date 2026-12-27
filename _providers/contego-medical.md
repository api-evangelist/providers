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
api_count: 1
apis:
- description: API reference (access gated by bot challenge, no open spec discovered)
  name: Contego Medical API
  slug: contego-medical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/contego-medical/hosts/contego-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contego-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/contego-medical/vendors/contego-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contego-medical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contego-medical/security/contego-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contego-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contegomedical.com
- group: docs
  title: ''
  type: Documentation
  url: https://contegomedical.com/company/
- group: start
  title: ''
  type: GettingStarted
  url: https://contegomedical.com/company/
- group: operate
  title: ''
  type: Support
  url: https://contegomedical.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://contegomedical.com/company/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contegomedical.com/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contegomedical.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/contego-medical/terms/contego-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contego-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contego-medical/privacy/contego-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contego-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contego-medical/eligibility/contego-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contego-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contego-medical/ai-preferences/contego-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contego-medical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contego-medical/data-license/contego-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contego-medical-data-license.yml
created: '2026-10-10'
description: Contego Medical develops integrated embolic protection and revascularization solutions for carotid and peripheral vascular disease, aiming to improve patient outcomes and procedural efficiency. The company partners with Medtronic for U.S. distribution and offers products such as Neuroguard IEP, Excipio, and Vanguard IEP, with a focus on simplifying complex vascular procedures.
image: https://contegomedical.com/wp-content/uploads/2022/10/contego-logo.svg
layout: provider
modified: '2026-10-10'
name: Contego Medical
nav: Providers
network: true
overview: 'Contego Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Vascular, Revascularization, Embolic Protection, and Healthcare.


  Contego Medical''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 17.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contego-medical/contego-medical-2026-11-03T125206.png
security:
- kind: domain-security
  name: Contego Medical Domain Security
  slug: contego-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contego-medical
tags:
- Medical Devices
- Vascular
- Revascularization
- Embolic Protection
- Healthcare
website: https://contegomedical.com
---
