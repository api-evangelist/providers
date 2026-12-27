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
  href: https://artifacts.apis.io/conformal-medical/security/conformal-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conformal-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conformalmedical.com/
- group: company
  title: ''
  type: About
  url: https://conformalmedical.com/company/about
- group: company
  title: ''
  type: News
  url: https://conformalmedical.com/company/news
- group: operate
  title: ''
  type: Support
  url: https://conformalmedical.com/company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conformalmedical.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conformalmedical.com/privacy-policy-2
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conformal-medical
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/conformal-medical_stock/
- group: commercial
  href: https://artifacts.apis.io/conformal-medical/terms/conformal-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conformal-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conformal-medical/privacy/conformal-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conformal-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conformal-medical/eligibility/conformal-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conformal-medical-eligibility.yml
coverage:
  checked: '2026-08-09'
  detail: Conformal Medical is a Class III cardiac implant manufacturer (the CLAAS/AcuFORM LAAO system, acquired by W. L. Gore on 2026-02-19) whose conformalmedical.com site is a three-audience marketing brochure with no developer section at all — /developers, /api, /docs, /graphql and /llms.txt all return hard 404s against a control-verified 404 handler, and no GitHub organization or first-party package exists on any registry.
  evidence:
  - status: 404
    url: https://conformalmedical.com/developers
  - status: 404
    url: https://conformalmedical.com/openapi.json
  - status: 404
    url: https://conformalmedical.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/conformalmedical
  - status: 200
    url: https://conformalmedical.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: 'Conformal Medical, Inc. is a Nashua, New Hampshire medical device company developing the CLAAS (Conformal Left Atrial Appendage Seal) and next-generation CLAAS AcuFORM left atrial appendage occlusion (LAAO) systems, foam-based implants intended to seal the left atrial appendage and reduce stroke risk in patients with non-valvular atrial fibrillation without requiring pre-procedure CT sizing. The company runs the CONFORM pivotal IDE trial and the GLACE study, and publishes a public marketing site segmented for patients, physicians and company/investor audiences. W. L. Gore & Associates completed its acquisition of Conformal Medical on 2026-02-19. Conformal Medical is a regulated medical device manufacturer, not a software vendor: it operates no developer program, publishes no public API, SDK, webhook or machine-readable specification, and its only software artifacts are clinical-trial companion mobile apps for enrolled sites.'
layout: provider
modified: '2026-08-09'
name: Conformal Medical
nav: Providers
network: true
overview: 'Conformal Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Medical Technology.


  Conformal Medical''s developer surface includes product news, support, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conformal-medical/conformal-medical-2026-09-02T145130.png
security:
- kind: domain-security
  name: Conformal Medical Domain Security
  slug: conformal-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conformal-medical
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Medical Technology
- Clinical Trials
- Stroke Prevention
website: https://conformalmedical.com/
---
