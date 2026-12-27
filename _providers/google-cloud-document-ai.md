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
    agent_skills: documented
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
    operation_distinctiveness: mostly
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
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Google Cloud Document AI Agentic Access
  operation_count: 42
  slug: google-cloud-document-ai-agentic-access
  summary_line: 42 operations · 24 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://documentai.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Document AI — 4 operation(s) for projects.
  name: Google Cloud Document AI Projects API
  phrasing_intents:
  - id: documentai.projects.locations.list
    intent: List Document AI locations
    question: Which regions and zones support Document AI processors?
  - id: documentai.projects.locations.fetchProcessorTypes
    intent: List processor types for a location
    question: What processor types can I create in a given location?
  - id: documentai.projects.locations.get
    intent: Get a Document AI location
    question: What details are available for one Document AI location?
  - id: documentai.projects.locations.schemas.list
    intent: List document schemas
    question: What document schemas are defined in my project?
  - id: documentai.projects.locations.schemas.create
    intent: Create a document schema
    question: How do I define a new schema for structured document output?
  - id: documentai.projects.locations.schemas.get
    intent: Get a document schema
    question: What fields does a specific document schema define?
  - id: documentai.projects.locations.schemas.patch
    intent: Update a document schema
    question: Can I rename a document schema or change its labels?
  - id: documentai.projects.locations.schemas.delete
    intent: Delete a document schema
    question: How do I delete a document schema I no longer use?
  phrasing_ops: 41
  slug: google-cloud-document-ai-projects-api
- baseURL: https://documentai.googleapis.com
  baseurl_source: declared
  description: The Cloud Document Ai Operations API from Google Cloud Document AI — 1 operation(s) for cloud document ai operations.
  name: Google Cloud Document AI Cloud Document Ai Operations API
  phrasing_intents:
  - id: documentai.operations.delete
    intent: Delete a long-running operation
    question: How do I clean up a long-running operation I no longer care about?
  phrasing_ops: 1
  slug: google-cloud-document-ai-operations-api
artifact_total: 20
collections:
- collection_type: postman
  name: Google Cloud Document AI Projects API
  slug: postman-google-cloud-document-ai-projects-api
- collection_type: open
  name: Google Cloud Document AI Projects API
  slug: open-google-cloud-document-ai-projects-api
- collection_type: open
  name: Google Cloud Document AI API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/rules/google-cloud-document-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-document-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/rules/google-cloud-document-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-document-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/json-ld/google-cloud-document-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-document-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/vocabulary/google-cloud-document-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-document-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-document-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/data-model/google-cloud-document-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-document-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-document-ai/changelog/google-cloud-document-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-document-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/conventions/google-cloud-document-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-document-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/lifecycle/google-cloud-document-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-document-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/errors/google-cloud-document-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-document-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/conformance/google-cloud-document-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-document-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-document-ai/llms/google-cloud-document-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-document-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-document-ai/well-known/google-cloud-document-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-document-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-document-ai/well-known/google-cloud-document-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-document-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-document-ai/hosts/google-cloud-document-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-document-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-document-ai/packages/google-cloud-document-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-document-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-document-ai/packages/google-cloud-document-ai-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-document-ai-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794446626436707
- group: auth
  href: https://artifacts.apis.io/google-cloud-document-ai/authentication/google-cloud-document-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-document-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-document-ai/scopes/google-cloud-document-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-document-ai-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-document-ai/plans/google-cloud-document-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-document-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-document-ai/rate-limits/google-cloud-document-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-document-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-document-ai/finops/google-cloud-document-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-document-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-document-ai/capabilities/google-cloud-document-ai-capability-edges.yml
  title: Google Cloud Document AI Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-document-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-document-ai/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-document-ai/agentic-access/google-cloud-document-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-document-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-document-ai/security/google-cloud-document-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-document-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-document-ai/security/google-cloud-document-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-document-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/document-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/document-ai/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/document-ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/document-ai/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/document-ai/docs/reference/rest
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/document-ai/pricing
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
  url: https://cloud.google.com/document-ai/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-document-ai/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-document-ai/terms/google-cloud-document-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-document-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-document-ai/eligibility/google-cloud-document-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-document-ai-eligibility.yml
created: '2026-03-13'
description: Google Cloud Document AI uses machine learning to automatically classify, extract, and enrich data from documents. It processes scanned and digital documents including forms, invoices, receipts, and contracts, transforming unstructured content into structured, actionable data.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Document AI Finops
  primary_unit: 0 count to 1,000,000 count
  service_category: ''
  slug: google-cloud-document-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-document-ai.png
json_schemas:
- name: Document Processing Request
  property_count: 4
  slug: document-processing
- name: GoogleProtobufEmpty
  property_count: 0
  slug: google-cloud-document-ai-google-protobuf-empty
jsonld:
- class_count: 13
  name: context Context
  property_count: 0
  slug: context
- class_count: 120
  name: Google Cloud Document Ai Context
  property_count: 306
  slug: google-cloud-document-ai-context
layout: provider
modified: '2026-11-11'
name: Google Cloud Document AI
nav: Providers
network: true
overview: 'Google Cloud Document AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Projects API and Cloud Document Ai Operations API. Tagged areas include Data Extraction, Document Processing, Forms, Google Cloud, and Machine Learning.


  The Google Cloud Document AI catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Document AI''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, API reference, and 39 more developer resources.'
plans:
- name: Google Cloud Document AI Plans Pricing
  plan_count: 15
  slug: google-cloud-document-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Google Cloud Document AI Rate Limits
  slug: google-cloud-document-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Document AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-document-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Document AI API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: google-cloud-document-ai-rules
scopes:
- name: Google Cloud Document AI Scopes
  scope_count: 1
  slug: google-cloud-document-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 70.6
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
    base: 67.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.63
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 70.3
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/google-cloud-document-ai/google-cloud-document-ai-2026-06-20T182108.png
security:
- kind: authentication
  name: Google Cloud Document AI Authentication
  slug: google-cloud-document-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Document AI Domain Security
  slug: google-cloud-document-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Document AI Vulnerability Disclosure
  slug: google-cloud-document-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: process-document
  slug: google-cloud-document-ai-process-document
  url: https://artifacts.apis.io/google-cloud-document-ai/skills/google-cloud-document-ai-process-document.md
slug: google-cloud-document-ai
tags:
- Data Extraction
- Document Processing
- Forms
- Google Cloud
- Machine Learning
- OCR
website: https://www.google.com/
---
