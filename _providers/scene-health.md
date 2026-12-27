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
  href: https://artifacts.apis.io/scene-health/security/scene-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scene-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scene.health/
- group: company
  title: ''
  type: Blog
  url: https://www.scene.health/resources-category/blog
- group: operate
  title: ''
  type: Support
  url: https://www.scene.health/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.scene.health/enroll/partner-name
- group: start
  title: ''
  type: Login
  url: https://app.emocha.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scene.health/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scene.health/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emochamobilehealth
- group: auth
  title: ''
  type: Compliance
  url: https://www.scene.health/resources/our-ongoing-commitment-to-data-security-scene-health-renews-its-soc-2-audit
- group: agent
  href: https://artifacts.apis.io/scene-health/llms/scene-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scene-health-llms.txt
- group: design
  href: https://artifacts.apis.io/scene-health/conformance/scene-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scene-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/scene-health/terms/scene-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scene-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scene-health/privacy/scene-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scene-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scene-health/compliance/scene-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scene-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/scene-health/eligibility/scene-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scene-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scene-health/ai-preferences/scene-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scene-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scene-health/data-license/scene-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scene-health-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 'Scene Health sells a staffed medication-adherence service, not a platform: the only software surface is the member and care-team login at app.emocha.com, a React SPA whose catch-all answers 200 with the same 999-byte shell for /openapi.json and every /.well-known/ path, and api./developer./docs.scene.health do not resolve at all.'
  evidence:
  - status: 200
    url: https://www.scene.health/llms.txt
  - status: 404
    url: https://www.scene.health/openapi.json
  - status: 404
    url: https://www.scene.health/.well-known/agent-card.json
  - status: 200
    url: https://app.emocha.com/zzz-nope-12345
  - status: 202
    url: https://emocha.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Scene Health (formerly emocha Mobile Health, founded 2008 out of Johns Hopkins and rebranded in 2022) is a Maryland-based digital health company tackling medication nonadherence. Its MedEngagement platform pairs a patient mobile app with a human care team of pharmacists, nurses and health coaches: members record daily video check-ins of themselves taking their medication — a scaled, asynchronous form of Directly Observed Therapy — and the care team reviews each dose, captures side effects and symptoms, and works barriers such as cost, transportation and social determinants of health. Scene sells to health plans and Medicaid MCOs, health systems, public health departments, employers, and research and clinical-trial organizations, with programs covering hypertension, diabetes, asthma, tuberculosis, HIV, hepatitis C, sickle cell disease, opioid use disorder and transplant care. The company raised a $17.7M Series B in March 2023 led by ABS Capital Partners. Scene operates as a
  HIPAA Business Associate and maintains a SOC 2 Type 2 attestation audited by A-LIGN across all five trust services criteria. It publishes no public developer program, API documentation or machine-readable API contract; its software surface is the member and care-team application at app.emocha.com.'
image: https://cdn.prod.website-files.com/6321d0ab8673ec82ca5ddfae/6333f381f9d1e91ba135da2a_Open_Graph_image_v1.jpg
layout: provider
modified: '2026-08-05'
name: Scene Health
nav: Providers
network: true
overview: 'Scene Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Medication Adherence.


  Scene Health''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 20.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scene-health/scene-health-2026-09-02T154517.png
security:
- kind: domain-security
  name: Scene Health Domain Security
  slug: scene-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scene-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Medication Adherence
- Patient Engagement
- Telehealth
- Medicaid
- Public Health
- Clinical Trials
website: https://www.scene.health/
---
