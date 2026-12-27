---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Google Cloud Vision Agentic Access
  operation_count: 38
  slug: google-cloud-vision-agentic-access
  summary_line: 38 operations · 26 acting
api_count: 5
apis:
- baseURL: https://vision.googleapis.com/v1
  baseurl_source: declared
  description: Analyze files such as PDFs for text and features
  name: Google Cloud Vision Files API
  phrasing_intents:
  - id: vision.files.annotate
    intent: Annotate images in a batch of files
    question: How do I detect and annotate images in a PDF or TIFF file in one request?
  - id: vision.files.asyncBatchAnnotate
    intent: Run async annotation on a batch of files
    question: How do I annotate many images across several PDFs asynchronously?
  phrasing_ops: 2
  slug: google-cloud-vision-files-api
- baseURL: https://vision.googleapis.com/v1
  baseurl_source: declared
  description: Analyze images for various features
  name: Google Cloud Vision Images API
  phrasing_intents:
  - id: vision.images.asyncBatchAnnotate
    intent: Annotate many images in the background
    question: How do I send a batch of images off for annotation and get results later?
  - id: vision.images.annotate
    intent: Annotate images synchronously
    question: Can I get image annotations back right away instead of later?
  phrasing_ops: 2
  slug: google-cloud-vision-images-api
- baseURL: https://vision.googleapis.com
  baseurl_source: declared
  description: The Cloud Vision Locations API from Google Cloud Vision — 1 operation(s) for cloud vision locations.
  name: Google Cloud Vision Cloud Vision Locations API
  phrasing_intents:
  - id: vision.locations.operations.get
    intent: Check a long-running Vision operation
    question: Has my long-running Vision operation finished?
  phrasing_ops: 1
  slug: google-cloud-vision-locations-api
- baseURL: https://vision.googleapis.com
  baseurl_source: declared
  description: The Cloud Vision Operations API from Google Cloud Vision — 3 operation(s) for cloud vision operations.
  name: Google Cloud Vision Cloud Vision Operations API
  phrasing_intents:
  - id: vision.operations.get
    intent: Get a long-running operation
    question: How do I check the result of a long-running operation?
  - id: vision.operations.delete
    intent: Delete a long-running operation
    question: Can I delete a long-running operation I no longer care about?
  - id: vision.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a long-running operation that is still running?
  - id: vision.operations.list
    intent: List long-running operations
    question: Which long-running operations have I started?
  phrasing_ops: 4
  slug: google-cloud-vision-operations-api
- baseURL: https://vision.googleapis.com
  baseurl_source: declared
  description: The Cloud Vision Projects API from Google Cloud Vision — 21 operation(s) for cloud vision projects.
  name: Google Cloud Vision Cloud Vision Projects API
  phrasing_intents:
  - id: vision.projects.operations.get
    intent: Get a long-running operation
    question: How do I check the status of a long-running operation?
  - id: vision.projects.locations.products.delete
    intent: Delete a product and its images
    question: How do I permanently remove a product and all its reference images?
  - id: vision.projects.locations.products.patch
    intent: Update a product's name, description or labels
    question: Can I rename a product or change its description?
  - id: vision.projects.locations.products.get
    intent: Get a product
    question: How do I look up a product by its ID?
  - id: vision.projects.locations.products.purge
    intent: Delete all products in a product set
    question: How do I delete every product in a product set?
  - id: vision.projects.locations.products.list
    intent: List products in a location
    question: Which products exist in a given location?
  - id: vision.projects.locations.products.create
    intent: Create a product
    question: How do I add a new product to a product set?
  - id: vision.projects.locations.products.referenceImages.list
    intent: List reference images of a product
    question: Which reference images belong to a product?
  phrasing_ops: 29
  slug: google-cloud-vision-projects-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Vision Files API
  slug: postman-google-cloud-vision-files-api
- collection_type: postman
  name: Google Cloud Vision Files Images API
  slug: postman-google-cloud-vision-images-api
- collection_type: postman
  name: Google Cloud Vision Files ProductSearch API
  slug: postman-google-cloud-vision-productsearch-api
- collection_type: open
  name: Google Cloud Vision Files API
  slug: open-google-cloud-vision-files-api
- collection_type: open
  name: Google Cloud Vision Files Images API
  slug: open-google-cloud-vision-images-api
