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
  href: https://artifacts.apis.io/consure-medical/security/consure-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consure-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.consuremedical.com
- group: company
  title: ''
  type: Blog
  url: https://www.consuremedical.com/articles/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.consuremedical.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.consuremedical.com/term-of-use/
created: '2026-07-17'
description: Consure Medical is a nurse-centric medical device company with Silicon Valley roots that develops incontinence and critical-care management solutions for hospitals. Its product line includes the QiVi family of truly external male and female urine management catheters, the Qora SMK manual stool management kit, and the Qoramatic automated stool management system, all designed to reduce catheter-associated urinary tract infections (CAUTI), incontinence-associated dermatitis (IAD), and hospital-acquired conditions while improving patient dignity. The company operates from San Diego, California and New Delhi, India, and markets its devices through partners such as Medline. This is a company profile in the API Evangelist network; Consure Medical publishes no public developer API, documentation, or specification surface at the time of enrichment.
image: https://www.consuremedical.com/wp-content/uploads/2021/12/logo-new.png
layout: provider
modified: '2026-07-18'
name: Consure Medical
nav: Providers
network: true
overview: 'Consure Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Incontinence Management, and Critical Care.


  Consure Medical''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/consure-medical/consure-medical-2026-07-25T210328.png
security:
- kind: domain-security
  name: Consure Medical Domain Security
  slug: consure-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: consure-medical
tags:
- Company
- Healthcare
- Medical Devices
- Incontinence Management
- Critical Care
- Medical Technology
website: https://www.consuremedical.com
---
