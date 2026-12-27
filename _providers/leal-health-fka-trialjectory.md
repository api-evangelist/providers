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
- description: 'Private platform API host backing the Leal Health patient-matching web application and the Patient Match Optimizer dashboard. Verified live on 2026-07-19: the root path returns HTTP 200 with a {"succe'
  name: Leal Health Platform API
  slug: leal-health-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/security/leal-health-fka-trialjectory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leal-health-fka-trialjectory-domain-security.yml
- group: design
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/conformance/leal-health-fka-trialjectory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leal-health-fka-trialjectory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/llms/leal-health-fka-trialjectory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leal-health-fka-trialjectory-llms.txt
- group: company
  title: ''
  type: Website
  url: https://leal.health/
- group: company
  title: ''
  type: About
  url: https://www.leal.health/about
- group: start
  title: ''
  type: SignUp
  url: https://webapp.leal.health/search
- group: operate
  title: ''
  type: Support
  url: mailto:support@leal.health
- group: operate
  title: ''
  type: FAQ
  url: https://www.leal.health/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leal.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leal.health/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trialjectory
- group: company
  title: ''
  type: Press
  url: https://www.leal.health/publications-and-articles
- group: company
  title: ''
  type: Careers
  url: https://www.leal.health/careers-jobs
- group: commercial
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/terms/leal-health-fka-trialjectory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leal-health-fka-trialjectory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/privacy/leal-health-fka-trialjectory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leal-health-fka-trialjectory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/eligibility/leal-health-fka-trialjectory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leal-health-fka-trialjectory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/ai-preferences/leal-health-fka-trialjectory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leal-health-fka-trialjectory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leal-health-fka-trialjectory/data-license/leal-health-fka-trialjectory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leal-health-fka-trialjectory-data-license.yml
created: '2026-07-17'
description: 'Leal Health (formerly TrialJectory) is an AI-powered, patient-first decision-support platform that matches cancer patients to advanced treatments and clinical trials. Its patented natural language processing engine reads inclusion/exclusion eligibility criteria and connects to ClinicalTrials.gov so patients, caregivers, and oncologists can self-screen against every recruiting oncology trial in roughly two minutes. For pharma, biotech, and CRO customers, the Patient Match Optimizer SaaS dashboard delivers de-identified, aggregate real-time datasets on patient barriers, motivators, geography, and competitive landscape to shorten enrollment timelines and improve minority representation in trials. The company was founded as TrialJectory by Tzvia Bader (CEO), Avital Gaziel, Guy Gildor, and Noam Geva, later rebranded to Leal Health, and lists a Clifton, New Jersey mailing address. Leal Health operates no public developer program: a live platform API host exists at api.leal.health,
  but every path behind the root returns HTTP 401 and no OpenAPI, SDK, or developer documentation is published.'
image: https://leal.health/images/logo.svg
layout: provider
modified: '2026-07-19'
name: Leal Health (fka TrialJectory)
nav: Providers
network: true
overview: 'Leal Health (fka TrialJectory) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Clinical Trials, and Patient Matching.


  Leal Health (fka TrialJectory)''s developer surface includes signup flow, support, FAQ, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leal-health-fka-trialjectory/leal-health-fka-trialjectory-2026-07-25T224729.png
security:
- kind: domain-security
  name: Leal Health (fka TrialJectory) Domain Security
  slug: leal-health-fka-trialjectory-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leal-health-fka-trialjectory
tags:
- Company
- Healthcare
- Oncology
- Clinical Trials
- Patient Matching
- Artificial Intelligence
- Life Sciences
- Pharmaceuticals
- Decision Support
website: https://leal.health/
---
