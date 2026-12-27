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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Amazon Serverless Application Repository Agentic Access
  operation_count: 14
  slug: amazon-serverless-application-repository-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 5
apis:
- baseURL: https://serverlessrepo.{region}.amazonaws.com
  baseurl_source: declared
  description: Serverless application management
  name: Amazon Serverless Application Repository Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Publish a new application
    question: How do I publish a new serverless application to the application repository?
  - id: ListApplications
    intent: List my published applications
    question: Which serverless applications have I published to the serverless application repository?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I delete an application I no longer publish?
  - id: GetApplication
    intent: Get an application
    question: How do I view the details of one application I published?
  - id: UpdateApplication
    intent: Update an application's details
    question: How do I change the description or homepage of an application I already published?
  phrasing_ops: 5
  slug: amazon-serverless-application-repository-applications-api
- baseURL: https://serverlessrepo.{region}.amazonaws.com
  baseurl_source: declared
  description: CloudFormation changeset management
  name: Amazon Serverless Application Repository Changesets API
  phrasing_intents:
  - id: CreateCloudFormationChangeSet
    intent: Create a CloudFormation change set for an application
    question: How do I preview what a serverless application will change in my account before deploying it?
  phrasing_ops: 1
  slug: amazon-serverless-application-repository-changesets-api
- baseURL: https://serverlessrepo.{region}.amazonaws.com
  baseurl_source: declared
  description: Application policy management
  name: Amazon Serverless Application Repository Policies API
  phrasing_intents:
  - id: GetApplicationPolicy
    intent: Get an application's permission policy
    question: What permissions are granted on a shared application?
  - id: PutApplicationPolicy
    intent: Set an application's permission policy
    question: How do I share an application by setting its policy?
  phrasing_ops: 2
  slug: amazon-serverless-application-repository-policies-api
- baseURL: https://serverlessrepo.{region}.amazonaws.com
  baseurl_source: declared
  description: Application version management
  name: Amazon Serverless Application Repository Versions API
  phrasing_intents:
  - id: CreateApplicationVersion
    intent: Publish a new version of an application
    question: How do I publish a new semantic version of my application?
  - id: ListApplicationVersions
    intent: List versions of an application
    question: What versions exist for my application?
  phrasing_ops: 2
  slug: amazon-serverless-application-repository-versions-api
- baseURL: https://serverlessrepo.{region}.amazonaws.com
  baseurl_source: declared
  description: The Serverless Application Repository Operations API from Amazon Serverless Application Repository — 4 operation(s) for serverless application repository operations.
  name: Amazon Serverless Application Repository Serverless Application Repository Operations API
  phrasing_intents:
  - id: CreateCloudFormationTemplate
    intent: Create a CloudFormation template for an application
    question: How do I generate a CloudFormation template for a serverless application?
  - id: GetCloudFormationTemplate
    intent: Get a CloudFormation template for an application
    question: Can I fetch the CloudFormation template a template creation returned?
  - id: ListApplicationDependencies
    intent: List nested applications in an application
    question: Which applications are nested inside a given application?
  - id: UnshareApplication
    intent: Unshare an application from an organization
    question: How do I stop sharing an application with an organization?
  phrasing_ops: 4
  slug: amazon-serverless-application-repository-operations-api
arazzos:
- description: List owned applications, inspect the first one in detail, and enumerate its published versions.
  name: AWS SAR Browse And Inspect Applications
  slug: amazon-serverless-application-repository-browse-applications-workflow
- description: Confirm an application exists by reading it, then delete it to decommission it.
  name: AWS SAR Decommission Application
  slug: amazon-serverless-application-repository-decommission-application-workflow
- description: Publish an application version, then create a CloudFormation change set to deploy it into a stack.
  name: AWS SAR Deploy Application Via Change Set
  slug: amazon-serverless-application-repository-deploy-via-change-set-workflow
- description: Create an application, publish a version, grant deploy permissions, and create a deploy change set.
  name: AWS SAR Provision And Share Application
  slug: amazon-serverless-application-repository-provision-and-share-workflow
- description: Create a new serverless application, add a version to it, then confirm the published result.
  name: AWS SAR Publish Application
  slug: amazon-serverless-application-repository-publish-application-workflow
- description: Create an application and publish two sequential semantic versions, then list all versions.
  name: AWS SAR Publish Multiple Versions
  slug: amazon-serverless-application-repository-publish-multiple-versions-workflow
- description: Create an application, attach a sharing permission policy to it, then read the policy back.
  name: AWS SAR Set Application Policy
  slug: amazon-serverless-application-repository-set-application-policy-workflow
