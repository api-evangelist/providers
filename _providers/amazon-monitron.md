---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Amazon Monitron Agentic Access
  operation_count: 12
  slug: amazon-monitron-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 3
apis:
- baseURL: https://monitron.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ProjectAdmins API from Amazon Monitron — 2 operation(s) for projectadmins.
  name: Amazon Monitron ProjectAdmins API
  phrasing_intents:
  - id: ListProjectAdminUsers
    intent: List admins of a Monitron project
    question: Who are the administrators of my Monitron project?
  - id: AssociateProjectAdminUser
    intent: Add an admin to a Monitron project
    question: How do I make a user an administrator of a Monitron project?
  - id: DisassociateProjectAdminUser
    intent: Remove an admin from a Monitron project
    question: How do I remove an administrator from a Monitron project?
  - id: GetProjectAdminUser
    intent: Get a Monitron project admin
    question: What are the details of one admin on a Monitron project?
  phrasing_ops: 4
  slug: amazon-monitron-projectadmins-api
- baseURL: https://monitron.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Projects API from Amazon Monitron — 2 operation(s) for projects.
  name: Amazon Monitron Projects API
  phrasing_intents:
  - id: ListProjects
    intent: List Monitron projects
    question: Which Monitron projects exist in my AWS account?
  - id: CreateProject
    intent: Create a Monitron project
    question: How do I create a new Monitron project?
  - id: DeleteProject
    intent: Delete a Monitron project
    question: How do I delete a Monitron project?
  - id: GetProject
    intent: Get a Monitron project
    question: What are the details of one Monitron project?
  - id: UpdateProject
    intent: Update a Monitron project's KMS key
    question: Can I change the KMS key used to encrypt an existing project?
  phrasing_ops: 5
  slug: amazon-monitron-projects-api
- baseURL: https://monitron.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Monitron — 1 operation(s) for tags.
  name: Amazon Monitron Tags API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from a Monitron resource
    question: How do I remove a tag from a Monitron device?
  - id: ListTagsForResource
    intent: List tags on a Monitron resource
    question: Which tags are attached to my Monitron device?
  - id: TagResource
    intent: Add tags to a Monitron resource
    question: How do I tag a Monitron device with a name and environment?
  phrasing_ops: 3
  slug: amazon-monitron-tags-api
artifact_total: 50
collections:
- collection_type: postman
  name: Amazon Monitron ProjectAdmins API
  slug: postman-amazon-monitron-projectadmins-api
- collection_type: postman
  name: Amazon Monitron ProjectAdmins Projects API
  slug: postman-amazon-monitron-projects-api
- collection_type: postman
  name: Amazon Monitron ProjectAdmins Tags API
  slug: postman-amazon-monitron-tags-api
- collection_type: open
  name: Amazon Monitron ProjectAdmins API
  slug: open-amazon-monitron-projectadmins-api
- collection_type: open
  name: Amazon Monitron ProjectAdmins Projects API
  slug: open-amazon-monitron-projects-api
- collection_type: open
  name: Amazon Monitron ProjectAdmins Tags API
  slug: open-amazon-monitron-tags-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-monitron/rules/amazon-monitron-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-monitron-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/rules/amazon-monitron-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-monitron-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/rules/amazon-monitron-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-monitron-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/json-ld/amazon-monitron-monitron-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-monitron-monitron-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-monitron/json-ld/amazon-monitron-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-monitron-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-monitron/vocabulary/amazon-monitron-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-monitron-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/data-model/amazon-monitron-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-monitron-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  href: https://artifacts.apis.io/amazon-monitron/lifecycle/amazon-monitron-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-monitron-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/lifecycle/amazon-monitron-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-monitron-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/errors/amazon-monitron-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-monitron-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/conformance/amazon-monitron-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-monitron-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-monitron/llms/amazon-monitron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-monitron-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-monitron/well-known/amazon-monitron-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-monitron-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-monitron/well-known/amazon-monitron-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-monitron-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-monitron/hosts/amazon-monitron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-monitron-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-monitron/vendors/amazon-monitron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-monitron-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/monitron/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-monitron/rate-limits/amazon-monitron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-monitron-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-monitron/finops/amazon-monitron-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-monitron-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-monitron/plans/amazon-monitron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-monitron-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/monitron/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-monitron/overview
- group: agent
  href: https://artifacts.apis.io/amazon-monitron/agentic-access/amazon-monitron-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-monitron-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-monitron/security/amazon-monitron-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-monitron-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-monitron/security/amazon-monitron-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-monitron-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-monitron/security/amazon-monitron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-monitron-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-monitron/authentication/amazon-monitron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-monitron-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/monitron/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/monitron/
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
  url: https://aws.amazon.com/blogs/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/monitron/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-monitron/rules/amazon-monitron-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-monitron-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-monitron/vocabulary/amazon-monitron-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-monitron-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-monitron/terms/amazon-monitron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-monitron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-monitron/privacy/amazon-monitron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-monitron-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/amazon-monitron/ai-preferences/amazon-monitron-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-monitron-ai-preferences.yml
