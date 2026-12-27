---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The GeniusAPI Suite is Claim Genius''s REST integration layer over its AI vehicle-inspection products. Documented flow: generate a JWT via /api/auth/token using an API ID and secret, upload JPG/PNG/MP4'
  name: Claim Genius GeniusAPI Suite
  slug: geniusapi-suite
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://claimgenius.com/
- group: operate
  title: ''
  type: Support
  url: https://claimgenius.com/contact
- group: company
  title: ''
  type: Blog
  url: https://claimgenius.com/claim-genius-blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://claimgenius.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://claimgenius.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://claimgenius.com/geniusapi
- group: auth
  href: https://artifacts.apis.io/claim-genius/authentication/claim-genius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/claim-genius-authentication.yml
- group: design
  href: https://artifacts.apis.io/claim-genius/conventions/claim-genius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/claim-genius-conventions.yml
- group: design
  href: https://artifacts.apis.io/claim-genius/lifecycle/claim-genius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/claim-genius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/claim-genius/conformance/claim-genius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/claim-genius-conformance.yml
- group: build
  href: https://artifacts.apis.io/claim-genius/packages/claim-genius-packages.yml
  title: ''
  type: Packages
  url: packages/claim-genius-packages.yml
- group: agent
  href: https://artifacts.apis.io/claim-genius/well-known/claim-genius-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/claim-genius-well-known.yml
- group: agent
  href: https://artifacts.apis.io/claim-genius/llms/claim-genius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/claim-genius-llms.txt
- group: auth
  href: https://artifacts.apis.io/claim-genius/security/claim-genius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claim-genius-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/claim-genius/terms/claim-genius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/claim-genius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/claim-genius/privacy/claim-genius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/claim-genius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/claim-genius/compliance/claim-genius-compliance.yml
  title: ''
  type: Attestations
  url: compliance/claim-genius-compliance.yml
- group: other
  href: https://artifacts.apis.io/claim-genius/eligibility/claim-genius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/claim-genius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/claim-genius/ai-preferences/claim-genius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/claim-genius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/claim-genius/data-license/claim-genius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/claim-genius-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: The GeniusAPI page names real endpoints (/api/auth/token, /api/file/upload, /api/pipelines/{pipelineName}, /api/pipeline/requests/{requestId}) and advertises an OpenAPI 3.0 spec, but the only route to the reference is "Contact us at contactus@claimgenius.com to request developer access and documentation" — and the developer hub Claim Genius has actually provisioned, claimgenius.readme.io, answers HTTP 401 with a password form (a non-existent ReadMe subdomain returns 404, so the hub is real and deliberately closed).
  evidence:
  - status: 401
    url: https://claimgenius.readme.io/
  - status: 200
    url: https://claimgenius.com/geniusapi
  - status: 404
    url: https://api.claimgenius.com/openapi.json
  - status: 404
    url: https://api.claimgenius.com/swagger.json
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: Claim Genius is an AI vehicle-inspection and automated damage-assessment company serving auto insurance claims, underwriting, dealerships, salvage, lease and rental, fleet and collision repair. Its GeniusINSPECT engine converts vehicle photos and video into structured, decision-ready data — per-part damage classification (scratch, dent, tear, glass, wheel), repair-versus-replace decisions, labor and paint hours, OEM part pricing, repairability status and total-loss probability. The capabilities are packaged as products (GeniusINSPECT for Claims, GeniusINSPECT for Underwriting, GeniusPrepost, GeniusOPS) and exposed to integrators through the GeniusAPI Suite, a JWT-authenticated REST API with asynchronous pipeline processing. The company has operated across the US, EU and Asia since 2018.
image: https://claimgenius.com/assets/logo/CG-AI-logo-trans-512.png
layout: provider
modified: '2026-08-09'
name: Claim Genius
nav: Providers
network: true
overview: 'Claim Genius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurance Claims, Insurance Underwriting, Artificial Intelligence, and Computer Vision.


  Claim Genius'' developer surface includes support, engineering blog, authentication, and 17 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/claim-genius/claim-genius-2026-09-02T145054.png
security:
- kind: authentication
  name: Claim Genius Authentication
  slug: claim-genius-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Claim Genius Domain Security
  slug: claim-genius-domain-security
  summary_line: TLSv1.3 · DMARC
slug: claim-genius
tags:
- Insurance
- Insurance Claims
- Insurance Underwriting
- Artificial Intelligence
- Computer Vision
- Vehicle Inspection
- Automotive
- Claims Automation
- Damage Assessment
- Insurtech
website: https://claimgenius.com/
---
