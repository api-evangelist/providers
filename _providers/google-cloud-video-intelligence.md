---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Google Cloud Video Intelligence Agentic Access
  operation_count: 8
  slug: google-cloud-video-intelligence-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 3
apis:
- baseURL: https://videointelligence.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud Video Intelligence — 1 operation(s) for operations.
  name: Google Cloud Video Intelligence Operations API
  phrasing_intents:
  - id: videointelligence.operations.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a video intelligence operation that's still running?
  - id: videointelligence.operations.projects.locations.operations.get
    intent: Get a long-running operation's status
    question: Has my video intelligence operation finished yet?
  - id: videointelligence.operations.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: How do I remove a finished long-running operation from the server?
  phrasing_ops: 3
  slug: google-cloud-video-intelligence-operations-api
- baseURL: https://videointelligence.googleapis.com
  baseurl_source: declared
  description: The Cloud Video Intelligence Projects API from Google Cloud Video Intelligence — 3 operation(s) for cloud video intelligence projects.
  name: Google Cloud Video Intelligence Cloud Video Intelligence Projects API
  phrasing_intents:
  - id: videointelligence.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: Can I remove a finished video intelligence operation from the list?
  - id: videointelligence.projects.locations.operations.get
    intent: Get a long-running operation
    question: How do I check the status of a long-running video intelligence operation?
  - id: videointelligence.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: How do I cancel a video intelligence job that is still running?
  - id: videointelligence.projects.locations.operations.list
    intent: List long-running operations
    question: Which video intelligence operations are running or finished in my project?
  phrasing_ops: 4
  slug: google-cloud-video-intelligence-projects-api
- baseURL: https://videointelligence.googleapis.com
  baseurl_source: declared
  description: The Cloud Video Intelligence Videos API from Google Cloud Video Intelligence — 1 operation(s) for cloud video intelligence videos.
  name: Google Cloud Video Intelligence Cloud Video Intelligence Videos API
  phrasing_intents:
  - id: videointelligence.videos.annotate
    intent: Annotate a video with labels and other features
    question: How do I label objects and people in a video with Cloud Video Intelligence?
  phrasing_ops: 1
  slug: google-cloud-video-intelligence-videos-api
artifact_total: 26
collections:
- collection_type: postman
  name: Google Cloud Video Intelligence Operations API
  slug: postman-google-cloud-video-intelligence-operations-api
- collection_type: postman
  name: Google Cloud Video Intelligence Operations Videos:annotate API
  slug: postman-google-cloud-video-intelligence-videos-annotate-api
- collection_type: open
  name: Google Cloud Video Intelligence Operations API
  slug: open-google-cloud-video-intelligence-operations-api
- collection_type: open
  name: Google Cloud Video Intelligence Operations Videos:annotate API
  slug: open-google-cloud-video-intelligence-videos-annotate-api
- collection_type: open
  name: Google Cloud Video Intelligence API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/rules/google-cloud-video-intelligence-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-video-intelligence-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/rules/google-cloud-video-intelligence-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-video-intelligence-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/json-ld/google-cloud-video-intelligence-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-video-intelligence-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/vocabulary/google-cloud-video-intelligence-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-video-intelligence-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/data-model/google-cloud-video-intelligence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-video-intelligence-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-video-intelligence/changelog/google-cloud-video-intelligence-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-video-intelligence-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/conventions/google-cloud-video-intelligence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-video-intelligence-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/video-intelligence/docs/deprecations
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/lifecycle/google-cloud-video-intelligence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-video-intelligence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/errors/google-cloud-video-intelligence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-video-intelligence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/conformance/google-cloud-video-intelligence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-video-intelligence-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-video-intelligence/llms/google-cloud-video-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-video-intelligence-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-video-intelligence/well-known/google-cloud-video-intelligence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-video-intelligence-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-video-intelligence/well-known/google-cloud-video-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-video-intelligence-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-video-intelligence/hosts/google-cloud-video-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-video-intelligence-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-video-intelligence/packages/google-cloud-video-intelligence-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-video-intelligence-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-video-intelligence/packages/google-cloud-video-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-video-intelligence-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S322151389:1794451874649525
- group: auth
  href: https://artifacts.apis.io/google-cloud-video-intelligence/scopes/google-cloud-video-intelligence-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-video-intelligence-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-video-intelligence/authentication/google-cloud-video-intelligence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-video-intelligence-authentication.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-video-intelligence/capabilities/google-cloud-video-intelligence-capability-edges.yml
  title: Google Cloud Video Intelligence Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-video-intelligence-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-video-intelligence/plans/google-cloud-video-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-video-intelligence-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-video-intelligence/rate-limits/google-cloud-video-intelligence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-video-intelligence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-video-intelligence/finops/google-cloud-video-intelligence-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-video-intelligence-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-video-intelligence/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-video-intelligence/agentic-access/google-cloud-video-intelligence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-video-intelligence-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-video-intelligence/security/google-cloud-video-intelligence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-video-intelligence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-video-intelligence/security/google-cloud-video-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-video-intelligence-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/video-intelligence
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/video-intelligence/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/video-intelligence/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/video-intelligence/pricing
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
  url: https://cloud.google.com/video-intelligence/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-video-intelligence/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://docs.cloud.google.com/feeds/video-intelligence-api-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-video-intelligence/terms/google-cloud-video-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-video-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-video-intelligence/eligibility/google-cloud-video-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-video-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-video-intelligence/ai-preferences/google-cloud-video-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-video-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-video-intelligence/data-license/google-cloud-video-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-video-intelligence-data-license.yml