- description: Read an application, update its descriptive metadata, then read it back to confirm the changes.
  name: AWS SAR Update Application Metadata
  slug: amazon-serverless-application-repository-update-application-metadata-workflow
artifact_total: 71
collections:
- collection_type: postman
  name: Amazon Serverless Application Repository API
  slug: postman-amazon-serverless-application-repository
- collection_type: open
  name: Amazon Serverless Application Repository Applications API
  slug: open-amazon-serverless-application-repository-applications-api
- collection_type: open
  name: Amazon Serverless Application Repository Applications Changesets API
  slug: open-amazon-serverless-application-repository-changesets-api
- collection_type: open
  name: Amazon Serverless Application Repository Applications Policies API
  slug: open-amazon-serverless-application-repository-policies-api
- collection_type: open
  name: Amazon Serverless Application Repository Applications Versions API
  slug: open-amazon-serverless-application-repository-versions-api
- collection_type: open
  name: Amazon Serverless Application Repository API
  slug: open-amazon-serverless-application-repository
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/serverlessrepo/latest/devguide/serverlessrepo-quick-start.html
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/rules/amazon-serverless-application-repository-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-serverless-application-repository-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/rules/amazon-serverless-application-repository-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-serverless-application-repository-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/rules/amazon-serverless-application-repository-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-serverless-application-repository-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/vocabulary/amazon-serverless-application-repository-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-serverless-application-repository-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/data-model/amazon-serverless-application-repository-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-serverless-application-repository-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/cli/amazon-serverless-application-repository-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-serverless-application-repository-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/conventions/amazon-serverless-application-repository-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-serverless-application-repository-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/errors/amazon-serverless-application-repository-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-serverless-application-repository-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/conformance/amazon-serverless-application-repository-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-serverless-application-repository-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-serverless-application-repository/llms/amazon-serverless-application-repository-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-serverless-application-repository-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/well-known/amazon-serverless-application-repository-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-serverless-application-repository-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/well-known/amazon-serverless-application-repository-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-serverless-application-repository-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-serverless-application-repository/well-known/amazon-serverless-application-repository-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-serverless-application-repository-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-serverless-application-repository/hosts/amazon-serverless-application-repository-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-serverless-application-repository-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-serverless-application-repository/vendors/amazon-serverless-application-repository-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-serverless-application-repository-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/packages/amazon-serverless-application-repository-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-serverless-application-repository-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/packages/amazon-serverless-application-repository-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-serverless-application-repository-packages.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-serverless-application-repository/plans/amazon-serverless-application-repository-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-serverless-application-repository-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-serverless-application-repository/rate-limits/amazon-serverless-application-repository-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-serverless-application-repository-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-serverless-application-repository/finops/amazon-serverless-application-repository-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-serverless-application-repository-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/serverless/serverlessrepo/
- group: agent
  href: https://artifacts.apis.io/amazon-serverless-application-repository/agentic-access/amazon-serverless-application-repository-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-serverless-application-repository-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/security/amazon-serverless-application-repository-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-serverless-application-repository-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/security/amazon-serverless-application-repository-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-serverless-application-repository-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/security/amazon-serverless-application-repository-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-serverless-application-repository-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-serverless-application-repository/authentication/amazon-serverless-application-repository-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-serverless-application-repository-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-serverless-application-repository/overview
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-browse-applications-workflow.yml
  title: AWS SAR Browse And Inspect Applications
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-browse-applications-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-decommission-application-workflow.yml
  title: AWS SAR Decommission Application
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-decommission-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-deploy-via-change-set-workflow.yml
  title: AWS SAR Deploy Application Via Change Set
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-deploy-via-change-set-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-provision-and-share-workflow.yml
  title: AWS SAR Provision And Share Application
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-provision-and-share-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-publish-application-workflow.yml
  title: AWS SAR Publish Application
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-publish-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-publish-multiple-versions-workflow.yml
  title: AWS SAR Publish Multiple Versions
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-publish-multiple-versions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-set-application-policy-workflow.yml
  title: AWS SAR Set Application Policy
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-set-application-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/arazzo/amazon-serverless-application-repository-update-application-metadata-workflow.yml
  title: AWS SAR Update Application Metadata
  type: Arazzo
  url: arazzo/amazon-serverless-application-repository-update-application-metadata-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/serverless/serverlessrepo/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/serverlessrepo/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/serverlessrepo/latest/devguide/appendix-api-reference.html
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/serverlessrepo/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/serverless/serverlessrepo/faqs/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/serverless-application-repository
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/rules/amazon-serverless-application-repository-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-serverless-application-repository-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/vocabulary/amazon-serverless-application-repository-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-serverless-application-repository-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-ld/amazon-serverless-application-repository-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-serverless-application-repository-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-schema/amazon-serverless-application-repository-application-policy-statement-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-serverless-application-repository-application-policy-statement-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-schema/amazon-serverless-application-repository-application-summary-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-serverless-application-repository-application-summary-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-structure/amazon-serverless-application-repository-application-policy-statement-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-serverless-application-repository-application-policy-statement-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-structure/amazon-serverless-application-repository-application-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-serverless-application-repository-application-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-structure/amazon-serverless-application-repository-application-summary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-serverless-application-repository-application-summary-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-serverless-application-repository/json-structure/amazon-serverless-application-repository-version-summary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-serverless-application-repository-version-summary-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/examples/amazon-serverless-application-repository-application-example.json
  title: ''
  type: Examples
  url: examples/amazon-serverless-application-repository-application-example.json
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/examples/amazon-serverless-application-repository-application-policy-statement-example.json
  title: ''
  type: Examples
  url: examples/amazon-serverless-application-repository-application-policy-statement-example.json
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/examples/amazon-serverless-application-repository-application-summary-example.json
  title: ''
  type: Examples
  url: examples/amazon-serverless-application-repository-application-summary-example.json
