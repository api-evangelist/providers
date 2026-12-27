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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Amazon Translate Agentic Access
  operation_count: 20
  slug: amazon-translate-agentic-access
  summary_line: 20 operations · 13 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://translate.amazonaws.com
  baseurl_source: declared
  description: The Batch Translation API from Amazon Translate — 2 operation(s) for batch translation.
  name: Amazon Translate Batch Translation API
  phrasing_intents:
  - id: ListTextTranslationJobs
    intent: List text translation jobs
    question: Which batch translation jobs have I submitted?
  - id: StartTextTranslationJob
    intent: Start a batch text translation job
    question: How do I translate a large volume of text documents at once?
  phrasing_ops: 2
  slug: amazon-translate-batch-translation-api
- baseURL: https://translate.amazonaws.com
  baseurl_source: declared
  description: The Terminology API from Amazon Translate — 1 operation(s) for terminology.
  name: Amazon Translate Terminology API
  phrasing_intents:
  - id: DeleteTerminology
    intent: Delete a custom terminology
    question: How do I delete a custom terminology I no longer need?
  - id: GetTerminology
    intent: Get a custom terminology
    question: What entries does a custom terminology contain?
  - id: ImportTerminology
    intent: Create or update a custom terminology
    question: How do I upload a custom terminology for my translations?
  - id: ListTerminologies
    intent: List custom terminologies
    question: Which custom terminologies do I have on my account?
  phrasing_ops: 4
  slug: amazon-translate-terminology-api
- baseURL: https://translate.amazonaws.com
  baseurl_source: declared
  description: The Translation API from Amazon Translate — 1 operation(s) for translation.
  name: Amazon Translate Translation API
  phrasing_intents:
  - id: TranslateText
    intent: Translate text from one language to another
    question: How do I translate a sentence from English into French?
  phrasing_ops: 1
  slug: amazon-translate-translation-api
- baseURL: https://translate.amazonaws.com
  baseurl_source: declared
  description: The Translate Operations API from Amazon Translate — 7 operation(s) for translate operations.
  name: Amazon Translate Translate Operations API
  phrasing_intents:
  - id: TranslateDocument
    intent: Translate a Word, HTML or text document
    question: How do I translate a Word or HTML document from English into another language?
  - id: TranslateText
    intent: Translate text between languages
    question: How do I translate a sentence from English into Spanish?
  - id: DescribeTextTranslationJob
    intent: Get a batch translation job's status
    question: Is my batch text translation job finished yet?
  - id: StopTextTranslationJob
    intent: Stop a batch translation job
    question: Can I cancel a batch translation job that's still running?
  - id: ListLanguages
    intent: List supported languages
    question: Which languages can I translate into or out of?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: What tags are attached to my Translate resource?
  - id: TagResource
    intent: Tag a resource with metadata
    question: How do I add a key-value tag to a Translate resource?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a Translate resource?
  phrasing_ops: 8
  slug: amazon-translate-operations-api
- baseURL: https://translate.amazonaws.com
  baseurl_source: declared
  description: The Translate Parallel Data API from Amazon Translate — 5 operation(s) for translate parallel data.
  name: Amazon Translate Translate Parallel Data API
  phrasing_intents:
  - id: CreateParallelData
    intent: Create a parallel data resource for custom translation
    question: How do I add my own translation examples to influence how Amazon Translate renders text?
  - id: DeleteParallelData
    intent: Delete a parallel data resource
    question: How do I remove a parallel data resource I no longer use?
  - id: GetParallelData
    intent: Get a parallel data resource
    question: What configuration does a parallel data resource have?
  - id: ListParallelData
    intent: List parallel data resources
    question: Which parallel data resources exist in my account?
  - id: UpdateParallelData
    intent: Update a parallel data resource with a new file
    question: How do I refresh the examples in a parallel data resource?
  phrasing_ops: 5
  slug: amazon-translate-parallel-data-api
artifact_total: 44
collections:
- collection_type: postman
  name: Amazon Translate Batch Translation API
  slug: postman-amazon-translate-batch-translation-api
- collection_type: postman
  name: Amazon Translate Batch Translation Terminology API
  slug: postman-amazon-translate-terminology-api
- collection_type: postman
  name: Amazon Translate Batch Translation API
  slug: postman-amazon-translate-translation-api
- collection_type: open
  name: Amazon Translate Batch Translation API
  slug: open-amazon-translate-batch-translation-api
- collection_type: open
  name: Amazon Translate Batch Translation Terminology API
  slug: open-amazon-translate-terminology-api
- collection_type: open
  name: Amazon Translate Batch Translation API
  slug: open-amazon-translate-translation-api
- collection_type: open
  name: Amazon Translate API
  slug: open-amazon-translate
