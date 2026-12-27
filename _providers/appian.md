---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Appian Agentic Access
  operation_count: 6
  slug: appian-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 2
apis:
- description: This endpoint uses the UUID of an application to retrieve data about any in-flight packages for the application. It can be used to link packages to change management systems or get identifiers for pac
  name: Appian Application Package Details API
  slug: appian
- description: The Appian Deployment REST API provides endpoints for exporting, inspecting, and importing applications and packages. It enables automation of CI/CD pipelines including exports, inspections, and impor
  name: Appian Deployment REST API
  slug: deployment-rest-api
- description: 'Appian Web APIs expose Appian data and services to external systems through REST web services. Each Web API associates a URL and HTTP method combination with an expression, supporting GET, POST, PUT, '
  name: Appian Web APIs
  slug: web-apis
- description: The Appian RPA REST API exposes robotic process automation functionality to external systems. Endpoints are accessed via the format https://.appiancloud.com/rpa/rest/oo/ and authenticated using a Bear
  name: Appian RPA REST API
  slug: rpa-rest-api
- description: The Appian Integration SDK enables developers to build connected system plug-ins that extend Appian's low-code integration capabilities. Plug-ins are built using Java and allow designers to interact w
  name: Appian Integration SDK
  slug: integration-sdk
- description: The Appian UI SDK lets developers design custom component plug-ins to extend Appian interfaces by adding new components that integrate with external systems. Components are built using standard web te
  name: Appian UI SDK
  slug: ui-sdk
- description: The Appian Suite API provides Java-based access to platform capabilities for managing processes, documents, users, and groups. It supports building smart service plug-ins, function plug-ins, data type
  name: Appian Suite API
  slug: appian-suite-api
- baseURL_template: https://{domain}/suite/deployment-management/v2
  baseurl_source: spec_template
  description: Operations for exporting applications and packages from an Appian environment.
  name: Appian Export API
  phrasing_intents:
  - id: createDeployment
    intent: Export or import an application deployment
    question: How do I export an Appian application to a package for deployment?
  phrasing_ops: 1
  slug: appian-export-api
- baseURL_template: https://{domain}/suite/deployment-management/v2
  baseurl_source: spec_template
  description: Operations for importing and deploying applications and packages into an Appian environment.
  name: Appian Import API
  phrasing_intents:
  - id: createDeployment
    intent: Export or import an application deployment
    question: How do I import an Appian package into a target environment?
  phrasing_ops: 1
  slug: appian-import-api
- baseURL_template: https://{domain}/suite/deployment-management/v2
  baseurl_source: spec_template
  description: Operations for inspecting packages before deployment to identify potential issues, errors, and warnings.
  name: Appian Inspection API
  phrasing_intents:
  - id: createInspection
    intent: Inspect a package before deployment
    question: How do I check a deployment package for issues before importing it?
  - id: getInspectionResults
    intent: Get inspection results for a package
    question: Did my package inspection find any errors or warnings?
  phrasing_ops: 2
  slug: appian-inspection-api
- baseURL_template: https://{domain}/suite/deployment-management/v2
  baseurl_source: spec_template
  description: Operations for retrieving package details associated with an Appian application.
  name: Appian Packages API
  phrasing_intents:
  - id: getApplicationPackages
    intent: List in-flight packages for an application
    question: What in-flight packages exist for an application?
  phrasing_ops: 1
  slug: appian-packages-api
- baseURL_template: https://{domain}/suite/deployment-management/v2
  baseurl_source: spec_template
  description: Operations for retrieving the status, results, and logs of deployments and inspections.
  name: Appian Results API
  phrasing_intents:
  - id: getDeploymentResults
    intent: Get the results of a deployment
    question: Did my app import or export succeed?
  - id: getDeploymentLog
    intent: Get the log of a completed deployment
    question: What errors did my deployment hit?
  phrasing_ops: 2
  slug: appian-results-api
arazzos:
- description: Retrieve a deployment's current results and pull its full deployment log in one pass.
  name: Appian Get Deployment Status and Log
  slug: appian-deployment-status-and-log-workflow
- description: Resolve an in-flight package for an application and export it as a downloadable deployment artifact.
  name: Appian Export an Application Package
  slug: appian-export-application-package-workflow
