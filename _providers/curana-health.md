---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Standards-based FHIR R4 (4.0.1) Patient Access API published for CMS-9115-F / ONC 21st Century Cures Act compliance. Lets Medicare Advantage members authorize third-party applications via OAuth 2.0 to
  name: Curana Health Interoperability API
  slug: curana-health-interoperability-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://curanahealth.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://curanahealth.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://curanahealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://curanahealth.com/interoperability-api/
- group: docs
  title: ''
  type: Documentation
  url: https://curanahealth.com/interoperability-api/
- group: docs
  title: ''
  type: APIReference
  url: https://curanahealth.com/wp-content/uploads/2026/04/3rd_PARTY_CMS_APIS_v2.2.pdf
- group: start
  title: ''
  type: SignUp
  url: https://curanahealth.com/patient-api-access-form/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curanahealtstg.wpenginepowered.com/wp-content/uploads/CuranaCMSAPI-Terms-of-Service-Clean-and-Final.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curanahealth.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://curanahealth.com/interoperability-api/
- group: auth
  href: https://artifacts.apis.io/curana-health/authentication/curana-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curana-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curana-health/scopes/curana-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/curana-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/curana-health/conventions/curana-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curana-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/curana-health/conformance/curana-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curana-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/curana-health/errors/curana-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curana-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curana-health/lifecycle/curana-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curana-health-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://curanahealth.com/wp-content/uploads/2025/11/CuranaCMSAPI-Release-Policy-Clean-and-Final.pdf
- group: operate
  href: https://artifacts.apis.io/curana-health/changelog/curana-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/curana-health-changelog.yml
- group: start
  href: https://artifacts.apis.io/curana-health/sandbox/curana-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/curana-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/curana-health/data-model/curana-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curana-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/curana-health/mcp/curana-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/curana-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/curana-health/llms/curana-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curana-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/curana-health/well-known/curana-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curana-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/curana-health/security/curana-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curana-health-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/curana-health/deprecation/curana-health-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/curana-health-deprecation-policy.yml
created: '2026-07-17'
description: Curana Health is a value-based senior-living healthcare company delivering on-site primary care, behavioral health, palliative care, integrated care management, and chronic-condition management to 250,000+ residents across 2,000+ senior living and skilled-nursing communities in more than 30 states, supported by 1,400+ providers, a national medical group, Accountable Care Organizations (ACOs), and Medicare Advantage Special Needs Plans. In support of the CMS Interoperability and Patient Access final rule (CMS-9115-F) and the ONC 21st Century Cures Act final rule (45 CFR 170.213 / 170.215), Curana Health publishes a standards-based FHIR R4 Interoperability (Patient Access) API at fhir.curanahealth.com that lets Medicare Advantage members authorize third-party apps to access their claims, encounter, and clinical data using OAuth 2.0, alongside a public provider-directory surface.
image: https://curanahealth.com/wp-content/uploads/2025/04/Curana-Health-Logo-Full-Color-1000px-300x84.webp
layout: provider
modified: '2026-10-06'
name: Curana Health
nav: Providers
network: true
overview: 'Curana Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, FHIR, and Interoperability.


  Curana Health''s developer surface includes engineering blog, documentation, API reference, signup flow, authentication, changelog, sandbox, and 18 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 12.1
      score: 30.1
      weight: 0.15
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 30.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curana-health/curana-health-2026-07-25T210929.png
security:
- kind: authentication
  name: Curana Health Authentication
  slug: curana-health-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Curana Health Domain Security
  slug: curana-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: curana-health
tags:
- Company
- Digital Health
- Healthcare
- FHIR
- Interoperability
- Medicare Advantage
- Senior Living
- Patient Access
- Value-Based Care
- CMS-9115-F
website: https://curanahealth.com
---