common:
- group: design
  href: https://artifacts.apis.io/amazon-translate/conventions/amazon-translate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-translate-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/conventions/amazon-translate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-translate-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/lifecycle/amazon-translate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-translate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/rules/amazon-translate-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-translate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/rules/amazon-translate-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-translate-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/rules/amazon-translate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-translate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/vocabulary/amazon-translate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-translate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/data-model/amazon-translate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-translate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-translate/changelog/amazon-translate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-translate-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-translate/errors/amazon-translate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-translate-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/errors/amazon-translate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-translate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-translate/conformance/amazon-translate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-translate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-translate/llms/amazon-translate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-translate-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-translate/well-known/amazon-translate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-translate-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-translate/well-known/amazon-translate-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-translate-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-translate/well-known/amazon-translate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-translate-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-translate/hosts/amazon-translate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-translate-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-translate/vendors/amazon-translate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-translate-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-translate/packages/amazon-translate-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-translate-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/2023/05/amazon-translate-document-translation/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: other
  href: https://artifacts.apis.io/amazon-translate/capabilities/amazon-translate-capability-edges.yml
  title: Amazon Translate Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-translate-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-translate/plans/amazon-translate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-translate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-translate/rate-limits/amazon-translate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-translate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-translate/finops/amazon-translate-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-translate-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-translate/overview
- group: agent
  href: https://artifacts.apis.io/amazon-translate/agentic-access/amazon-translate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-translate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-translate/security/amazon-translate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-translate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-translate/security/amazon-translate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-translate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-translate/security/amazon-translate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-translate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-translate/authentication/amazon-translate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-translate-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/translate/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/translate/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/translate/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-translate
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-translate/terms/amazon-translate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-translate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-translate/eligibility/amazon-translate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-translate-eligibility.yml
created: '2024-01-15'
description: Amazon Translate is a neural machine translation service that delivers fast, high-quality, affordable, and customizable language translation for applications and content.
examples:
- key_count: 2
  name: Amazon Translate Example
  slug: amazon-translate-example
features:
- description: Automate operational tasks with Amazon Translate.
  name: Automation
- description: Programmatic access to Amazon Translate resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Translate Finops
  primary_unit: million characters
  service_category: ''
  slug: amazon-translate-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: CreateParallelDataRequest
  property_count: 6
  slug: amazon-translate-create-parallel-data-request
- name: CreateParallelDataResponse
  property_count: 2
  slug: amazon-translate-create-parallel-data-response
- name: GetParallelDataResponse
  property_count: 4
  slug: amazon-translate-get-parallel-data-response
- name: Amazon Translate Translation Job
  property_count: 12
  slug: amazon-translate-job
- name: ListLanguagesRequest
  property_count: 3
  slug: amazon-translate-list-languages-request
- name: ListLanguagesResponse
  property_count: 3
  slug: amazon-translate-list-languages-response
- name: ListParallelDataResponse
  property_count: 2
  slug: amazon-translate-list-parallel-data-response
- name: Tag
  property_count: 2
  slug: amazon-translate-tag
- name: TranslateDocumentRequest
  property_count: 5
  slug: amazon-translate-translate-document-request
- name: TranslateDocumentResponse
  property_count: 5
  slug: amazon-translate-translate-document-response
- name: TranslateTextRequest
  property_count: 5
  slug: amazon-translate-translate-text-request
- name: TranslateTextResponse
  property_count: 5
  slug: amazon-translate-translate-text-response
- name: UpdateParallelDataRequest
  property_count: 4
  slug: amazon-translate-update-parallel-data-request
- name: UpdateParallelDataResponse
  property_count: 4
  slug: amazon-translate-update-parallel-data-response
json_structures:
- name: Amazon Translate Job Structure
  property_count: 0
  slug: amazon-translate-job-structure
- name: Amazon Translate Tag Structure
  property_count: 0
  slug: amazon-translate-tag-structure
jsonld:
- class_count: 7
  name: Amazon Translate Context
  property_count: 5
  slug: amazon-translate-context
layout: provider
modified: '2026-05-19'
name: Amazon Translate
nav: Providers
network: true
overview: 'Amazon Translate is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Batch Translation API, Terminology API, Translation API, and 2 more. Tagged areas include Amazon Web Services, Language Processing, Localization, Machine Translation, and Natural Language Processing.


  The Amazon Translate catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Translate''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 46 more developer resources.'
plans:
- name: Amazon Translate Plans Pricing
  plan_count: 6
  slug: amazon-translate-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 16
  name: Amazon Translate Rate Limits
  slug: amazon-translate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Translate — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-translate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Translate API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-translate-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Translate API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-translate-spectral-rules
score:
  band: exemplar
  composite: 75.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.91
  coverage:
    artifact_dirs: 44
    catalog_earned: 88.0
    catalog_earned_first_party: 24.0
    catalog_gap: 27.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 70.9
    discoverability: 82.1
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-translate/amazon-translate-2026-06-20T171839.png
security:
- kind: authentication
  name: Amazon Translate Authentication
  slug: amazon-translate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Translate Domain Security
  slug: amazon-translate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Translate Vulnerability Disclosure
  slug: amazon-translate-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Translate Trust Center
  slug: amazon-translate-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-translate
tags:
- Amazon Web Services
- Language Processing
- Localization
- Machine Translation
- Natural Language Processing
- Translation
use_cases:
- description: Use Amazon Translate to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/translate/
---