- description: Confirm an application has in-flight packages, then export the entire application and wait for the artifacts.
  name: Appian Export a Full Application
  slug: appian-export-full-application-workflow
- description: Import a deployment package, poll until completion, and branch on whether the import succeeded or finished with errors.
  name: Appian Import a Deployment and Confirm Results
  slug: appian-import-deployment-workflow
- description: Start a package inspection, poll for results, and branch on whether blocking errors were found.
  name: Appian Inspect a Package Before Deployment
  slug: appian-inspect-package-workflow
- description: Inspect a package first and only import it when the inspection reports no blocking errors.
  name: Appian Gated Inspect-then-Import Promotion
  slug: appian-inspect-then-import-workflow
- description: List an application's packages, branch on whether any packages exist, and export the most recently modified one.
  name: Appian Resolve a Named Package and Export It
  slug: appian-resolve-and-export-named-package-workflow
artifact_total: 139
collections:
- collection_type: postman
  name: Appian Application Package Details Export API
  slug: postman-appian-export-api
- collection_type: postman
  name: Appian Application Package Details Export Import API
  slug: postman-appian-import-api
- collection_type: postman
  name: Appian Application Package Details Export Inspection API
  slug: postman-appian-inspection-api
- collection_type: postman
  name: Appian Application Package Details Export Packages API
  slug: postman-appian-packages-api
- collection_type: postman
  name: Appian Application Package Details Export Results API
  slug: postman-appian-results-api
- collection_type: open
  name: Appian Application Package Details API
  slug: open-appian-application-package-details
- collection_type: open
  name: Appian Deployment REST API
  slug: open-appian-deployment-rest
- collection_type: open
  name: Appian Application Package Details Export API
  slug: open-appian-export-api
- collection_type: open
  name: Appian Application Package Details Export Import API
  slug: open-appian-import-api
- collection_type: open
  name: Appian Application Package Details Export Inspection API
  slug: open-appian-inspection-api
- collection_type: open
  name: Appian Application Package Details Export Packages API
  slug: open-appian-packages-api
- collection_type: open
  name: Appian Application Package Details Export Results API
  slug: open-appian-results-api
- collection_type: open
  name: API Collection
  slug: open-appian
common:
- group: other
  href: https://artifacts.apis.io/appian/capabilities/appian-capability-edges.yml
  title: Appian Business Capability Map
  type: CapabilityMap
  url: capabilities/appian-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/appian/finops/appian-finops.yml
  title: ''
  type: FinOps
  url: finops/appian-finops.yml
- group: operate
  href: https://artifacts.apis.io/appian/rate-limits/appian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appian/plans/appian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appian-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appian/rules/appian-rules.yml
  title: ''
  type: Spectral
  url: rules/appian-rules.yml
- group: design
  href: https://artifacts.apis.io/appian/rules/appian-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/appian-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appian/vocabulary/appian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appian/data-model/appian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appian-data-model.yml
- group: operate
  href: https://artifacts.apis.io/appian/changelog/appian-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appian-changelog.yml
- group: design
  href: https://artifacts.apis.io/appian/errors/appian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appian/conformance/appian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appian-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appian/llms/appian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appian-llms.txt
- group: auth
  href: https://artifacts.apis.io/appian/well-known/appian-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appian-www-security.txt
- group: auth
  href: https://artifacts.apis.io/appian/well-known/appian-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appian-security.txt
- group: agent
  href: https://artifacts.apis.io/appian/well-known/appian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appian-well-known.yml
- group: other
  href: https://artifacts.apis.io/appian/hosts/appian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appian-hosts.yml
- group: other
  href: https://artifacts.apis.io/appian/vendors/appian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appian-vendors.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appian/overview
- group: agent
  href: https://artifacts.apis.io/appian/agentic-access/appian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appian/security/appian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appian/security/appian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appian/authentication/appian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appian-authentication.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-deployment-status-and-log-workflow.yml
  title: Appian Get Deployment Status and Log
  type: Arazzo
  url: arazzo/appian-deployment-status-and-log-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-export-application-package-workflow.yml
  title: Appian Export an Application Package
  type: Arazzo
  url: arazzo/appian-export-application-package-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-export-full-application-workflow.yml
  title: Appian Export a Full Application
  type: Arazzo
  url: arazzo/appian-export-full-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-import-deployment-workflow.yml
  title: Appian Import a Deployment and Confirm Results
  type: Arazzo
  url: arazzo/appian-import-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-inspect-package-workflow.yml
  title: Appian Inspect a Package Before Deployment
  type: Arazzo
  url: arazzo/appian-inspect-package-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-inspect-then-import-workflow.yml
  title: Appian Gated Inspect-then-Import Promotion
  type: Arazzo
  url: arazzo/appian-inspect-then-import-workflow.yml