created: '2026-03-13'
description: Google Cloud Video Intelligence API makes videos searchable and discoverable by extracting metadata with an easy-to-use REST API. It enables annotation of videos stored in Google Cloud Storage with video-level, shot-level, and frame-level labels, object tracking, text detection, and explicit content detection.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Video Intelligence Finops
  primary_unit: minute
  service_category: ''
  slug: google-cloud-video-intelligence-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-video-intelligence.png
json_schemas:
- name: GoogleCloudVideointelligenceV1_AnnotateVideoRequest
  property_count: 6
  slug: google-cloud-video-intelligence-google-cloud-videointelligence-v1-annotate-video-request
- name: GoogleLongrunning_CancelOperationRequest
  property_count: 0
  slug: google-cloud-video-intelligence-google-longrunning-cancel-operation-request
- name: GoogleLongrunning_ListOperationsResponse
  property_count: 3
  slug: google-cloud-video-intelligence-google-longrunning-list-operations-response
- name: GoogleLongrunning_Operation
  property_count: 5
  slug: google-cloud-video-intelligence-google-longrunning-operation
- name: GoogleProtobuf_Empty
  property_count: 0
  slug: google-cloud-video-intelligence-google-protobuf-empty
- name: Video Annotation Request
  property_count: 6
  slug: video-annotation
jsonld:
- class_count: 13
  name: context Context
  property_count: 0
  slug: context
- class_count: 16
  name: Google Cloud Video Intelligence Context
  property_count: 48
  slug: google-cloud-video-intelligence-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Video Intelligence
nav: Providers
network: true
overview: 'Google Cloud Video Intelligence is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Operations API, Cloud Video Intelligence Projects API, and Cloud Video Intelligence Videos API. Tagged areas include Content Moderation, Google Cloud, Machine Learning, Object Detection, and Video Analysis.


  The Google Cloud Video Intelligence catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Video Intelligence''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 41 more developer resources.'
plans:
- name: Google Cloud Video Intelligence Plans Pricing
  plan_count: 14
  slug: google-cloud-video-intelligence-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Google Cloud Video Intelligence Rate Limits
  slug: google-cloud-video-intelligence-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Video Intelligence — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-video-intelligence-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Video Intelligence API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: google-cloud-video-intelligence-rules
scopes:
- name: Google Cloud Video Intelligence Scopes
  scope_count: 1
  slug: google-cloud-video-intelligence-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 73.7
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
    base: 70.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.67
  coverage:
    artifact_dirs: 44
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 64.0
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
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
screenshot: https://apis.io/screenshots/google-cloud-video-intelligence/google-cloud-video-intelligence-2026-06-20T182146.png
security:
- kind: authentication
  name: Google Cloud Video Intelligence Authentication
  slug: google-cloud-video-intelligence-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Video Intelligence Domain Security
  slug: google-cloud-video-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Video Intelligence Vulnerability Disclosure
  slug: google-cloud-video-intelligence-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-video-intelligence
tags:
- Content Moderation
- Google Cloud
- Machine Learning
- Object Detection
- Video Analysis
- Video Intelligence
website: https://www.google.com/
---
