---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.suzanne3d.com
  baseurl_source: declared
  description: Submit text-to-3D and photo-to-3D jobs
  name: Suzanne Generations API
  phrasing_intents:
  - id: createTextTo3dGeneration
    intent: Generate a textured 3D mesh from a text prompt
    question: How do I turn a text description into a textured 3D mesh?
  - id: createPhotoTo3dGeneration
    intent: Generate a textured 3D mesh from photos
    question: Can I turn a photo into a textured 3D model?
  phrasing_ops: 2
  slug: suzanne3d-generations-api
- baseURL: https://api.suzanne3d.com
  baseurl_source: declared
  description: Poll and cancel jobs
  name: Suzanne Jobs API
  phrasing_intents:
  - id: getJob
    intent: Check a 3D job's status
    question: Has my textured 3D mesh finished processing?
  - id: cancelJob
    intent: Cancel a 3D job
    question: Can I cancel a 3D job that is still queued or running?
  phrasing_ops: 2
  slug: suzanne3d-jobs-api
- baseURL: https://api.suzanne3d.com
  baseurl_source: declared
  description: Download finished meshes
  name: Suzanne Models API
  phrasing_intents:
  - id: downloadModel
    intent: Download a generated 3D model
    question: How do I download the textured mesh from a finished Suzanne job?
  phrasing_ops: 1
  slug: suzanne3d-models-api
- baseURL: https://api.suzanne3d.com
  baseurl_source: declared
  description: Presigned image uploads
  name: Suzanne Uploads API
  phrasing_intents:
  - id: createUpload
    intent: Get a presigned URL to upload an image
    question: How do I upload a JPEG or PNG so Suzanne can turn it into a 3D mesh?
  phrasing_ops: 1
  slug: suzanne3d-uploads-api
artifact_total: 21
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.suzanne3d.com/terms
- group: operate
  href: https://artifacts.apis.io/suzanne3d/rate-limits/suzanne3d-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/suzanne3d-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/suzanne3d/plans/suzanne3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suzanne3d-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/rules/suzanne3d-rules.yml
  title: ''
  type: Spectral
  url: rules/suzanne3d-rules.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/json-ld/suzanne3d-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suzanne3d-context.jsonld
- group: design
  href: https://artifacts.apis.io/suzanne3d/vocabulary/suzanne3d-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suzanne3d-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/suzanne3d/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/data-model/suzanne3d-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suzanne3d-data-model.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/conventions/suzanne3d-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/suzanne3d-conventions.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/conventions/suzanne3d-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suzanne3d-conventions.yml
- group: start
  href: https://artifacts.apis.io/suzanne3d/sandbox/suzanne3d-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/suzanne3d-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.suzanne3d.com/contact
- group: auth
  href: https://artifacts.apis.io/suzanne3d/security/suzanne3d-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suzanne3d-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/suzanne3d/authentication/suzanne3d-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suzanne3d-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.suzanne3d.com/status
- group: design
  href: https://artifacts.apis.io/suzanne3d/lifecycle/suzanne3d-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/suzanne3d-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/errors/suzanne3d-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/suzanne3d-error-codes.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/errors/suzanne3d-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suzanne3d-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suzanne3d/conformance/suzanne3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suzanne3d-conformance.yml
- group: other
  href: https://artifacts.apis.io/suzanne3d/overlays/suzanne3d-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/suzanne3d-openapi-generated-overlay.yaml
- group: other
  href: https://artifacts.apis.io/suzanne3d/hosts/suzanne3d-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suzanne3d-hosts.yml
- group: other
  href: https://artifacts.apis.io/suzanne3d/vendors/suzanne3d-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suzanne3d-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://suzanne3d.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.suzanne3d.com/
- group: docs
  title: ''
  type: Documentation
  url: https://console.suzanne3d.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://console.suzanne3d.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://console.suzanne3d.com/documentation/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://console.suzanne3d.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://console.suzanne3d.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.suzanne3d.com/blog