- group: design
  href: https://artifacts.apis.io/appian/arazzo/appian-resolve-and-export-named-package-workflow.yml
  title: Appian Resolve a Named Package and Export It
  type: Arazzo
  url: arazzo/appian-resolve-and-export-named-package-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://community.appian.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appian.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appian.com/suite/help/latest/Getting_Started.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.appian.com/suite/help/latest/Web_API_Authentication.html
- group: operate
  title: ''
  type: Support
  url: https://community.appian.com/support
- group: company
  title: ''
  type: Blog
  url: https://appian.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://appian.com/platform/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appian.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appian.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://appian.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appian
- group: other
  title: ''
  type: Marketplace
  url: https://community.appian.com/b/appmarket
- group: learn
  title: ''
  type: Training
  url: https://academy.appian.com/
- group: learn
  title: ''
  type: Courses
  url: https://community.appian.com/learn/courses
- group: operate
  title: ''
  type: StatusPage
  url: https://status.appiancloud.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.appian.com/
- group: auth
  title: ''
  type: Security
  url: https://appian.com/support/resources/trust/security
- group: auth
  title: ''
  type: Compliance
  url: https://appian.com/support/resources/trust/compliance
- group: operate
  title: ''
  type: Contact
  url: https://appian.com/contact-us
- group: other
  title: ''
  type: X
  url: https://x.com/Appian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appian-corporation
- group: build
  title: ''
  type: SDKs
  url: https://docs.appian.com/suite/help/25.4/connected-system-plug-in-landing.html
- group: build
  title: ''
  type: SDKExamples
  url: https://github.com/appian/integration-sdk-examples
- group: start
  title: ''
  type: Sandbox
  url: https://appian.com/landing/community-edition/get-started
- group: auth
  title: ''
  type: APIAuthentication
  url: https://docs.appian.com/suite/help/25.4/Web_API_Authentication.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.appian.com/suite/help/25.4/Appian_Release_Notes.html
- group: other
  title: ''
  type: WhatsNew
  url: https://appian.com/products/platform/whats-new
- group: start
  title: ''
  type: Login
  url: https://community.appian.com/p/login2
- group: other
  title: ''
  type: ExtendingAppian
  url: https://docs.appian.com/suite/help/25.4/extending-appian.html
- group: docs
  title: ''
  type: JavaDocs
  url: https://docs.appian.com/suite/help/25.4/csp-javadocs.html
- group: build
  title: ''
  type: UISDKs
  url: https://docs.appian.com/suite/help/25.4/ui-sdk-overview.html
- group: company
  title: ''
  type: Website
  url: https://www.appian.com
- group: design
  href: https://artifacts.apis.io/appian/json-ld/appian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appian-context.jsonld
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/application-package-details-package-list-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/application-package-details-package-list-response-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/application-package-details-package-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/application-package-details-package-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-database-script-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-database-script-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-deployment-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-deployment-request-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-deployment-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-deployment-response-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-deployment-status-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-deployment-status-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-export-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-export-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-export-deployment-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-export-deployment-result-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-import-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-import-configuration-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-import-deployment-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-import-deployment-result-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-import-summary-count-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-import-summary-count-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-error-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-error-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-problems-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-problems-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-request-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-response-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-result-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-result-schema.json
- group: docs
  href: https://artifacts.apis.io/appian/json-schema/deployment-rest-inspection-warning-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/deployment-rest-inspection-warning-schema.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/application-package-details-package-list-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/application-package-details-package-list-response-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/application-package-details-package-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/application-package-details-package-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-database-script-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-database-script-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-deployment-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-deployment-request-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-deployment-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-deployment-response-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-deployment-status-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-deployment-status-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-export-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-export-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-export-deployment-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-export-deployment-result-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-import-configuration-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-import-configuration-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-import-deployment-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-import-deployment-result-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-import-summary-count-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-import-summary-count-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-error-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-error-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-problems-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-problems-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-request-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-response-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-response-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-result-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-result-structure.json
