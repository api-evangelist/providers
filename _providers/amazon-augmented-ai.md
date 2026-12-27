---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Amazon Augmented AI Agentic Access
  operation_count: 5
  slug: amazon-augmented-ai-agentic-access
  summary_line: 5 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://a2i-runtime.sagemaker.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing human review loops
  name: Amazon Augmented AI Human Loops API
  slug: amazon-augmented-ai-human-loops-api
artifact_total: 75
collections:
- collection_type: open
  name: Amazon Augmented AI (A2I) Human Loops API
  slug: open-amazon-augmented-ai-human-loops-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-augmented-ai/rate-limits/amazon-augmented-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-augmented-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/rules/amazon-augmented-ai-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-augmented-ai-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/rules/amazon-augmented-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-augmented-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/rules/amazon-augmented-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-augmented-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/json-ld/amazon-augmented-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-augmented-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/vocabulary/amazon-augmented-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-augmented-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/data-model/amazon-augmented-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-augmented-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-augmented-ai/conventions/amazon-augmented-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-augmented-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/amazon-augmented-ai/hosts/amazon-augmented-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-augmented-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-augmented-ai/vendors/amazon-augmented-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-augmented-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-augmented-ai/packages/amazon-augmented-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-augmented-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: docs
  title: ''
  type: Documentation
  url: https://developer.amazon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-augmented-ai/security/amazon-augmented-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-augmented-ai-trust-center.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/pricing/?nc2=h_pr_hub
- group: commercial
  href: https://artifacts.apis.io/amazon-augmented-ai/plans/amazon-augmented-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-augmented-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-augmented-ai/capabilities/amazon-augmented-ai-capability-edges.yml
  title: Amazon Augmented AI Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-augmented-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/augmented-ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-use-augmented-ai-a2i-human-review-loops.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/augmented-ai/2019-11-07/APIReference/Welcome.html
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/augmented-ai/faqs/
- group: agent
  href: https://artifacts.apis.io/amazon-augmented-ai/mcp/amazon-augmented-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-augmented-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-augmented-ai/overlays/amazon-augmented-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-augmented-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-augmented-ai/agentic-access/amazon-augmented-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-augmented-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-augmented-ai/security/amazon-augmented-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-augmented-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-augmented-ai/security/amazon-augmented-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-augmented-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-augmented-ai/authentication/amazon-augmented-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-augmented-ai-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-augmented-ai/packages/amazon-augmented-ai-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-augmented-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-augmented-ai/llms/amazon-augmented-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-augmented-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-augmented-ai/well-known/amazon-augmented-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-augmented-ai-well-known.yml
created: '2026-03-16'
description: Amazon Augmented AI (Amazon A2I) is a machine learning service that makes it easy to build the workflows required for human review of ML predictions. Amazon A2I brings human review to all developers, removing the undifferentiated heavy lifting associated with building human review systems or managing large numbers of human reviewers.
examples:
- key_count: 3
  name: A2I Data Attributes Example
  slug: a2i-data-attributes-example
- key_count: 3
  name: A2I Delete Human Loop Response Example
  slug: a2i-delete-human-loop-response-example
- key_count: 3
  name: A2I Describe Human Loop Response Example
  slug: a2i-describe-human-loop-response-example
- key_count: 3
  name: A2I Human Loop Activation Results Example
  slug: a2i-human-loop-activation-results-example
- key_count: 3
  name: A2I Human Loop Input Example
  slug: a2i-human-loop-input-example
- key_count: 3
  name: A2I Human Loop Output Example
  slug: a2i-human-loop-output-example
- key_count: 3
  name: A2I Human Loop Summary Example
  slug: a2i-human-loop-summary-example
- key_count: 3
  name: A2I List Human Loops Response Example
  slug: a2i-list-human-loops-response-example
- key_count: 3
  name: A2I Start Human Loop Request Example
  slug: a2i-start-human-loop-request-example
- key_count: 3
  name: A2I Start Human Loop Response Example
  slug: a2i-start-human-loop-response-example
- key_count: 3
  name: A2I Stop Human Loop Request Example
  slug: a2i-stop-human-loop-request-example
- key_count: 3
  name: A2I Stop Human Loop Response Example
  slug: a2i-stop-human-loop-response-example
features:
- Human review integration for Amazon Rekognition and Amazon Textract
- Custom flow definitions for any ML use case
- Built-in worker task templates for common review tasks
- Integration with Amazon SageMaker Ground Truth for workforce management
- Private, vendor, and Amazon Mechanical Turk workforce support
- Automatic routing based on ML confidence scores
- Audit trail with evidence of human review decisions
- Scalable workforce management across thousands of reviewers
- Pre-built UI templates for image and text review tasks
- Compliance support with PII content classifiers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-augmented-ai.png
integrations:
- Amazon SageMaker
- Amazon Rekognition
- Amazon Textract
- Amazon S3
- Amazon SageMaker Ground Truth
- Amazon Mechanical Turk
- AWS IAM
- Amazon CloudWatch
- AWS Lambda
- Amazon SNS
json_schemas:
- name: DataAttributes
  property_count: 0
  slug: a2i-data-attributes
