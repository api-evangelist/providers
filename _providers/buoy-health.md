---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Auth0-backed OAuth 2.0 / OpenID Connect authorization server that issues the bearer tokens the Buoy Symptom Checker API requires. Publishes anonymous RFC 8414 authorization-server metadata and OIDC di
  name: Buoy Authorization Server
  slug: buoy-authorization-server
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Complaints API from Buoy Health — 2 operation(s) for complaints.
  name: Buoy Health Complaints API
  slug: buoy-health-complaints-api
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Intents API from Buoy Health — 2 operation(s) for intents.
  name: Buoy Health Intents API
  slug: buoy-health-intents-api
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Interviews API from Buoy Health — 2 operation(s) for interviews.
  name: Buoy Health Interviews API
  slug: buoy-health-interviews-api
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Queries API from Buoy Health — 1 operation(s) for queries.
  name: Buoy Health Queries API
  slug: buoy-health-queries-api
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Questions API from Buoy Health — 3 operation(s) for questions.
  name: Buoy Health Questions API
  slug: buoy-health-questions-api
- baseURL: https://api.buoyhealth.com/symptom-checker/v2
  baseurl_source: declared
  description: The Results API from Buoy Health — 1 operation(s) for results.
  name: Buoy Health Results API
  slug: buoy-health-results-api
artifact_total: 21
collections:
- collection_type: open
  name: Buoy Symptom Checker Complaints API
  slug: open-buoy-health-complaints-api
- collection_type: open
  name: Buoy Symptom Checker Intents API
  slug: open-buoy-health-intents-api
- collection_type: open
  name: Buoy Symptom Checker Interviews API
  slug: open-buoy-health-interviews-api
- collection_type: open
  name: Buoy Symptom Checker Queries API
  slug: open-buoy-health-queries-api
- collection_type: open
  name: Buoy Symptom Checker Questions API
  slug: open-buoy-health-questions-api
- collection_type: open
  name: Buoy Symptom Checker Results API
  slug: open-buoy-health-results-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.buoyhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.buoyhealth.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://buoyhealth.readme.io/reference/interviews_anonymous
- group: docs
  title: ''
  type: APIReference
  url: https://buoyhealth.readme.io/reference
- group: operate
  title: ''
  type: Support
  url: https://www.buoyhealth.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.buoyhealth.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buoyhealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buoyhealth.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/buoy-health-api/buoy-symptom-checker-api/overview
- group: docs
  href: https://artifacts.apis.io/buoy-health/openapi/_original/buoy-health-symptom-checker-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/buoy-health-symptom-checker-openapi.yml
- group: agent
  href: https://artifacts.apis.io/buoy-health/llms/buoy-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buoy-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/buoy-health/well-known/buoy-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buoy-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/buoy-health/authentication/buoy-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buoy-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/buoy-health/scopes/buoy-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buoy-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/buoy-health/conventions/buoy-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buoy-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/buoy-health/errors/buoy-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buoy-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buoy-health/data-model/buoy-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buoy-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/buoy-health/lifecycle/buoy-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buoy-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/buoy-health/conformance/buoy-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buoy-health-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.buoyhealth.com/security-and-privacy
- group: start
  href: https://artifacts.apis.io/buoy-health/sandbox/buoy-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/buoy-health-sandbox.yml
- group: build
  href: https://artifacts.apis.io/buoy-health/packages/buoy-health-packages.yml
  title: ''
  type: Packages
  url: packages/buoy-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/buoy-health/mcp/buoy-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/buoy-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buoy-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.buoyhealth.com/security-and-privacy
- group: auth
  href: https://artifacts.apis.io/buoy-health/security/buoy-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buoy-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buoy-health/security/buoy-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buoy-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/buoy-health/overlays/buoy-health-symptom-checker-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buoy-health-symptom-checker-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/buoy-health/terms/buoy-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buoy-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buoy-health/privacy/buoy-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buoy-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buoy-health/compliance/buoy-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/buoy-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/buoy-health/eligibility/buoy-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buoy-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buoy-health/ai-preferences/buoy-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buoy-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buoy-health/data-license/buoy-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buoy-health-data-license.yml
created: '2026-08-08'
description: Buoy Health is a Boston-based digital health company whose clinically-trained AI symptom checker and triage engine is offered to health systems, payers and employers as an embeddable API. The Buoy Symptom Checker API v2.0 exposes a conversational triage interview as REST resources — interviews, complaints, queries, intents, questions and results — so an integrator can create a de-identified anonymous interview from basic demographics, accept a chief complaint, walk an adaptively generated question sequence, and read back a differential diagnosis with a recommended level of care and customizable care-handoff destinations. The API is OAuth 2.0 protected against an Auth0-backed authorization server with separate sandbox and production environments, is documented on ReadMe with a published OpenAPI 3.0.1 definition and an llms.txt, and Buoy is HITRUST CSF certified.
image: https://www.buoyhealth.com/cms/images/buoy_logo.svg
layout: provider
modified: '2026-08-08'
name: Buoy Health
nav: Providers
network: true
overview: 'Buoy Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Complaints API, Intents API, Interviews API, and 4 more. Tagged areas include Symptom Checker, Medical Triage, Digital Health, Healthcare, and Clinical AI.


  The Buoy Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Buoy Health''s developer surface includes documentation, API reference, support, engineering blog, authentication, sandbox, and 28 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Buoy Health API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 4
  slug: buoy-health-rules
scopes:
- name: Buoy Health Scopes
  scope_count: 14
  slug: buoy-health-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.47
      facet: regulatory
      mean: 12.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buoy-health/buoy-health-2026-08-17T080742.png
security:
- kind: authentication
  name: Buoy Health Authentication
  slug: buoy-health-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Buoy Health Domain Security
  slug: buoy-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Buoy Health Vulnerability Disclosure
  slug: buoy-health-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Capture care-navigation intent
  slug: buoy-health-capture-care-intent
  url: https://artifacts.apis.io/buoy-health/skills/buoy-health-capture-care-intent.md
- name: Explain why Buoy asked a question
  slug: buoy-health-explain-triage-reasoning
  url: https://artifacts.apis.io/buoy-health/skills/buoy-health-explain-triage-reasoning.md
- name: Run a Buoy triage interview end to end
  slug: buoy-health-run-triage-interview
  url: https://artifacts.apis.io/buoy-health/skills/buoy-health-run-triage-interview.md
slug: buoy-health
tags:
- Symptom Checker
- Medical Triage
- Digital Health
- Healthcare
- Clinical AI
- Care Navigation
- Patient Engagement
- Diagnosis
- Telehealth
- OAuth
- Authentication
website: https://www.buoyhealth.com/
---