- group: design
  href: https://artifacts.apis.io/appian/json-structure/deployment-rest-inspection-warning-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/deployment-rest-inspection-warning-structure.json
- group: build
  href: https://artifacts.apis.io/appian/examples/application-package-details-package-example.json
  title: ''
  type: Examples
  url: examples/application-package-details-package-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/application-package-details-package-list-response-example.json
  title: ''
  type: Examples
  url: examples/application-package-details-package-list-response-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-database-script-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-database-script-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-deployment-request-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-deployment-request-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-deployment-response-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-deployment-response-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-deployment-status-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-deployment-status-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-export-configuration-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-export-configuration-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-export-deployment-result-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-export-deployment-result-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-import-configuration-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-import-configuration-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-import-deployment-result-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-import-deployment-result-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-import-summary-count-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-import-summary-count-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-error-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-error-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-problems-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-problems-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-request-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-request-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-response-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-response-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-result-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-result-example.json
- group: build
  href: https://artifacts.apis.io/appian/examples/deployment-rest-inspection-warning-example.json
  title: ''
  type: Examples
  url: examples/deployment-rest-inspection-warning-example.json
- group: other
  href: https://artifacts.apis.io/appian/privacy/appian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appian/compliance/appian-compliance.yml
  title: ''
  type: Attestations
  url: compliance/appian-compliance.yml
created: '2025-02-08'
description: Appian is a low-code automation platform that accelerates the creation of high-impact business applications. The platform combines intelligent automation and enterprise low-code development to help organizations build apps and workflows rapidly.
examples:
- key_count: 11
  name: Application Package Details Package Example
  slug: application-package-details-package-example
- key_count: 2
  name: Application Package Details Package List Response Example
  slug: application-package-details-package-list-response-example
- key_count: 3
  name: Deployment Rest Database Script Example
  slug: deployment-rest-database-script-example
- key_count: 5
  name: Deployment Rest Deployment Request Example
  slug: deployment-rest-deployment-request-example
- key_count: 3
  name: Deployment Rest Deployment Response Example
  slug: deployment-rest-deployment-response-example
- key_count: 0
  name: Deployment Rest Deployment Status Example
  slug: deployment-rest-deployment-status-example
- key_count: 4
  name: Deployment Rest Export Configuration Example
  slug: deployment-rest-export-configuration-example
- key_count: 8
  name: Deployment Rest Export Deployment Result Example
  slug: deployment-rest-export-deployment-result-example
- key_count: 8
  name: Deployment Rest Import Configuration Example
  slug: deployment-rest-import-configuration-example
- key_count: 2
  name: Deployment Rest Import Deployment Result Example
  slug: deployment-rest-import-deployment-result-example
- key_count: 4
  name: Deployment Rest Import Summary Count Example
  slug: deployment-rest-import-summary-count-example
- key_count: 3
  name: Deployment Rest Inspection Error Example
  slug: deployment-rest-inspection-error-example
- key_count: 4
  name: Deployment Rest Inspection Problems Example
  slug: deployment-rest-inspection-problems-example
- key_count: 4
  name: Deployment Rest Inspection Request Example
  slug: deployment-rest-inspection-request-example
- key_count: 2
  name: Deployment Rest Inspection Response Example
  slug: deployment-rest-inspection-response-example
- key_count: 2
  name: Deployment Rest Inspection Result Example
  slug: deployment-rest-inspection-result-example
- key_count: 3
  name: Deployment Rest Inspection Warning Example
  slug: deployment-rest-inspection-warning-example
features:
- description: Build process-driven business applications with low-code design tools.
  name: Low-Code Application Development
- description: Automate business processes with workflow designer, robotic process automation, and AI.
  name: Process Automation
- description: Programmatic CI/CD deployment of Appian applications and packages.
  name: Deployment REST API
- description: Expose Appian data and services to external systems via REST web services.
  name: Web APIs
- description: Robotic process automation for automating repetitive front-end tasks.
  name: RPA Integration
- description: Java-based SDK for building connected system plug-ins to integrate with third-party services.
  name: Integration SDK