- group: learn
  title: ''
  type: Tutorials
  url: https://www.suzanne3d.com/guides
- group: operate
  title: ''
  type: Support
  url: https://www.suzanne3d.com/contact
- group: company
  title: ''
  type: About
  url: https://www.suzanne3d.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suzanne3d.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suzanne3d.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trysuzanne
- group: auth
  href: https://artifacts.apis.io/suzanne3d/security/suzanne3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suzanne3d-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/suzanne3d/terms/suzanne3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suzanne3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suzanne3d/privacy/suzanne3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suzanne3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suzanne3d/eligibility/suzanne3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suzanne3d-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/suzanne3d/data-license/suzanne3d-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suzanne3d-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://suzanne3d.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: 'Suzanne (Suzanne 3D Inc., San Francisco) is an AI industrial-design platform that turns text prompts, photos and sketches into manufacturable 3D designs with physics and manufacturing intelligence built in. The Suzanne API at api.suzanne3d.com is a B2B surface for 3D mesh generation: submit a text-to-3D or photo-to-3D job against named models (sculptor, atelier, capture) powered by its in-house Atelier2 engine, poll the job, and download GLB, OBJ, STL or FBX output.'
finops:
- has_sources: true
  method: derived
  name: Suzanne Finops
  primary_unit: subscription
  service_category: ''
  slug: suzanne3d-finops
  template: false
image: https://suzanne3d.com/favicon.png
json_schemas:
- name: CancelResult
  property_count: 3
  slug: suzanne3d-cancel-result
- name: JobAccepted
  property_count: 4
  slug: suzanne3d-job-accepted
- name: Job
  property_count: 8
  slug: suzanne3d-job
- name: PhotoTo3dRequest
  property_count: 5
  slug: suzanne3d-photo-to3d-request
- name: TextTo3dRequest
  property_count: 4
  slug: suzanne3d-text-to3d-request
- name: UploadCreated
  property_count: 3
  slug: suzanne3d-upload-created
jsonld:
- class_count: 8
  name: Suzanne3D Context
  property_count: 19
  slug: suzanne3d-context
layout: provider
modified: '2026-10-07'
name: Suzanne
nav: Providers
network: true
overview: 'Suzanne is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Generations API, Jobs API, Models API, and 1 more. Tagged areas include Company, 3D, 3D Models, Generative AI, and Industrial Design.


  The Suzanne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Suzanne''s developer surface includes pricing, sandbox, authentication, documentation, API reference, getting-started guide, signup flow, and 34 more developer resources.'
plans:
- name: Suzanne Plans Pricing
  plan_count: 3
  slug: suzanne3d-plans-pricing
- name: Suzanne Price Estimates
  plan_count: 0
  slug: suzanne3d-price-estimates
random_paper: 3
rate_limits:
- limit_count: 8
  name: Suzanne Rate Limits
  slug: suzanne3d-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Suzanne API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: suzanne3d-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.04
  coverage:
    artifact_dirs: 35
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 34.0
    developer_ergonomics: 57.6
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 42.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/suzanne3d/suzanne3d-2026-10-11T130510.png
security:
- kind: authentication
  name: Suzanne Authentication
  slug: suzanne3d-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Suzanne Domain Security
  slug: suzanne3d-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Suzanne Vulnerability Disclosure
  slug: suzanne3d-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: suzanne3d-generate-mesh-from-photos
  slug: suzanne3d-generate-mesh-from-photos
  url: https://artifacts.apis.io/suzanne3d/skills/suzanne3d-generate-mesh-from-photos.md
- name: suzanne3d-generate-mesh-from-text
  slug: suzanne3d-generate-mesh-from-text
  url: https://artifacts.apis.io/suzanne3d/skills/suzanne3d-generate-mesh-from-text.md
slug: suzanne3d
tags:
- Company
- 3D
- 3D Models
- Generative AI
- Industrial Design
- CAD
- Mesh Generation
- Text-to-3D
- Photo-to-3D
- Manufacturing
website: https://suzanne3d.com
---
