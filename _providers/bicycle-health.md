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
  href: https://artifacts.apis.io/bicycle-health/security/bicycle-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bicycle-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bicyclehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bicyclehealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bicyclehealth.com/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bicyclehealth.com/insurance-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.bicyclehealth.com/we-are-here-to-help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bicyclehealth.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bicyclehealth.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bicycle-Health
- group: agent
  href: https://artifacts.apis.io/bicycle-health/llms/bicycle-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bicycle-health-llms.txt
- group: design
  href: https://artifacts.apis.io/bicycle-health/conformance/bicycle-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bicycle-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bicycle-health/conformance/bicycle-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bicycle-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bicycle-health/terms/bicycle-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bicycle-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bicycle-health/privacy/bicycle-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bicycle-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bicycle-health/eligibility/bicycle-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bicycle-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bicycle-health/ai-preferences/bicycle-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bicycle-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bicycle-health/data-license/bicycle-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bicycle-health-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: Bicycle Health is a virtual OUD clinic, not a software vendor — its patient app is served by a private Express backend at api.bicyclehealth.com (GET / returns "Cannot GET /", GET /health returns 204) that publishes no spec, no docs host, and no developer program of any kind; the only machine-readable thing it ships is a patient-facing llms.txt for AI answer engines.
  evidence:
  - status: 204
    url: https://api.bicyclehealth.com/health
  - status: 404
    url: https://api.bicyclehealth.com/openapi.json
  - status: 0
    url: https://developers.bicyclehealth.com/
  - status: 404
    url: https://www.bicyclehealth.com/developers
  - status: 404
    url: https://www.bicyclehealth.com/.well-known/agent-card.json
  - status: 200
    url: https://www.bicyclehealth.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-07'
description: 'Bicycle Health is a US telehealth provider of Medication for Addiction Treatment (MAT) for opioid use disorder (OUD), founded in 2017 by Ankit Gupta in Redwood City, California and delivering virtual care since 2020. Care is delivered entirely by secure video visit — intake, provider visits, treatment planning and ongoing support — with prescriptions sent electronically to a pharmacy near the patient. Medications offered include buprenorphine/naloxone (Suboxone), monthly injectable buprenorphine (Sublocade), weekly or monthly injectable buprenorphine (Brixadi) and monthly injectable naltrexone (Vivitrol), and the company also treats kratom and 7-hydroxymitragynine (7-OH) dependence. Bicycle Health accepts most major insurers including Medicaid (in most states it operates in), Medicare and TRICARE, states it has helped over 55,000 patients across 25+ US states, and was named a TIME100 Most Influential Company in 2022 and a Fast Company Most Innovative Company in 2024. It is
  a clinical care organization rather than a software vendor: it ships a patient web and mobile application backed by a private API host, but publishes no public developer program, API documentation, SDK or machine-readable contract.'
image: https://cdn.prod.website-files.com/61f7c8145fe6f608faa84b36/624155b2363584ddcd78b1a5_opengraph.png
layout: provider
modified: '2026-08-07'
name: Bicycle Health
nav: Providers
network: true
overview: 'Bicycle Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Digital Health.


  Bicycle Health''s developer surface includes engineering blog, support, pricing, signup flow, and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bicycle-health/bicycle-health-2026-08-07T162414.png
security:
- kind: domain-security
  name: Bicycle Health Domain Security
  slug: bicycle-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bicycle-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Digital Health
- Behavioral Health
- Addiction Treatment
- Opioid Use Disorder
- Medication for Addiction Treatment
- Virtual Care
website: https://www.bicyclehealth.com/
---
