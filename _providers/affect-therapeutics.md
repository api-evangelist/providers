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
- group: company
  title: ''
  type: Website
  url: https://www.affect.com/
- group: company
  title: ''
  type: Blog
  url: https://www.affect.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.affecttherapeutics.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.affect.com/members/onboarding
- group: commercial
  title: ''
  type: Pricing
  url: https://www.affect.com/insurance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.affect.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.affect.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/affect-therapeutics
- group: auth
  title: ''
  type: Compliance
  url: https://www.affect.com/data-handling/
- group: design
  href: https://artifacts.apis.io/affect-therapeutics/conformance/affect-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affect-therapeutics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/affect-therapeutics/llms/affect-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affect-therapeutics-llms.txt
- group: auth
  href: https://artifacts.apis.io/affect-therapeutics/security/affect-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affect-therapeutics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/affect-therapeutics/terms/affect-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/affect-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/affect-therapeutics/privacy/affect-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/affect-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/affect-therapeutics/compliance/affect-therapeutics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/affect-therapeutics-compliance.yml
- group: other
  href: https://artifacts.apis.io/affect-therapeutics/eligibility/affect-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/affect-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/affect-therapeutics/data-license/affect-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/affect-therapeutics-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Affect ships only an end-user patient app (iOS/Android) — its one API host, api.affect.com, is a private Django backend on Aptible whose root serves an HTML "Login Required" page with meta robots=noindex, and every contract path there (/openapi.json, /swagger.json, /graphql, /docs, /.well-known/*) returns a real 404 confirmed against a control path; there is no developer portal, no partner API, and the company's five public GitHub repos are all forks of third-party projects.
  evidence:
  - status: 200
    url: https://api.affect.com/
  - status: 404
    url: https://api.affect.com/openapi.json
  - status: 404
    url: https://api.affect.com/graphql
  - status: 404
    url: https://www.affect.com/developers
  - status: 404
    url: https://www.affect.com/.well-known/security.txt
  - status: 200
    url: https://www.affect.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Affect Therapeutics (operating as "Affect") is a US digital health company founded in 2020 that delivers app-based outpatient and intensive outpatient treatment for substance use and mental health disorders. Care is delivered entirely through a mobile application on iOS and Android and combines contingency management, cognitive behavioral therapy, medication-assisted treatment, psychiatry, peer support and care coordination. The program treats alcohol, opioid, methamphetamine, cocaine, cannabis and prescription stimulant use disorders alongside anxiety, depression, OCD, PTSD, bipolar disorder and postpartum depression, and is offered to Medicaid and commercial insurance members across multiple US states. Affect is CARF-accredited and operates as a HIPAA-covered telehealth provider. It publishes no public developer program, API documentation, or machine-readable specification; its software is delivered exclusively as an end-user patient application.
image: https://www.affect.com/wp-content/uploads/2024/05/cropped-Affect-logomark-400-px.png
layout: provider
modified: '2026-08-06'
name: Affect Therapeutics
nav: Providers
network: true
overview: 'Affect Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Telehealth, and Mental Health.


  Affect Therapeutics'' developer surface includes engineering blog, support, signup flow, pricing, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 19.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.9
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affect-therapeutics/affect-therapeutics-2026-08-07T161025.png
security:
- kind: domain-security
  name: Affect Therapeutics Domain Security
  slug: affect-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: affect-therapeutics
tags:
- Company
- Healthcare
- Digital Health
- Telehealth
- Mental Health
- Behavioral Health
- Substance Use Disorder
- Addiction Treatment
- Medicaid
website: https://www.affect.com/
---
