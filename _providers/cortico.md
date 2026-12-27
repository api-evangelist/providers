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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cortico/security/cortico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cortico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cortico.health/
- group: company
  title: ''
  type: About
  url: https://cortico.health/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://cortico.health/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cortico.health/article/
- group: operate
  title: ''
  type: Support
  url: https://cortico.health/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cortico-health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cortico.health/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cortico.health/legal/
- group: agent
  href: https://artifacts.apis.io/cortico/llms/cortico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cortico-llms.txt
- group: other
  href: https://artifacts.apis.io/cortico/privacy/cortico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cortico-privacy-policy.yml
created: '2026-07-24'
description: 'Cortico (Cortico Health Technologies) is a Vancouver, British Columbia based healthcare connection platform, founded in 2019, that links patients, medical clinics, and health records across Canada and the United States. Its patient-engagement suite layers online booking, automated appointment reminders, secure two-way patient messaging, digital intake forms, telemedicine, specialist e-referrals, payments, and AI-driven administrative automation on top of the electronic medical records (EMRs) clinics already run — most notably a supported two-way integration with OSCAR EMR through that system''s REST/SOAP web services, plus SMART on FHIR contextual launch and robotic process automation (RPA). Cortico is SOC 2 Type II and ISO 27001 certified and compliant with HIPAA, PIPEDA, and PHIPA. Cortico consumes EMR and FHIR interfaces rather than publishing its own public developer API: as of this review there is no public developer portal, API reference, or FHIR CapabilityStatement,
  and integration is delivered through a partnership and onboarding model rather than self-serve API access.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Cortico
nav: Providers
network: true
overview: 'Cortico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Canada, Patient Engagement, Electronic Health Records, and OSCAR EMR.


  Cortico''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 4.8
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
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cortico/cortico-2026-07-25T210445.png
security:
- kind: domain-security
  name: Cortico Domain Security
  slug: cortico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cortico
tags:
- Healthcare
- Canada
- Patient Engagement
- Electronic Health Records
- OSCAR EMR
- SMART on FHIR
- Telehealth
- Clinical Workflow Automation
- Interoperability
website: https://cortico.health/
---