- description: Web technology SDK for building custom component plug-ins to extend Appian interfaces.
  name: UI SDK
- description: Marketplace for sharing and distributing Appian plug-ins and extensions.
  name: AppMarket
- description: Export Web APIs as OpenAPI 3.0.1 specifications for documentation sharing.
  name: OpenAPI Export
finops:
- has_sources: true
  method: derived
  name: Appian Finops
  primary_unit: ''
  service_category: ''
  slug: appian-finops
  template: true
image: https://www.appian.com/favicon.ico
integrations:
- description: Connect Appian to Salesforce CRM for data synchronization and process automation.
  name: Salesforce
- description: Integrate Appian with SAP enterprise systems for process automation.
  name: SAP
- description: Connect Appian workflows with ServiceNow ITSM processes.
  name: ServiceNow
- description: Integrate electronic signature workflows with Appian processes.
  name: DocuSign
- description: Connect Appian to Amazon Web Services via Integration SDK connectors.
  name: AWS
json_schemas:
- name: DatabaseScript
  property_count: 3
  slug: appian-databasescript
- name: DeploymentRequest
  property_count: 5
  slug: appian-deployment-request
- name: DeploymentResponse
  property_count: 3
  slug: appian-deployment-response
- name: DeploymentRequest
  property_count: 5
  slug: appian-deploymentrequest
- name: DeploymentResponse
  property_count: 3
  slug: appian-deploymentresponse
- name: DeploymentStatus
  property_count: 0
  slug: appian-deploymentstatus
- name: ExportDeploymentResult
  property_count: 8
  slug: appian-export-deployment-result
- name: ExportConfiguration
  property_count: 4
  slug: appian-exportconfiguration
- name: ExportDeploymentResult
  property_count: 8
  slug: appian-exportdeploymentresult
- name: ImportDeploymentResult
  property_count: 2
  slug: appian-import-deployment-result
- name: ImportConfiguration
  property_count: 8
  slug: appian-importconfiguration
- name: ImportDeploymentResult
  property_count: 2
  slug: appian-importdeploymentresult
- name: ImportSummaryCount
  property_count: 4
  slug: appian-importsummarycount
- name: InspectionRequest
  property_count: 4
  slug: appian-inspection-request
- name: InspectionResponse
  property_count: 2
  slug: appian-inspection-response
- name: InspectionResult
  property_count: 2
  slug: appian-inspection-result
- name: InspectionError
  property_count: 3
  slug: appian-inspectionerror
- name: InspectionProblems
  property_count: 4
  slug: appian-inspectionproblems
- name: InspectionRequest
  property_count: 4
  slug: appian-inspectionrequest
- name: InspectionResponse
  property_count: 2
  slug: appian-inspectionresponse
- name: InspectionResult
  property_count: 2
  slug: appian-inspectionresult
- name: InspectionWarning
  property_count: 3
  slug: appian-inspectionwarning
- name: PackageListResponse
  property_count: 2
  slug: appian-package-list-response
- name: Package
  property_count: 11
  slug: appian-package
- name: PackageListResponse
  property_count: 2
  slug: appian-packagelistresponse
- name: PackageListResponse
  property_count: 2
  slug: application-package-details-package-list-response
- name: Package
  property_count: 11
  slug: application-package-details-package
- name: DatabaseScript
  property_count: 3
  slug: deployment-rest-database-script
- name: DeploymentRequest
  property_count: 5
  slug: deployment-rest-deployment-request
- name: DeploymentResponse
  property_count: 3
  slug: deployment-rest-deployment-response
- name: DeploymentStatus
  property_count: 0
  slug: deployment-rest-deployment-status
- name: ExportConfiguration
  property_count: 4
  slug: deployment-rest-export-configuration
- name: ExportDeploymentResult
  property_count: 8
  slug: deployment-rest-export-deployment-result
- name: ImportConfiguration
  property_count: 8
  slug: deployment-rest-import-configuration
- name: ImportDeploymentResult
  property_count: 2
  slug: deployment-rest-import-deployment-result
- name: ImportSummaryCount
  property_count: 4
  slug: deployment-rest-import-summary-count
- name: InspectionError
  property_count: 3
  slug: deployment-rest-inspection-error
