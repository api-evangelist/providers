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
  href: https://artifacts.apis.io/alleviant-medical/security/alleviant-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alleviant-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alleviantmedical.com
- group: other
  title: ''
  type: Product
  url: https://alleviantmedical.com/hf-shunt-therapy
- group: other
  title: ''
  type: HealthcareProfessionals
  url: https://alleviantmedical.com/healthcare-professionals
- group: start
  title: ''
  type: ClinicalTrials
  url: https://alleviantmedical.com/allay-hf
- group: company
  title: ''
  type: Blog
  url: https://alleviantmedical.com/press-resources
- group: operate
  title: ''
  type: PressReleases
  url: https://alleviantmedical.com/press-resources
- group: other
  title: ''
  type: Locations
  url: https://alleviantmedical.com/find-a-center
- group: other
  title: ''
  type: Patents
  url: https://alleviantmedical.com/patents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alleviantmedical.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alleviantmedical.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alleviant-medical/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/alleviant
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/alleviantmedical
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/alleviant-medical_stock/
- group: agent
  href: https://artifacts.apis.io/alleviant-medical/llms/alleviant-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alleviant-medical-llms.txt
- group: other
  href: https://artifacts.apis.io/alleviant-medical/privacy/alleviant-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alleviant-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alleviant-medical/eligibility/alleviant-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alleviant-medical-eligibility.yml
coverage:
  checked: '2026-08-06'
  detail: Alleviant Medical is a clinical-stage cardiac device company whose product is an investigational transcatheter shunt procedure, not software, so there is nothing to expose as an API; alleviantmedical.com is a 25-page clinician and patient-education site with no /developers or /api path and no api./docs./developer. subdomain resolving in DNS at all.
  evidence:
  - status: 404
    url: https://alleviantmedical.com/developers
  - status: 404
    url: https://alleviantmedical.com/openapi.json
  - status: 404
    url: https://alleviantmedical.com/llms.txt
  - status: 404
    url: https://alleviantmedical.com/.well-known/agent-card.json
  - status: 404
    url: https://alleviantmedical.com/.well-known/security.txt
  - status: 0
    url: https://api.alleviantmedical.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Alleviant Medical, Inc. is a clinical-stage medical device company headquartered in Austin, Texas, founded in 2017 to develop minimally invasive, transcatheter therapies for heart failure. The Alleviant System is an investigational, no-implant approach that creates a small interatrial passageway to relieve elevated left atrial pressure without leaving a permanent device behind; it holds U.S. FDA Breakthrough Device designation for both preserved and reduced ejection fraction heart failure and is under study in the FDA-approved ALLAY-HF and ALLAY-HFrEF pivotal trials. The company has raised roughly $164M across a $75M round led by S3 Ventures and RiverVest Venture Partners and a $90M round led by Gilde Healthcare with Omega Funds, Vensana Capital, Longview Ventures, Gilmartin Capital and the TMC Venture Fund. Alleviant is a device and clinical-trial business, not a software business: it publishes no developer portal, no public API, no SDK and no machine-readable specification,
  and its public web surface is limited to clinician, patient-education, investor and press material.'
image: https://alleviantmedical.com/logo.svg
layout: provider
modified: '2026-08-06'
name: Alleviant Medical
nav: Providers
network: true
overview: 'Alleviant Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Heart Failure.


  Alleviant Medical''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/alleviant-medical/alleviant-medical-2026-08-07T161223.png
security:
- kind: domain-security
  name: Alleviant Medical Domain Security
  slug: alleviant-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alleviant-medical
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Heart Failure
- Interventional Cardiology
- Clinical Trials
- Medical Technology
- Life Sciences
- Austin
- Texas
website: https://alleviantmedical.com
---
