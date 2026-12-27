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
- description: 'The REST API behind the NeuroFlow Live web and mobile applications, served same-origin from https://neuroflowlive.com/api/ (server: gunicorn, versioned /api/v2/ routes). A Swagger document is publishe'
  name: NeuroFlow Live API
  slug: neuroflow-live-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/neuroflow/security/neuroflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuroflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neuroflow.com/
- group: company
  title: ''
  type: Blog
  url: https://www.neuroflow.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://neuroflow.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://neuroflowlive.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neuroflow.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neuroflow.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neuroflowlive.com/
- group: design
  href: https://artifacts.apis.io/neuroflow/lifecycle/neuroflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neuroflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neuroflow/conformance/neuroflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuroflow-conformance.yml
- group: auth
  href: https://artifacts.apis.io/neuroflow/conformance/neuroflow-conformance.yml
  title: ''
  type: Compliance
  url: conformance/neuroflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuroflow/llms/neuroflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuroflow-llms.txt
- group: commercial
  href: https://artifacts.apis.io/neuroflow/terms/neuroflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neuroflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neuroflow/privacy/neuroflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neuroflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neuroflow/eligibility/neuroflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neuroflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/neuroflow/ai-preferences/neuroflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/neuroflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/neuroflow/data-license/neuroflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neuroflow-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: 'NeuroFlow''s application backend does publish a Swagger document at /api/swagger.json, but it answers anonymous callers with HTTP 401 {"message": "Please log in to continue", "code": 0} on production, sandbox, QA, staging and dev alike, and there is no public developer portal anywhere to read it from.'
  evidence:
  - status: 401
    url: https://neuroflowlive.com/api/swagger.json
  - status: 401
    url: https://sandbox.neuroflow.io/api/swagger.json
  - status: 200
    url: https://neuroflowlive.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-04'
description: 'NeuroFlow is a Philadelphia-based behavioral health technology company that gives payers, health systems, provider groups and federal agencies the infrastructure to identify and manage behavioral health risk at scale. Its IntegrateBH platform pairs patient-facing mobile and web applications with measurement-based care and screening workflows, clinical dashboards, care-coordination tooling and population-level behavioral health analytics. The platform reaches customers through EHR and partner integrations — including Epic (App Orchard / Epic Showroom) and the Xealth digital-health ecosystem — over a session-authenticated REST API served from neuroflowlive.com/api/. NeuroFlow publishes no public developer portal: a Swagger document exists at /api/swagger.json on every environment, but it returns HTTP 401 "Please log in to continue" to anonymous callers, so the contract is customer-only.'
image: https://neuroflowlive.com/static/img/onward-favicon.DQ5xHIN6.png
layout: provider
modified: '2026-08-04'
name: NeuroFlow
nav: Providers
network: true
overview: 'NeuroFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Behavioral Health, Healthcare, Mental Health, and Digital Health.


  NeuroFlow''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 18.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.26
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
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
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
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuroflow/neuroflow-2026-08-07T185022.png
security:
- kind: domain-security
  name: NeuroFlow Domain Security
  slug: neuroflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuroflow
tags:
- Company
- Behavioral Health
- Healthcare
- Mental Health
- Digital Health
- Care Coordination
- Health Analytics
- EHR Integration
website: https://www.neuroflow.com/
---