- name: InspectionProblems
  property_count: 4
  slug: deployment-rest-inspection-problems
- name: InspectionRequest
  property_count: 4
  slug: deployment-rest-inspection-request
- name: InspectionResponse
  property_count: 2
  slug: deployment-rest-inspection-response
- name: InspectionResult
  property_count: 2
  slug: deployment-rest-inspection-result
- name: InspectionWarning
  property_count: 3
  slug: deployment-rest-inspection-warning
json_structures:
- name: Appian Structure
  property_count: 0
  slug: appian-structure
- name: Application Package Details Package List Response Structure
  property_count: 2
  slug: application-package-details-package-list-response-structure
- name: Application Package Details Package Structure
  property_count: 11
  slug: application-package-details-package-structure
- name: Deployment Rest Database Script Structure
  property_count: 3
  slug: deployment-rest-database-script-structure
- name: Deployment Rest Deployment Request Structure
  property_count: 5
  slug: deployment-rest-deployment-request-structure
- name: Deployment Rest Deployment Response Structure
  property_count: 3
  slug: deployment-rest-deployment-response-structure
- name: Deployment Rest Deployment Status Structure
  property_count: 0
  slug: deployment-rest-deployment-status-structure
- name: Deployment Rest Export Configuration Structure
  property_count: 4
  slug: deployment-rest-export-configuration-structure
- name: Deployment Rest Export Deployment Result Structure
  property_count: 8
  slug: deployment-rest-export-deployment-result-structure
- name: Deployment Rest Import Configuration Structure
  property_count: 8
  slug: deployment-rest-import-configuration-structure
- name: Deployment Rest Import Deployment Result Structure
  property_count: 2
  slug: deployment-rest-import-deployment-result-structure
- name: Deployment Rest Import Summary Count Structure
  property_count: 4
  slug: deployment-rest-import-summary-count-structure
- name: Deployment Rest Inspection Error Structure
  property_count: 3
  slug: deployment-rest-inspection-error-structure
- name: Deployment Rest Inspection Problems Structure
  property_count: 4
  slug: deployment-rest-inspection-problems-structure
- name: Deployment Rest Inspection Request Structure
  property_count: 4
  slug: deployment-rest-inspection-request-structure
- name: Deployment Rest Inspection Response Structure
  property_count: 2
  slug: deployment-rest-inspection-response-structure
- name: Deployment Rest Inspection Result Structure
  property_count: 2
  slug: deployment-rest-inspection-result-structure
- name: Deployment Rest Inspection Warning Structure
  property_count: 3
  slug: deployment-rest-inspection-warning-structure
jsonld:
- class_count: 20
  name: Appian Context
  property_count: 41
  slug: appian-context
layout: provider
modified: '2026-05-19'
name: Appian
nav: Providers
network: true
overview: 'Appian publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Export API, Import API, Inspection API, and 9 more. Tagged areas include Automation, Business Process Management, Enterprise Software, Low-Code, and Process Automation.


  The Appian catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Appian''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, support, engineering blog, and 109 more developer resources.'
plans:
- name: Appian Plans Pricing
  plan_count: 4
  slug: appian-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Appian Rate Limits
  slug: appian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Appian — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appian-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Appian API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: appian-rules
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 45.5
    contract_quality: 79.2
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appian/appian-2026-06-20T172316.png
security:
- kind: authentication
  name: Appian Authentication
  slug: appian-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Appian Domain Security
  slug: appian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Appian Vulnerability Disclosure
  slug: appian-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 1
skills:
- name: appian-inspection
  slug: appian-inspection
  url: https://artifacts.apis.io/appian/skills/appian-inspection.md
slug: appian
tags:
- Automation
- Business Process Management
- Enterprise Software
- Low-Code
- Process Automation
- RPA
- Workflows
use_cases:
- description: Automate complex business workflows across departments with low-code design.
  name: Process Automation
- description: Automate Appian application deployment pipelines using the Deployment REST API.
  name: Application Deployment Automation
- description: Expose Appian data to external systems via Web APIs and Integration SDK.
  name: External System Integration
- description: Automate repetitive front-end tasks using the Appian RPA platform.
  name: Enterprise RPA
- description: Extend Appian interfaces with custom components built using the UI SDK.
  name: Custom UI Extension
website: https://www.appian.com
---