- group: build
  href: https://artifacts.apis.io/amazon-serverless-application-repository/examples/amazon-serverless-application-repository-version-summary-example.json
  title: ''
  type: Examples
  url: examples/amazon-serverless-application-repository-version-summary-example.json
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-serverless-application-repository/terms/amazon-serverless-application-repository-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-serverless-application-repository-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-serverless-application-repository/eligibility/amazon-serverless-application-repository-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-serverless-application-repository-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-serverless-application-repository/ai-preferences/amazon-serverless-application-repository-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-serverless-application-repository-ai-preferences.yml
created: '2026-03-16'
description: The AWS Serverless Application Repository enables teams, organizations, and individual developers to find, deploy, and publish serverless applications. It enables you to quickly deploy code samples, components, and complete applications for common use cases such as web and mobile backends, data processing, and IoT applications using AWS SAM templates.
examples:
- key_count: 11
  name: Amazon Serverless Application Repository Application Example
  slug: amazon-serverless-application-repository-application-example
- key_count: 3
  name: Amazon Serverless Application Repository Application Policy Statement Example
  slug: amazon-serverless-application-repository-application-policy-statement-example
- key_count: 6
  name: Amazon Serverless Application Repository Application Summary Example
  slug: amazon-serverless-application-repository-application-summary-example
- key_count: 4
  name: Amazon Serverless Application Repository Version Summary Example
  slug: amazon-serverless-application-repository-version-summary-example
features:
- description: Deploy pre-built serverless applications with a single click from the SAR console.
  name: One-Click Deployment
- description: Publish applications as AWS SAM templates with full CloudFormation resource support.
  name: SAM Template Support
- description: Manage multiple application versions using semantic versioning for controlled updates.
  name: Semantic Versioning
- description: Share applications publicly to the entire AWS community or privately within your organization.
  name: Public and Private Sharing
- description: Compose complex serverless architectures using nested SAM application references.
  name: Nested Applications
- description: Control who can deploy your application using resource-based policies.
  name: Policy Sharing
- description: Attach open source licenses to applications using SPDX license identifiers.
  name: License Management
- description: Deploy applications through CloudFormation changesets for full infrastructure-as-code support.
  name: CloudFormation Integration
finops:
- has_sources: false
  method: generated
  name: Amazon Serverless Application Repository Finops
  primary_unit: request
  service_category: API
  slug: amazon-serverless-application-repository-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-serverless-application-repository.png
integrations:
- description: Native integration with the AWS Serverless Application Model for packaging and publishing.
  name: AWS SAM
- description: Applications are deployed via CloudFormation change sets for full IaC integration.
  name: AWS CloudFormation
- description: The primary compute runtime for all SAR-deployed serverless applications.
  name: AWS Lambda
- description: Commonly bundled with SAR applications for HTTP API exposure.
  name: Amazon API Gateway
- description: Automate SAR application publishing as part of CI/CD pipelines.
  name: AWS CodePipeline
- description: Third-party Serverless Framework plugins support SAR publishing workflows.
  name: AWS Serverless Framework
- description: Frequently included as a data store in SAR application templates.
  name: Amazon DynamoDB
- description: Used for hosting static content and storing SAR application artifacts.
  name: Amazon S3