- name: DeleteHumanLoopResponse
  property_count: 0
  slug: a2i-delete-human-loop-response
- name: DescribeHumanLoopResponse
  property_count: 0
  slug: a2i-describe-human-loop-response
- name: HumanLoopActivationResults
  property_count: 0
  slug: a2i-human-loop-activation-results
- name: HumanLoopInput
  property_count: 0
  slug: a2i-human-loop-input
- name: HumanLoopOutput
  property_count: 0
  slug: a2i-human-loop-output
- name: HumanLoopSummary
  property_count: 0
  slug: a2i-human-loop-summary
- name: ListHumanLoopsResponse
  property_count: 0
  slug: a2i-list-human-loops-response
- name: StartHumanLoopRequest
  property_count: 0
  slug: a2i-start-human-loop-request
- name: StartHumanLoopResponse
  property_count: 0
  slug: a2i-start-human-loop-response
- name: StopHumanLoopRequest
  property_count: 0
  slug: a2i-stop-human-loop-request
- name: StopHumanLoopResponse
  property_count: 0
  slug: a2i-stop-human-loop-response
json_structures:
- name: A2I Data Attributes Structure
  property_count: 0
  slug: a2i-data-attributes-structure
- name: A2I Delete Human Loop Response Structure
  property_count: 0
  slug: a2i-delete-human-loop-response-structure
- name: A2I Describe Human Loop Response Structure
  property_count: 0
  slug: a2i-describe-human-loop-response-structure
- name: A2I Human Loop Activation Results Structure
  property_count: 0
  slug: a2i-human-loop-activation-results-structure
- name: A2I Human Loop Input Structure
  property_count: 0
  slug: a2i-human-loop-input-structure
- name: A2I Human Loop Output Structure
  property_count: 0
  slug: a2i-human-loop-output-structure
- name: A2I Human Loop Summary Structure
  property_count: 0
  slug: a2i-human-loop-summary-structure
- name: A2I List Human Loops Response Structure
  property_count: 0
  slug: a2i-list-human-loops-response-structure
- name: A2I Start Human Loop Request Structure
  property_count: 0
  slug: a2i-start-human-loop-request-structure
- name: A2I Start Human Loop Response Structure
  property_count: 0
  slug: a2i-start-human-loop-response-structure
- name: A2I Stop Human Loop Request Structure
  property_count: 0
  slug: a2i-stop-human-loop-request-structure
- name: A2I Stop Human Loop Response Structure
  property_count: 0
  slug: a2i-stop-human-loop-response-structure
jsonld:
- class_count: 4
  name: Amazon Augmented Ai Context
  property_count: 0
  slug: amazon-augmented-ai-context
layout: provider
modified: '2026-09-16'
name: Amazon Augmented AI
nav: Providers
network: true
overview: 'Amazon Augmented AI is listed with 1 API on the [APIs.io](https://apis.io/) network: Human Loops API. Tagged areas include Amazon Augmented AI, Human-in-the-loop, Machine Learning, AI Review, and Amazon Web Services.


  The Amazon Augmented AI catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Augmented AI''s developer surface includes support, signup flow, sandbox, getting-started guide, documentation, pricing, API reference, and 34 more developer resources.'
plans:
- name: Amazon Augmented AI Plans Pricing
  plan_count: 0
  slug: amazon-augmented-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Amazon Augmented AI Rate Limits
  slug: amazon-augmented-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Augmented AI — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-augmented-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Amazon Augmented AI API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: amazon-augmented-ai-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Amazon Augmented AI API Rules
  rule_count: 18
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 11
  slug: amazon-augmented-ai-spectral-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.5
    catalog_earned_first_party: 12.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 80.7
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-augmented-ai/amazon-augmented-ai-2026-07-25T195931.png
security:
- kind: authentication
  name: Amazon Augmented AI Authentication
  slug: amazon-augmented-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Augmented AI Domain Security
  slug: amazon-augmented-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Augmented AI Vulnerability Disclosure
  slug: amazon-augmented-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Augmented AI Trust Center
  slug: amazon-augmented-ai-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-augmented-ai
tags:
- Amazon Augmented AI
- Human-in-the-loop
- Machine Learning
- AI Review
- Amazon Web Services
use_cases:
- Review low-confidence document text extraction results
- Validate image classification predictions before deployment
- Moderate user-generated content with human reviewers
- Ensure accuracy of medical record processing
- Verify identity document data extraction results
- Build training datasets with human-verified labels
website: https://aws.amazon.com/augmented-ai/
---
