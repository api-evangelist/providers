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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Google Cloud Speech-To-Text Agentic Access
  operation_count: 14
  slug: google-cloud-speech-to-text-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 3
apis:
- baseURL: https://speech.googleapis.com/v1
  baseurl_source: declared
  description: Manage long-running operations
  name: Google Cloud Speech-To-Text Operations API
  phrasing_intents:
  - id: speech.operations.list
    intent: List long-running operations
    question: Which long-running operations have I started in Speech-to-Text?
  - id: speech.operations.get
    intent: Get a long-running operation
    question: Has my long-running Speech-to-Text operation finished?
  phrasing_ops: 2
  slug: google-cloud-speech-to-text-operations-api
- baseURL: https://speech.googleapis.com/v1
  baseurl_source: declared
  description: Perform speech recognition on audio
  name: Google Cloud Speech-To-Text Speech API
  phrasing_intents:
  - id: speech.speech.recognize
    intent: Recognize speech in a short audio file
    question: How do I transcribe a short audio clip into text?
  - id: speech.speech.longrunningrecognize
    intent: Recognize speech in a long audio file
    question: How do I transcribe a long audio file that takes minutes to process?
  phrasing_ops: 2
  slug: google-cloud-speech-to-text-speech-api
- baseURL: https://speech.googleapis.com
  baseurl_source: declared
  description: The Cloud Speech To Text Projects API from Google Cloud Speech-To-Text — 4 operation(s) for cloud speech to text projects.
  name: Google Cloud Speech-To-Text Cloud Speech To Text Projects API
  phrasing_intents:
  - id: speech.projects.locations.phraseSets.delete
    intent: Delete a phrase set
    question: How do I remove a custom phrase set from speech recognition?
  - id: speech.projects.locations.phraseSets.patch
    intent: Update a phrase set
    question: How do I add more phrases to an existing phrase set?
  - id: speech.projects.locations.phraseSets.get
    intent: Get a phrase set
    question: How do I look up a custom phrase set I saved for speech recognition?
  - id: speech.projects.locations.phraseSets.list
    intent: List phrase sets
    question: Which phrase sets exist in my speech recognition project?
  - id: speech.projects.locations.phraseSets.create
    intent: Create a phrase set
    question: How do I create a custom phrase set for speech recognition?
  - id: speech.projects.locations.customClasses.patch
    intent: Update a custom class
    question: How do I add more items to an existing custom class?
  - id: speech.projects.locations.customClasses.get
    intent: Get a custom class
    question: How do I look up a custom class I created for speech recognition?
  - id: speech.projects.locations.customClasses.delete
    intent: Delete a custom class
    question: How do I remove a custom class from speech recognition?
  phrasing_ops: 10
  slug: google-cloud-speech-to-text-projects-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Cloud Speech-to-Text Operations API
  slug: postman-google-cloud-speech-to-text-operations-api
- collection_type: postman
  name: Google Cloud -to-Text Operations Speech API
  slug: postman-google-cloud-speech-to-text-speech-api
- collection_type: open
  name: Google Cloud Speech-to-Text Operations API
  slug: open-google-cloud-speech-to-text-operations-api
- collection_type: open
  name: Google Cloud -to-Text Operations Speech API
  slug: open-google-cloud-speech-to-text-speech-api
- collection_type: open
  name: Google Cloud Speech-to-Text API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/rules/google-cloud-speech-to-text-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-speech-to-text-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/rules/google-cloud-speech-to-text-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-speech-to-text-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/json-ld/google-cloud-speech-to-text-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-speech-to-text-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/vocabulary/google-cloud-speech-to-text-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-speech-to-text-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/data-model/google-cloud-speech-to-text-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-speech-to-text-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-speech-to-text/cli/google-cloud-speech-to-text-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-speech-to-text-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-speech-to-text/changelog/google-cloud-speech-to-text-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-speech-to-text-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/lifecycle/google-cloud-speech-to-text-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-speech-to-text-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/errors/google-cloud-speech-to-text-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-speech-to-text-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/conformance/google-cloud-speech-to-text-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-speech-to-text-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-speech-to-text/llms/google-cloud-speech-to-text-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-speech-to-text-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-speech-to-text/well-known/google-cloud-speech-to-text-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-speech-to-text-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-speech-to-text/well-known/google-cloud-speech-to-text-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-speech-to-text-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-speech-to-text/hosts/google-cloud-speech-to-text-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-speech-to-text-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-speech-to-text/integrations/google-cloud-speech-to-text-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-speech-to-text-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-speech-to-text/packages/google-cloud-speech-to-text-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-speech-to-text-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-speech-to-text/packages/google-cloud-speech-to-text-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-speech-to-text-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794451868893957
