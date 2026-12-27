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
  href: https://artifacts.apis.io/simbel/security/simbel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simbel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simbel.com/en
- group: other
  title: ''
  type: LMS
  url: https://www.simbel.com/en/lms
- group: build
  title: ''
  type: Integrations
  url: https://www.simbel.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simbel.com/en/tarifs
- group: company
  title: ''
  type: Blog
  url: https://www.simbel.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.simbel.com/en/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.simbel.fr
- group: start
  title: ''
  type: Login
  url: https://app.simbel.fr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simbel.com/en/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simbel.com/en/confidentialite
- group: company
  title: ''
  type: About
  url: https://www.simbel.com/en/entreprise
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/simbel
- group: other
  href: https://artifacts.apis.io/simbel/privacy/simbel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simbel-privacy-policy.yml
created: '2026-07-17'
description: Simbel is a Paris-based HR technology company (founded 2021, backed by Speedinvest) offering a smart, unified training management suite that combines a Training Management System (TMS) and a Learning Management System (LMS) in one platform. It helps HR and L&D teams automate the full training lifecycle, from need assessment and request approvals through session organization, e-learning delivery, real-time reporting, and legal compliance (BPF, Qualiopi, BDES). Simbel connects to major HRIS and learning tools such as Workday, SAP SuccessFactors, ADP, Lucca, Payfit, BambooHR, 360Learning, and Docebo through pre-built integrations. As of this enrichment pass Simbel publishes no public developer API, API documentation, or developer portal; integrations are delivered as managed connectors rather than a self-serve public API.
image: https://cdn.prod.website-files.com/5f62405b9251cbe6c13adcd9/61813bd496c3c281e2c8ee7c_final_logo%202.png
layout: provider
modified: '2026-07-21'
name: Simbel
nav: Providers
network: true
overview: 'Simbel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Training, LMS, Training Management System, and TMS.


  Simbel''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simbel/simbel-2026-09-02T155523.png
security:
- kind: domain-security
  name: Simbel Domain Security
  slug: simbel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: simbel
tags:
- Company
- Training
- LMS
- Training Management System
- TMS
- Human Resources
- Learning and Development
- Compliance
- EdTech
website: https://www.simbel.com/en
---
