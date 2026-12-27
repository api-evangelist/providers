---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: HL7 Da Vinci Coverage Requirements Discovery (CRD) FHIR API that lets a provider system instantly verify whether prior authorization is required and confirm service coverage at the point of care. Docu
  name: Cohere Health Coverage Requirements Discovery (CRD) API
  slug: cohere-health-crd-api
- description: 'HL7 Da Vinci Documentation Templates and Rules (DTR) FHIR API that intelligently gathers and submits the documentation a prior authorization request requires, driven by digitized medical policy (FHIR '
  name: Cohere Health Documentation Templates and Rules (DTR) API
  slug: cohere-health-dtr-api
- description: HL7 Da Vinci Prior Authorization Support (PAS) FHIR API that submits an authorization request and returns the outcome, wrapping X12 278 utilization-management exchange in a FHIR interface for CMS-0057
  name: Cohere Health Prior Authorization Support (PAS) API
  slug: cohere-health-pas-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.coherehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.coherehealth.com/utilization-management/api-based
- group: start
  title: ''
  type: Login
  url: https://login.coherehealth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coherehealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cohere-health
- group: company
  title: ''
  type: Blog
  url: https://www.coherehealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.coherehealth.com/connect
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.coherehealth.com/cohere-health-learning-center/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coherehealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coherehealth.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://next.coherehealth.com/organization_onboarding
- group: auth
  title: ''
  type: Compliance
  url: https://www.coherehealth.com/news/cohere-health-earns-hitrust-r2-certification
- group: auth
  href: https://artifacts.apis.io/cohere-health/authentication/cohere-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cohere-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cohere-health/scopes/cohere-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cohere-health-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cohere-health/well-known/cohere-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cohere-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/cohere-health/conformance/cohere-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cohere-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cohere-health/security/cohere-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cohere-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cohere-health/llms/cohere-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cohere-health-llms.txt
- group: design
  href: https://artifacts.apis.io/cohere-health/vocabulary/cohere-health-glossary.yml
  title: Cohere Health Glossary
  type: Vocabulary
  url: vocabulary/cohere-health-glossary.yml
- group: build
  href: https://artifacts.apis.io/cohere-health/packages/cohere-health-packages.yml
  title: ''
  type: Packages
  url: packages/cohere-health-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cohere-health/plans/cohere-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cohere-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cohere-health/rate-limits/cohere-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cohere-health-rate-limits.yml
- group: other
  title: ''
  type: Glossary
  url: https://www.coherehealth.com/glossary
- group: company
  title: ''
  type: Press
  url: https://www.coherehealth.com/press
- group: commercial
  href: https://artifacts.apis.io/cohere-health/terms/cohere-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cohere-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cohere-health/privacy/cohere-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cohere-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cohere-health/compliance/cohere-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cohere-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/cohere-health/eligibility/cohere-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cohere-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cohere-health/ai-preferences/cohere-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cohere-health-ai-preferences.yml
coverage:
  checked: '2026-08-14'
  detail: The Cohere Connect™ platform API host discovered in the provider-portal bundle, core-platform.coherehealth.com, answers every anonymous request — including the CDS Hooks discovery endpoint /cds-services and /fhir/metadata, which their specs expect to be public — with a JSON 403 "Not Authorized", and the CRD/DTR/PAS FHIR reference is provisioned per health-plan tenant with no public developer portal anywhere in the 521-URL sitemap.
  evidence:
  - status: 403
    url: https://core-platform.coherehealth.com/cds-services
  - status: 403
    url: https://core-platform.coherehealth.com/fhir/metadata
  - status: 403
    url: https://core-platform.coherehealth.com/openapi.json
  - status: 404
    url: https://www.coherehealth.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-07-24'
description: Cohere Health is a United States clinical-intelligence and utilization-management company that digitizes prior authorization for health plans. Its Unify platform applies clinical AI and evidence-based policy to streamline authorization intake, review, and decisioning, and its API suite implements the HL7 Da Vinci Burden Reduction guides — Coverage Requirements Discovery (CRD), Documentation Templates and Rules (DTR), and Prior Authorization Support (PAS) — to help payers meet the CMS Interoperability and Prior Authorization Final Rule (CMS-0057-F). The FHIR R4 APIs support SMART on FHIR applications and are sold to and embedded with health plans rather than offered through a self-serve public developer portal; the documented product surface is real but the API endpoints are partner/health-plan gated. The API-based offering is branded Cohere Connect™ and sits alongside the Cohere Unify platform (utilization management, payment integrity, appeals, care management, claims operations
  and quality), with in-workflow submission via Epic's Payer Platform. The company reports more than 15 million authorizations processed through the APIs and over 4,000 digitized policies.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-14'
name: Cohere Health
nav: Providers
network: true
overview: 'Cohere Health is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, Prior Authorization, Utilization Management, and Payers.


  Cohere Health''s developer surface includes documentation, engineering blog, support, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Cohere Health Plans Pricing
  plan_count: 0
  slug: cohere-health-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Cohere Health Rate Limits
  slug: cohere-health-rate-limits
scopes:
- name: Cohere Health Scopes
  scope_count: 7
  slug: cohere-health-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 12.1
      score: 32.2
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 5.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 33.3
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cohere-health/cohere-health-2026-07-25T210019.png
security:
- kind: authentication
  name: Cohere Health Authentication
  slug: cohere-health-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cohere Health Domain Security
  slug: cohere-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cohere-health
tags:
- Healthcare
- United States
- Prior Authorization
- Utilization Management
- Payers
- FHIR
- HL7
- Da Vinci
- SMART on FHIR
- Interoperability
website: https://www.coherehealth.com/
---
