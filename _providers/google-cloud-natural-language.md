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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Google Cloud Natural Language Agentic Access
  operation_count: 5
  slug: google-cloud-natural-language-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://language.googleapis.com
  baseurl_source: declared
  description: The Cloud Natural Language Documents API from Google Cloud Natural Language — 5 operation(s) for cloud natural language documents.
  name: Google Cloud Natural Language Cloud Natural Language Documents API
  phrasing_intents:
  - id: language.documents.moderateText
    intent: Moderate text for harmful content
    question: How do I check a document for harmful or sensitive content?
  - id: language.documents.analyzeEntities
    intent: Find named entities in text
    question: Which people, organizations and locations are mentioned in a document?
  - id: language.documents.annotateText
    intent: Annotate text with all features
    question: Can I get entities, sentiment and syntax in one call?
  - id: language.documents.classifyText
    intent: Classify text into categories
    question: How do I categorize a document into topics?
  - id: language.documents.analyzeSentiment
    intent: Analyze sentiment in text
    question: What is the sentiment of this text?
  phrasing_ops: 5
  slug: google-cloud-natural-language-documents-api
artifact_total: 32
collections:
- collection_type: postman
  name: Google Cloud Natural Language documents:analyzeEntities API
  slug: postman-google-cloud-natural-language-documents-analyzeentities-api
- collection_type: postman
  name: Google Cloud Natural Language documents:analyzeEntities documents:analyzeSentiment API
  slug: postman-google-cloud-natural-language-documents-analyzesentiment-api
- collection_type: postman
  name: Google Cloud Natural Language documents:analyzeEntities documents:analyzeSyntax API
  slug: postman-google-cloud-natural-language-documents-analyzesyntax-api
- collection_type: postman
  name: Google Cloud Natural Language documents:analyzeEntities documents:annotateText API
  slug: postman-google-cloud-natural-language-documents-annotatetext-api
- collection_type: postman
  name: Google Cloud Natural Language documents:analyzeEntities documents:classifyText API
  slug: postman-google-cloud-natural-language-documents-classifytext-api
- collection_type: open
  name: Google Cloud Natural Language documents:analyzeEntities API
  slug: open-google-cloud-natural-language-documents-analyzeentities-api
- collection_type: open
  name: Google Cloud Natural Language documents:analyzeEntities documents:analyzeSentiment API
  slug: open-google-cloud-natural-language-documents-analyzesentiment-api
- collection_type: open
  name: Google Cloud Natural Language documents:analyzeEntities documents:analyzeSyntax API
  slug: open-google-cloud-natural-language-documents-analyzesyntax-api
- collection_type: open
  name: Google Cloud Natural Language documents:analyzeEntities documents:annotateText API
  slug: open-google-cloud-natural-language-documents-annotatetext-api
- collection_type: open
  name: Google Cloud Natural Language documents:analyzeEntities documents:classifyText API
  slug: open-google-cloud-natural-language-documents-classifytext-api
- collection_type: open
  name: Google Cloud Natural Language API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-cloud-natural-language/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/rules/google-cloud-natural-language-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-natural-language-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/rules/google-cloud-natural-language-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-natural-language-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/json-ld/google-cloud-natural-language-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-natural-language-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/vocabulary/google-cloud-natural-language-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-natural-language-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/data-model/google-cloud-natural-language-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-natural-language-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-natural-language/changelog/google-cloud-natural-language-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-natural-language-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/conventions/google-cloud-natural-language-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-natural-language-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/natural-language/deprecation
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/lifecycle/google-cloud-natural-language-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-natural-language-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/errors/google-cloud-natural-language-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-natural-language-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/conformance/google-cloud-natural-language-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-natural-language-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/grpc/google-cloud-natural-language-language-service-v2.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-natural-language-language-service-v2.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/grpc/google-cloud-natural-language-language-service-v1.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-natural-language-language-service-v1.proto
- group: agent
  href: https://artifacts.apis.io/google-cloud-natural-language/llms/google-cloud-natural-language-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-natural-language-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-natural-language/well-known/google-cloud-natural-language-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-natural-language-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/hosts/google-cloud-natural-language-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-natural-language-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-natural-language/packages/google-cloud-natural-language-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-natural-language-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-natural-language/packages/google-cloud-natural-language-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-natural-language-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-16334756:1794450188491874