- group: other
  href: https://artifacts.apis.io/google-cloud-speech-to-text/capabilities/google-cloud-speech-to-text-capability-edges.yml
  title: Google Cloud Speech-To-Text Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-speech-to-text-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-speech-to-text/plans/google-cloud-speech-to-text-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-speech-to-text-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-speech-to-text/rate-limits/google-cloud-speech-to-text-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-speech-to-text-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-speech-to-text/finops/google-cloud-speech-to-text-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-speech-to-text-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-speech-to-text/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-speech-to-text/agentic-access/google-cloud-speech-to-text-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-speech-to-text-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-speech-to-text/security/google-cloud-speech-to-text-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-speech-to-text-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-speech-to-text/security/google-cloud-speech-to-text-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-speech-to-text-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-speech-to-text/authentication/google-cloud-speech-to-text-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-speech-to-text-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-speech-to-text/scopes/google-cloud-speech-to-text-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-speech-to-text-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/speech-to-text
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/speech-to-text/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/speech-to-text/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/speech-to-text/pricing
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
  url: https://cloud.google.com/speech-to-text/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-speech-to-text/json-ld/json-ld.yml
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
  url: https://cloud.google.com/feeds/speech-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-speech-to-text/terms/google-cloud-speech-to-text-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-speech-to-text-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-speech-to-text/eligibility/google-cloud-speech-to-text-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-speech-to-text-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-speech-to-text/data-license/google-cloud-speech-to-text-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-speech-to-text-data-license.yml
created: '2026-03-13'
description: Google Cloud Speech-to-Text API converts audio to text using advanced deep learning models, supporting over 125 languages and variants with real-time streaming and batch transcription capabilities.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Speech-To-Text Finops
  primary_unit: minute
  service_category: ''
  slug: google-cloud-speech-to-text-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-speech-to-text.png
json_schemas:
- name: CreateCustomClassRequest
  property_count: 2
  slug: google-cloud-speech-to-text-create-custom-class-request
- name: CreatePhraseSetRequest
  property_count: 2
  slug: google-cloud-speech-to-text-create-phrase-set-request
- name: CustomClass
  property_count: 13
  slug: google-cloud-speech-to-text-custom-class
- name: ListCustomClassesResponse
  property_count: 2
  slug: google-cloud-speech-to-text-list-custom-classes-response
- name: ListPhraseSetResponse
  property_count: 2
  slug: google-cloud-speech-to-text-list-phrase-set-response
- name: PhraseSet
  property_count: 13
  slug: google-cloud-speech-to-text-phrase-set
jsonld:
- class_count: 29
  name: Google Cloud Speech To Text Context
  property_count: 92
  slug: google-cloud-speech-to-text-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Speech-To-Text
nav: Providers
network: true
overview: 'Google Cloud Speech-To-Text is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Operations API, Speech API, and Cloud Speech To Text Projects API. Tagged areas include Audio Processing, Google Cloud, Machine Learning, Speech Recognition, and Transcription.


  The Google Cloud Speech-To-Text catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Speech-To-Text''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 40 more developer resources.'
plans:
- name: Google Cloud Speech-To-Text Plans Pricing
  plan_count: 12
  slug: google-cloud-speech-to-text-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Google Cloud Speech-To-Text Rate Limits
  slug: google-cloud-speech-to-text-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Speech-To-Text — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-speech-to-text-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Speech-To-Text API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: google-cloud-speech-to-text-rules
scopes:
- name: Google Cloud Speech-To-Text Scopes
  scope_count: 1
  slug: google-cloud-speech-to-text-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 73.3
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
    base: 70.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.28
  coverage:
    artifact_dirs: 43
    catalog_earned: 87.8
    catalog_earned_first_party: 24.0
    catalog_gap: 27.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 73.3
    discoverability: 80.4
    operational_transparency: 71.4
  previous_composite: 73.3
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
screenshot: https://apis.io/screenshots/google-cloud-speech-to-text/google-cloud-speech-to-text-2026-06-20T182137.png
security:
- kind: authentication
  name: Google Cloud Speech-To-Text Authentication
  slug: google-cloud-speech-to-text-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Speech-To-Text Domain Security
  slug: google-cloud-speech-to-text-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Speech-To-Text Vulnerability Disclosure
  slug: google-cloud-speech-to-text-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-speech-to-text
tags:
- Audio Processing
- Google Cloud
- Machine Learning
- Speech Recognition
- Transcription
website: https://www.google.com/
---