created: '2026-03-16'
description: Amazon Monitron is an end-to-end system that uses machine learning to detect abnormal behavior in industrial machinery. It includes sensors, a gateway, and the Monitron mobile app to enable predictive maintenance and reduce unplanned downtime.
examples:
- key_count: 4
  name: Monitron Api Create Project Request Example
  slug: monitron-api-create-project-request-example
- key_count: 2
  name: Monitron Api List Projects Response Example
  slug: monitron-api-list-projects-response-example
- key_count: 5
  name: Monitron Api Project Example
  slug: monitron-api-project-example
- key_count: 2
  name: Monitron Api Tag Example
  slug: monitron-api-tag-example
features:
- description: Machine learning models trained on industrial machinery data to detect abnormal behavior automatically.
  name: ML-Based Anomaly Detection
- description: Organize machine monitoring deployments into projects with access control.
  name: Project Management
- description: Integrated hardware sensors, gateway, cloud processing, and mobile app in one solution.
  name: End-to-End System
- description: Identify potential equipment failures before they occur to schedule proactive maintenance.
  name: Predictive Maintenance
- description: Manage project administrators and user associations with fine-grained permissions.
  name: User Access Control
finops:
- has_sources: true
  method: derived
  name: Amazon Monitron Finops
  primary_unit: pack of 5 sensors
  service_category: ''
  slug: amazon-monitron-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-monitron.png
integrations:
- description: Monitron gateway connects to the cloud via AWS IoT Core.
  name: AWS IoT Core
- description: Stream Monitron measurement data to Kinesis for real-time analytics.
  name: Amazon Kinesis
- description: Export historical sensor data to S3 for long-term analysis.
  name: Amazon S3
- description: Control API access and project permissions with IAM policies.
  name: AWS IAM
json_schemas:
- name: CreateProjectRequest
  property_count: 4
  slug: amazon-monitron-create-project-request
- name: ListProjectsResponse
  property_count: 2
  slug: amazon-monitron-list-projects-response
- name: Project
  property_count: 5
  slug: amazon-monitron-project
- name: CreateProjectRequest
  property_count: 4
  slug: monitron-api-create-project-request
- name: ListProjectsResponse
  property_count: 2
  slug: monitron-api-list-projects-response
- name: Project
  property_count: 5
  slug: monitron-api-project
- name: Tag
  property_count: 2
  slug: monitron-api-tag
json_structures:
- name: Monitron Api Create Project Request Structure
  property_count: 4
  slug: monitron-api-create-project-request-structure
- name: Monitron Api List Projects Response Structure
  property_count: 2
  slug: monitron-api-list-projects-response-structure
- name: Monitron Api Project Structure
  property_count: 5
  slug: monitron-api-project-structure
- name: Monitron Api Tag Structure
  property_count: 2
  slug: monitron-api-tag-structure
jsonld:
- class_count: 3
  name: Amazon Monitron Context
  property_count: 10
  slug: amazon-monitron-context
- class_count: 6
  name: Amazon Monitron Monitron Api Context
  property_count: 10
  slug: amazon-monitron-monitron-api-context
layout: provider
modified: '2026-09-16'
name: Amazon Monitron
nav: Providers
network: true
overview: 'Amazon Monitron is listed with 3 APIs on the [APIs.io](https://apis.io/) network: ProjectAdmins API, Projects API, and Tags API. Tagged areas include Amazon Web Services, Industrial IoT, Predictive Maintenance, Monitoring, and Machine Learning.


  The Amazon Monitron catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Monitron''s developer surface includes signup flow, getting-started guide, pricing, authentication, developer portal, documentation, support, and 41 more developer resources.'
plans:
- name: Amazon Monitron Plans Pricing
  plan_count: 6
  slug: amazon-monitron-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Amazon Monitron Rate Limits
  slug: amazon-monitron-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Monitron — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-monitron-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Amazon Monitron API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: amazon-monitron-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Monitron API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 5
    warn: 12
  slug: amazon-monitron-spectral-rules
score:
  band: strong
  composite: 58.8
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
    base: 56.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.85
  coverage:
    artifact_dirs: 38
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 34.6
    developer_ergonomics: 57.0
    discoverability: 91.1
    operational_transparency: 42.9
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/amazon-monitron/amazon-monitron-2026-06-20T171745.png
security:
- kind: authentication
  name: Amazon Monitron Authentication
  slug: amazon-monitron-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Monitron Domain Security
  slug: amazon-monitron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Monitron Vulnerability Disclosure
  slug: amazon-monitron-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Monitron Trust Center
  slug: amazon-monitron-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-monitron
tags:
- Amazon Web Services
- Industrial IoT
- Predictive Maintenance
- Monitoring
- Machine Learning
use_cases:
- description: Monitor motors, pumps, fans, and compressors for early signs of failure.
  name: Industrial Equipment Monitoring
- description: Build data-driven maintenance schedules based on actual equipment health.
  name: Predictive Maintenance Programs
- description: Reduce unplanned production downtime by catching issues before equipment fails.
  name: Downtime Reduction
- description: Deploy sensors across entire manufacturing facilities for comprehensive asset health.
  name: Plant-Wide Monitoring
website: https://aws.amazon.com/monitron/
---
