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
  href: https://artifacts.apis.io/tia-health/security/tia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiahealth.com/
- group: company
  title: ''
  type: About
  url: https://tiahealth.com/about/
- group: company
  title: ''
  type: Blog
  url: https://tiahealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tiahealth.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://tiahealth.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.tiahealth.com/auth/login/tiaHealth;patientLogin=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiahealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiahealth.com/tia-privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tiahealth.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://book.tiahealth.com/
- group: agent
  href: https://artifacts.apis.io/tia-health/llms/tia-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tia-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tia-health/terms/tia-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tia-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tia-health/privacy/tia-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tia-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tia-health/eligibility/tia-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tia-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tia-health/data-license/tia-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tia-health-data-license.yml
created: '2026-07-24'
description: Tia Health is a Canadian telehealth platform that connects patients with licensed Canadian providers - family doctors, nurse practitioners, specialists, and naturopaths - for on-demand virtual care by phone, video, and secure messaging. Its services span virtual walk-in and family-practice appointments, prescription renewals, sick notes, lab requisitions, and mental health therapy (via partner Focus Mental Wellness), with visits covered by provincial health plans in Ontario (OHIP), British Columbia (MSP), and Alberta (AHCIP) and paid options elsewhere. Tia Health is part of the WELL Health Technologies Corp. clinic network, one of the largest outpatient networks in Canada. As of this review Tia Health is a consumer-facing virtual-care product with no public developer portal, no documented REST/OpenAPI, and no exposed HL7 FHIR CapabilityStatement or SMART-on-FHIR configuration; interoperability in the Canadian market is stewarded federally through Canada Health Infoway's pan-Canadian
  FHIR (CA Core / CA Baseline) specifications, which this platform does not publicly surface.
image: https://tiahealth.com/wp-content/uploads/2020/11/Tia-Health-RGB-Colour.png
layout: provider
modified: '2026-07-24'
name: Tia Health
nav: Providers
network: true
overview: 'Tia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Canada, Telehealth, Virtual Care, and Digital Health.


  Tia Health''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/tia-health/tia-health-2026-09-02T163658.png
security:
- kind: domain-security
  name: Tia Health Domain Security
  slug: tia-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tia-health
tags:
- Healthcare
- Canada
- Telehealth
- Virtual Care
- Digital Health
- Primary Care
- Mental Health
- Prescriptions
website: https://tiahealth.com/
---