- collection_type: open
  name: Google Cloud Vision Files ProductSearch API
  slug: open-google-cloud-vision-productsearch-api
- collection_type: open
  name: Google Cloud Vision API
  slug: open-openapi
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S2117149062:1794451874927896
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/rules/google-cloud-vision-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vision-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/rules/google-cloud-vision-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-vision-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/json-ld/google-cloud-vision-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-vision-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/vocabulary/google-cloud-vision-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-vision-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vision/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/data-model/google-cloud-vision-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-vision-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vision/cli/google-cloud-vision-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-vision-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-vision/changelog/google-cloud-vision-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-vision-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/conventions/google-cloud-vision-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-vision-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/vision/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/lifecycle/google-cloud-vision-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-vision-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/errors/google-cloud-vision-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-vision-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/conformance/google-cloud-vision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-vision-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-vision/llms/google-cloud-vision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-vision-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-vision/well-known/google-cloud-vision-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-vision-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-vision/well-known/google-cloud-vision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-vision-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vision/hosts/google-cloud-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-vision-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vision/packages/google-cloud-vision-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-vision-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-vision/packages/google-cloud-vision-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-vision-packages.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vision/capabilities/google-cloud-vision-capability-edges.yml
  title: Google Cloud Vision Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-vision-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vision/plans/google-cloud-vision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-vision-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-vision/rate-limits/google-cloud-vision-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-vision-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vision/finops/google-cloud-vision-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-vision-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-vision/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-vision/agentic-access/google-cloud-vision-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-vision-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vision/security/google-cloud-vision-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-vision-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vision/security/google-cloud-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-vision-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vision/authentication/google-cloud-vision-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-vision-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-vision/scopes/google-cloud-vision-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-vision-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/vision
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/vision/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/vision/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/vision/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/vision/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-vision/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/vision-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-vision/terms/google-cloud-vision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-vision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-vision/eligibility/google-cloud-vision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-vision-eligibility.yml
created: '2026-03-13'
description: Google Cloud Vision API enables developers to integrate image analysis features including label detection, face detection, OCR text extraction, object localization, and explicit content detection into applications.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Vision Finops
  primary_unit: 1000 units
  service_category: ''
  slug: google-cloud-vision-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-vision.png
jsonld:
- class_count: 80
  name: Google Cloud Vision Context
  property_count: 156
  slug: google-cloud-vision-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Vision
nav: Providers
network: true
overview: 'Google Cloud Vision is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Files API, Images API, Cloud Vision Locations API, and 2 more. Tagged areas include Computer Vision, Google Cloud, Image Analysis, Machine Learning, and OCR.


  The Google Cloud Vision catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Vision''s developer surface includes sandbox, CLI, changelog, authentication, developer portal, getting-started guide, documentation, and 41 more developer resources.'
plans:
- name: Google Cloud Vision Plans Pricing
  plan_count: 6
  slug: google-cloud-vision-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 11
  name: Google Cloud Vision Rate Limits
  slug: google-cloud-vision-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Vision — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-vision-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Google Cloud Vision API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-vision-rules
scopes:
- name: Google Cloud Vision Scopes
  scope_count: 2
  slug: google-cloud-vision-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.45
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.2
    catalog_earned_first_party: 24.0
    catalog_gap: 25.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 75.0
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 74.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-vision/google-cloud-vision-2026-06-20T182154.png
security:
- kind: authentication
  name: Google Cloud Vision Authentication
  slug: google-cloud-vision-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Vision Domain Security
  slug: google-cloud-vision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Vision Vulnerability Disclosure
  slug: google-cloud-vision-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: annotate-images
  slug: google-cloud-vision-annotate-images
  url: https://artifacts.apis.io/google-cloud-vision/skills/google-cloud-vision-annotate-images.md
- name: ocr-documents
  slug: google-cloud-vision-ocr-documents
  url: https://artifacts.apis.io/google-cloud-vision/skills/google-cloud-vision-ocr-documents.md
- name: product-search
  slug: google-cloud-vision-product-search
  url: https://artifacts.apis.io/google-cloud-vision/skills/google-cloud-vision-product-search.md
slug: google-cloud-vision
tags:
- Computer Vision
- Google Cloud
- Image Analysis
- Machine Learning
- OCR
website: https://www.google.com/
---