- group: auth
  href: https://artifacts.apis.io/google-cloud-natural-language/scopes/google-cloud-natural-language-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-natural-language-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-natural-language/authentication/google-cloud-natural-language-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-natural-language-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-natural-language/plans/google-cloud-natural-language-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-natural-language-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-natural-language/rate-limits/google-cloud-natural-language-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-natural-language-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-natural-language/finops/google-cloud-natural-language-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-natural-language-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/capabilities/google-cloud-natural-language-capability-edges.yml
  title: Google Cloud Natural Language Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-natural-language-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/natural-language
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/natural-language/docs/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/natural-language/docs/release-notes
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-natural-language/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-natural-language/agentic-access/google-cloud-natural-language-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-natural-language-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-natural-language/security/google-cloud-natural-language-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-natural-language-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-natural-language/security/google-cloud-natural-language-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-natural-language-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/natural-language
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/natural-language/docs/quickstarts
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/natural-language/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/natural-language/pricing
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
  url: https://cloud.google.com/natural-language/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-natural-language/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-natural-language/terms/google-cloud-natural-language-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-natural-language-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/privacy/google-cloud-natural-language-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-cloud-natural-language-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-natural-language/eligibility/google-cloud-natural-language-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-natural-language-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-natural-language/data-license/google-cloud-natural-language-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-natural-language-data-license.yml
created: '2026-03-13'
description: Google Cloud Natural Language API provides natural language understanding technologies including sentiment analysis, entity recognition, entity sentiment analysis, content classification, and syntax analysis. It helps developers extract insights from unstructured text.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Natural Language Finops
  primary_unit: 1,000-character unit
  service_category: ''
  slug: google-cloud-natural-language-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-natural-language.png
json_schemas:
- name: Document Analysis
  property_count: 3
  slug: document-analysis
- name: AnalyzeEntitiesResponse
  property_count: 3
  slug: google-cloud-natural-language-analyze-entities-response
- name: AnalyzeSentimentResponse
  property_count: 4
  slug: google-cloud-natural-language-analyze-sentiment-response
- name: AnnotateTextRequest
  property_count: 3
  slug: google-cloud-natural-language-annotate-text-request
- name: AnnotateTextResponse
  property_count: 7
  slug: google-cloud-natural-language-annotate-text-response
- name: ClassifyTextResponse
  property_count: 3
  slug: google-cloud-natural-language-classify-text-response
- name: ModerateTextResponse
  property_count: 3
  slug: google-cloud-natural-language-moderate-text-response
jsonld:
- class_count: 14
  name: context Context
  property_count: 0
  slug: context
- class_count: 19
  name: Google Cloud Natural Language Context
  property_count: 30
  slug: google-cloud-natural-language-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Natural Language
nav: Providers
network: true
overview: 'Google Cloud Natural Language is listed with 1 API on the [APIs.io](https://apis.io/) network: Cloud Natural Language Documents API. Tagged areas include Entity Recognition, Google Cloud, Machine Learning, Natural Language Processing, and Sentiment Analysis.


  The Google Cloud Natural Language catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Natural Language''s developer surface includes changelog, sandbox, authentication, API reference, developer portal, getting-started guide, documentation, and 44 more developer resources.'
plans:
- name: Google Cloud Natural Language Plans Pricing
  plan_count: 6
  slug: google-cloud-natural-language-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Google Cloud Natural Language Rate Limits
  slug: google-cloud-natural-language-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Natural Language — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-natural-language-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Google Cloud Natural Language API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-natural-language-rules
scopes:
- name: Google Cloud Natural Language Scopes
  scope_count: 2
  slug: google-cloud-natural-language-scopes
  summary_line: 2 scopes · authorizationCode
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
    base: 70.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.33
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 73.4
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 73.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-cloud-natural-language/google-cloud-natural-language-2026-06-20T182126.png
security:
- kind: authentication
  name: Google Cloud Natural Language Authentication
  slug: google-cloud-natural-language-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Natural Language Domain Security
  slug: google-cloud-natural-language-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Natural Language Vulnerability Disclosure
  slug: google-cloud-natural-language-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: analyze-text
  slug: google-cloud-natural-language-analyze-text
  url: https://artifacts.apis.io/google-cloud-natural-language/skills/google-cloud-natural-language-analyze-text.md
slug: google-cloud-natural-language
tags:
- Entity Recognition
- Google Cloud
- Machine Learning
- Natural Language Processing
- Sentiment Analysis
- Text Analysis
website: https://cloud.google.com/natural-language
---