json_schemas:
- name: ApplicationPolicyStatement
  property_count: 3
  slug: amazon-serverless-application-repository-application-policy-statement
- name: Application
  property_count: 11
  slug: amazon-serverless-application-repository-application
- name: ApplicationSummary
  property_count: 6
  slug: amazon-serverless-application-repository-application-summary
- name: CreateCloudFormationTemplateResponse
  property_count: 7
  slug: amazon-serverless-application-repository-create-cloud-formation-template-response
- name: GetCloudFormationTemplateRequest
  property_count: 2
  slug: amazon-serverless-application-repository-get-cloud-formation-template-request
- name: GetCloudFormationTemplateResponse
  property_count: 7
  slug: amazon-serverless-application-repository-get-cloud-formation-template-response
- name: ListApplicationDependenciesRequest
  property_count: 4
  slug: amazon-serverless-application-repository-list-application-dependencies-request
- name: ListApplicationDependenciesResponse
  property_count: 2
  slug: amazon-serverless-application-repository-list-application-dependencies-response
- name: UnshareApplicationRequest
  property_count: 2
  slug: amazon-serverless-application-repository-unshare-application-request
- name: VersionSummary
  property_count: 4
  slug: amazon-serverless-application-repository-version-summary
json_structures:
- name: Amazon Serverless Application Repository Application Policy Statement Structure
  property_count: 3
  slug: amazon-serverless-application-repository-application-policy-statement-structure
- name: Amazon Serverless Application Repository Application Structure
  property_count: 11
  slug: amazon-serverless-application-repository-application-structure
- name: Amazon Serverless Application Repository Application Summary Structure
  property_count: 6
  slug: amazon-serverless-application-repository-application-summary-structure
- name: Amazon Serverless Application Repository Version Summary Structure
  property_count: 4
  slug: amazon-serverless-application-repository-version-summary-structure
jsonld:
- class_count: 7
  name: Amazon Serverless Application Repository Context
  property_count: 13
  slug: amazon-serverless-application-repository-context
layout: provider
modified: '2026-09-16'
name: Amazon Serverless Application Repository
nav: Providers
network: true
overview: 'Amazon Serverless Application Repository is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Applications API, Changesets API, Policies API, and 2 more. Tagged areas include Application Repository, Amazon Web Services, Lambda, SAM, and Serverless.


  The Amazon Serverless Application Repository catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Serverless Application Repository''s developer surface includes getting-started guide, CLI, signup flow, authentication, developer portal, documentation, API reference, and 64 more developer resources.'
plans:
- name: Amazon Serverless Application Repository Plans Pricing
  plan_count: 3
  slug: amazon-serverless-application-repository-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Amazon Serverless Application Repository Rate Limits
  slug: amazon-serverless-application-repository-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Serverless Application Repository — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-serverless-application-repository-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Serverless Application Repository API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-serverless-application-repository-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Serverless Application Repository API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 14
  slug: amazon-serverless-application-repository-spectral-rules
score:
  band: exemplar
  composite: 71.7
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
    base: 69.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.75
  coverage:
    artifact_dirs: 42
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 88.9
    developer_ergonomics: 77.9
    discoverability: 91.1
    operational_transparency: 57.1
  previous_composite: 71.7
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
screenshot: https://apis.io/screenshots/amazon-serverless-application-repository/amazon-serverless-application-repository-2026-06-20T171819.png
security:
- kind: authentication
  name: Amazon Serverless Application Repository Authentication
  slug: amazon-serverless-application-repository-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Serverless Application Repository Domain Security
  slug: amazon-serverless-application-repository-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Serverless Application Repository Vulnerability Disclosure
  slug: amazon-serverless-application-repository-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Serverless Application Repository Trust Center
  slug: amazon-serverless-application-repository-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-serverless-application-repository
tags:
- Application Repository
- Amazon Web Services
- Lambda
- SAM
- Serverless
use_cases:
- description: Quickly deploy serverless application templates for common patterns like APIs, data processing, and IoT.
  name: Rapid Prototyping
- description: Share production-ready serverless building blocks across teams within your organization.
  name: Internal Application Sharing
- description: Publish open source serverless applications to the public SAR catalog.
  name: Open Source Distribution
- description: Distribute serverless integration patterns to AWS partner customers.
  name: Partner Integration Patterns
- description: Package and share reusable microservice patterns as deployable SAR applications.
  name: Microservice Templates
- description: Automate deployment of pre-vetted serverless infrastructure patterns via CI/CD pipelines.
  name: DevOps Automation
website: https://aws.amazon.com/serverless/serverlessrepo/
---
