---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Boomi Agentic Access
  operation_count: 37
  slug: boomi-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 3
apis:
- description: Boomi API Management supports the full lifecycle of APIs in any environment. Configure APIs and expose real-time integrations effortlessly.
  name: Boomi
  slug: boomi
- description: 'The Boomi API Management API provides programmatic access to API Management service functionality through REST, SOAP, and GraphQL implementations. It supports API objects and object-based operations, '
  name: Boomi API Management API
  slug: api-management-api
- description: 'The Boomi Flow API provides REST endpoints for programmatic access to Boomi Flow functionality. Built on an API-first architecture, many operations performed within Boomi Flow can be accessed through '
  name: Boomi Flow API
  slug: flow-api
- description: The Boomi Connector Deployment API provides programmatic access to deploy connectors created using the Boomi Connector SDK. It enables integration with CI/CD pipelines for automated connector deployme
  name: Boomi Connector Deployment API
  slug: connector-deployment-api
- description: The Boomi Platform SOAP API provides the same programmatic access to the Boomi Enterprise Platform as the REST API but through a SOAP interface. The WSDL is available at api.boomi.com and the API uses
  name: Boomi Platform SOAP API
  slug: platform-soap-api
- description: 'The Boomi Managed File Transfer (MFT) API provides two main types of APIs for interacting with MFT services: REST APIs and SOAP APIs. REST APIs are designed around a resource-oriented model using stan'
  name: Boomi MFT API
  slug: mft-api
- description: The Boomi API Gateway GraphQL API enables developers to retrieve and modify data related to API Gateway management through GraphQL. It supports queries and mutations across authentication sources, dep
  name: Boomi API Gateway GraphQL API
  slug: api-gateway-graphql-api
- description: The Boomi Agent Control Tower GraphQL API provides programmatic access to AI agent management capabilities within Boomi Agentstudio. It enables listing accounts and agents, including those from extern
  name: Boomi Agent Control Tower GraphQL API
  slug: agent-control-tower-graphql-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Manage Boomi Atoms — the lightweight runtime engines that execute integration processes.
  name: Boomi Atoms API
  phrasing_intents:
  - id: getAtom
    intent: Get an Atom's details
    question: What is the name and status of a specific Atom?
  - id: updateAtom
    intent: Rename or set the purge schedule of an Atom
    question: Can I rename an Atom or change how long it keeps execution history?
  - id: deleteAtom
    intent: Delete an Atom
    question: How do I remove an Atom from the platform?
  - id: queryAtoms
    intent: Find Atoms by filter
    question: Which Atoms are online in a given environment?
  phrasing_ops: 4
  slug: boomi-atoms-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Manage packaged components and integration pack attachments.
  name: Boomi Components API
  phrasing_intents:
  - id: createPackagedComponent
    intent: Package a component for deployment
    question: How do I package a process so it can be deployed to an environment?
  - id: getPackagedComponent
    intent: Get a packaged component
    question: What version and notes does a packaged component have?
  phrasing_ops: 2
  slug: boomi-components-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Manage deployed packages and the deployment of integration components to environments.
  name: Boomi Deployments API
  phrasing_intents:
  - id: createDeployedPackage
    intent: Deploy a packaged component to an environment
    question: How do I deploy a packaged component to a production environment?
  - id: getDeployedPackage
    intent: Get a deployed package
    question: What environment is a deployed package currently in?
  - id: deleteDeployedPackage
    intent: Undeploy a packaged component
    question: How do I remove a deployed package from an environment?
  - id: queryDeployedPackages
    intent: List deployed packages
    question: Which packages are deployed across all my environments?
  phrasing_ops: 4
  slug: boomi-deployments-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Manage runtime environments where Boomi Atoms and Molecules are deployed to run integration processes.
  name: Boomi Environments API
  phrasing_intents:
  - id: createEnvironment
    intent: Create a runtime environment
    question: How do I add a new environment to run my integrations in?
  - id: getEnvironment
    intent: Get a runtime environment
    question: What are the details of a specific environment?
  - id: deleteEnvironment
    intent: Delete a runtime environment
    question: How do I permanently remove an environment?
  - id: queryEnvironments
    intent: List runtime environments
    question: Which environments exist in my account?
  phrasing_ops: 4
  slug: boomi-environments-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Execute integration processes and retrieve execution statistics and job results.
  name: Boomi Execution API
  phrasing_intents:
  - id: executeProcess
    intent: Run an integration process on an Atom
    question: How do I trigger an integration process on a specific Atom?
  - id: queryExecutionRecords
    intent: Query process execution history
    question: What were the recent execution results of my processes?
  phrasing_ops: 2
  slug: boomi-execution-api
- baseURL: https://mdh.boomi.com/mdh
  baseurl_source: spec
  description: Query and manage the authoritative master records that result from matching and merging source records.
  name: Boomi Golden Records API
  phrasing_intents:
  - id: listGoldenRecords
    intent: List golden records in a master data domain
    question: How do I list the master records in a DataHub universe?
  phrasing_ops: 1
  slug: boomi-golden-records-api
- baseURL_template: https://{topicEndpoint}
  baseurl_source: spec_template
  description: Endpoints for producing messages to Boomi Event Streams topics via HTTP REST calls.
  name: Boomi Messages API
  phrasing_intents:
  - id: publishMessages
    intent: Publish messages to an Event Streams topic
    question: How do I send messages to an Event Streams topic over HTTP?
  phrasing_ops: 1
  slug: boomi-messages-api
- baseURL: https://mdh.boomi.com/mdh
  baseurl_source: spec
  description: Manage data models that define the schema and rules for master data domains.
  name: Boomi Models API
  phrasing_intents:
  - id: listModels
    intent: List data models in a repository
    question: What data models are defined in my DataHub repository?
  - id: createModel
    intent: Create a data model in a repository
    question: How do I define a new master data domain by creating a model?
  - id: getModel
    intent: Get a data model's schema
    question: What fields does a particular data model have?
  - id: deleteModel
    intent: Delete a data model
    question: How do I permanently remove a data model I no longer need?
  - id: publishModel
    intent: Publish a data model
    question: How do I make a model available for domain deployment?
  phrasing_ops: 5
  slug: boomi-models-api
- baseURL_template: https://api.boomi.com/api/rest/v1/{accountId}
  baseurl_source: spec_template
  description: Manage integration processes (recipes) within the Boomi platform.
  name: Boomi Processes API
  phrasing_intents:
  - id: createProcess
    intent: Create an integration process
    question: How do I create a new integration process in Boomi?
  - id: getProcess
    intent: Get an integration process
    question: What are the details of a specific integration process?
  - id: updateProcess
    intent: Rename or move an integration process
    question: How do I rename an existing integration process?
  - id: deleteProcess
    intent: Delete an integration process
    question: How do I permanently delete an integration process?
  - id: queryProcesses
    intent: Find integration processes
    question: Which integration processes live in a particular folder?
  - id: getProcessSchedules
    intent: Get a process's schedule
    question: When is a specific integration process scheduled to run?
  - id: updateProcessSchedules
    intent: Change a process's schedule
    question: How do I change when an integration process runs?
  phrasing_ops: 7
  slug: boomi-processes-api
- baseURL: https://mdh.boomi.com/mdh
  baseurl_source: spec
  description: Manage quarantined records that could not be automatically processed due to data quality issues.
  name: Boomi Quarantine API
  phrasing_intents:
  - id: listQuarantineEntries
    intent: List records in a universe's quarantine
    question: Which records in a master data universe failed to process and are in quarantine?
  phrasing_ops: 1
  slug: boomi-quarantine-api
- baseURL: https://mdh.boomi.com/mdh
  baseurl_source: spec
  description: Manage DataHub repositories that contain master data domains.
  name: Boomi Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List DataHub repositories
    question: Which master data repositories exist in my account?
  - id: createRepository
    intent: Create a DataHub repository
    question: How do I create a new repository for master data?
  - id: getRepository
    intent: Get a DataHub repository
    question: What are the details of one DataHub repository?
  - id: deleteRepository
    intent: Delete a DataHub repository
    question: How do I permanently delete a repository and its data?
  phrasing_ops: 4
  slug: boomi-repositories-api
- baseURL: https://mdh.boomi.com/mdh
  baseurl_source: spec
  description: Manage data sources that contribute records to the master data hub for matching and merging.
  name: Boomi Sources API
  phrasing_intents:
  - id: listSources
    intent: List data sources in a repository
    question: Which data sources are configured in my DataHub repository?
  - id: createSource
    intent: Create a data source in a repository
    question: How do I add a new system as a data source in a repository?
  phrasing_ops: 2
  slug: boomi-sources-api
arazzos:
- description: Resolve an environment by name and inspect a deployed package within it.
  name: Boomi Audit Environment Deployments
  slug: boomi-audit-environment-deployments-workflow
- description: Create a new integration process, read it back, and apply an initial update.
  name: Boomi Create and Verify a Process
  slug: boomi-create-and-verify-process-workflow
- description: Confirm a repository exists, create a contributing source, and list sources to verify.
  name: Boomi DataHub Onboard a Source
  slug: boomi-datahub-onboard-source-workflow
- description: Create a repository, define a data model within it, and publish the model.
  name: Boomi DataHub Provision a Model
  slug: boomi-datahub-provision-model-workflow
- description: List models in a repository, read a draft model, and publish it if still in draft.
  name: Boomi DataHub Publish a Draft Model
  slug: boomi-datahub-publish-draft-model-workflow
- description: Pick a repository, list golden records for a domain, and review quarantined records.
  name: Boomi DataHub Review Data Quality
  slug: boomi-datahub-review-data-quality-workflow
- description: Find a process by name, confirm it exists, and delete it from the platform.
  name: Boomi Decommission a Process
  slug: boomi-decommission-process-workflow
- description: Find an integration process, package it, and deploy the package to an environment.
  name: Boomi Deploy a Process
  slug: boomi-deploy-process-workflow
- description: Trigger a process run on an Atom and poll execution records until it finishes.
  name: Boomi Execute and Monitor a Process
  slug: boomi-execute-and-monitor-process-workflow
- description: Run a process, read its execution record, and publish the outcome to an Event Streams topic.
  name: Boomi Execute a Process and Publish the Result
  slug: boomi-execute-process-and-publish-result-workflow
- description: Create a packaged component from a component version and read it back.
  name: Boomi Package and Inspect a Component
  slug: boomi-package-and-inspect-component-workflow
- description: Create a runtime environment and confirm an online Atom is available for it.
  name: Boomi Provision Environment With Atom
  slug: boomi-provision-environment-with-atom-workflow
- description: Take an existing deployment's package and deploy it to a freshly created environment.
  name: Boomi Redeploy a Package to a New Environment
  slug: boomi-redeploy-package-to-environment-workflow
- description: Find a process by name, read its current schedule, and update it.
  name: Boomi Schedule a Process
  slug: boomi-schedule-process-workflow
artifact_total: 154
asyncapis:
- description: Boomi Event Streams provides a publish-subscribe messaging system within the Boomi Enterprise Platform. Topics act as channels where producers publish messages and consumers receive them via Boomi rec
  name: Boomi Event Streams
  slug: boomi-event-streams-asyncapi
collections:
- collection_type: postman
  name: Boomi DataHub API
  slug: postman-boomi-datahub-api
- collection_type: postman
  name: Boomi Event Streams REST API
  slug: postman-boomi-event-streams
- collection_type: postman
  name: Boomi Platform REST API
  slug: postman-boomi-platform-rest-api
- collection_type: open
  name: Boomi DataHub Atoms API
  slug: open-boomi-atoms-api
- collection_type: open
  name: Boomi DataHub Atoms Components API
  slug: open-boomi-components-api
- collection_type: open
  name: Boomi DataHub API
  slug: open-boomi-datahub-api
- collection_type: open
  name: Boomi DataHub Atoms Deployments API
  slug: open-boomi-deployments-api
- collection_type: open
  name: Boomi DataHub Atoms Environments API
  slug: open-boomi-environments-api
- collection_type: open
  name: Boomi Event Streams REST API
  slug: open-boomi-event-streams
- collection_type: open
  name: Boomi DataHub Atoms Execution API
  slug: open-boomi-execution-api
- collection_type: open
  name: Boomi DataHub Atoms Golden Records API
  slug: open-boomi-golden-records-api
- collection_type: open
  name: Boomi DataHub Atoms Messages API
  slug: open-boomi-messages-api
- collection_type: open
  name: Boomi DataHub Atoms Models API
  slug: open-boomi-models-api
- collection_type: open
  name: Boomi Platform REST API
  slug: open-boomi-platform-rest-api
- collection_type: open
  name: Boomi DataHub Atoms Processes API
  slug: open-boomi-processes-api
- collection_type: open
  name: Boomi DataHub Atoms Quarantine API
  slug: open-boomi-quarantine-api
- collection_type: open
  name: Boomi DataHub Atoms Repositories API
  slug: open-boomi-repositories-api
- collection_type: open
  name: Boomi DataHub Atoms Sources API
  slug: open-boomi-sources-api
common:
- group: commercial
  href: https://artifacts.apis.io/boomi/plans/boomi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boomi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boomi/rate-limits/boomi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boomi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boomi/finops/boomi-finops.yml
  title: ''
  type: FinOps
  url: finops/boomi-finops.yml
- group: other
  href: https://artifacts.apis.io/boomi/capabilities/boomi-capability-edges.yml
  title: Boomi Business Capability Map
  type: CapabilityMap
  url: capabilities/boomi-capability-edges.yml
- group: other
  title: APIIDA
  type: Subsidiary
  url: https://apiida.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.boomi.com/docs/Atomsphere/Platform/quickstart_guides
- group: agent
  href: https://artifacts.apis.io/boomi/agentic-access/boomi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boomi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/boomi/security/boomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boomi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boomi/authentication/boomi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boomi-authentication.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-audit-environment-deployments-workflow.yml
  title: Boomi Audit Environment Deployments
  type: Arazzo
  url: arazzo/boomi-audit-environment-deployments-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-create-and-verify-process-workflow.yml
  title: Boomi Create and Verify a Process
  type: Arazzo
  url: arazzo/boomi-create-and-verify-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-datahub-onboard-source-workflow.yml
  title: Boomi DataHub Onboard a Source
  type: Arazzo
  url: arazzo/boomi-datahub-onboard-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-datahub-provision-model-workflow.yml
  title: Boomi DataHub Provision a Model
  type: Arazzo
  url: arazzo/boomi-datahub-provision-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-datahub-publish-draft-model-workflow.yml
  title: Boomi DataHub Publish a Draft Model
  type: Arazzo
  url: arazzo/boomi-datahub-publish-draft-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-datahub-review-data-quality-workflow.yml
  title: Boomi DataHub Review Data Quality
  type: Arazzo
  url: arazzo/boomi-datahub-review-data-quality-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-decommission-process-workflow.yml
  title: Boomi Decommission a Process
  type: Arazzo
  url: arazzo/boomi-decommission-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-deploy-process-workflow.yml
  title: Boomi Deploy a Process
  type: Arazzo
  url: arazzo/boomi-deploy-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-execute-and-monitor-process-workflow.yml
  title: Boomi Execute and Monitor a Process
  type: Arazzo
  url: arazzo/boomi-execute-and-monitor-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-execute-process-and-publish-result-workflow.yml
  title: Boomi Execute a Process and Publish the Result
  type: Arazzo
  url: arazzo/boomi-execute-process-and-publish-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-package-and-inspect-component-workflow.yml
  title: Boomi Package and Inspect a Component
  type: Arazzo
  url: arazzo/boomi-package-and-inspect-component-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-provision-environment-with-atom-workflow.yml
  title: Boomi Provision Environment With Atom
  type: Arazzo
  url: arazzo/boomi-provision-environment-with-atom-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-redeploy-package-to-environment-workflow.yml
  title: Boomi Redeploy a Package to a New Environment
  type: Arazzo
  url: arazzo/boomi-redeploy-package-to-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/boomi/arazzo/boomi-schedule-process-workflow.yml
  title: Boomi Schedule a Process
  type: Arazzo
  url: arazzo/boomi-schedule-process-workflow.yml
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/boomi-inc/
- group: build
  title: GitHub
  type: GitHub
  url: https://github.com/OfficialBoomi
- group: company
  title: 'Boomi Integration Platform as a Service: Connect Everything'
  type: Website
  url: https://boomi.com/
- group: commercial
  title: Boomi Enterprise Platform Pricing & Editions | Boomi
  type: Pricing
  url: https://boomi.com/pricing/
- group: auth
  title: 'Security & Privacy Compliance: We Keep Customer Data Safe'
  type: Compliance
  url: https://boomi.com/compliance/
- group: start
  title: Boomi Free Trial | Boomi
  type: Trial
  url: https://boomi.com/form/trial/
- group: start
  title: Boomi Free Trial Sign Up
  type: SignUp
  url: https://boomi.com/form/trial/
- group: start
  title: Custom Demo Request | Boomi
  type: RequestDemo
  url: https://boomi.com/custom-demo-request/
- group: other
  title: Discover Business Outcomes, Accelerated
  type: Marketplace
  url: https://discover.boomi.com/
- group: other
  title: Customer Stories | Boomi
  type: CaseStudies
  url: https://boomi.com/customers/
- group: other
  title: Events & Webinars | Boomi
  type: Events
  url: https://boomi.com/company/events/?event_style=upcoming
- group: learn
  title: Events & Webinars | Boomi
  type: Webinars
  url: https://boomi.com/company/events/?event_style=upcoming
- group: company
  title: Boomi Blog
  type: Blog
  url: https://boomi.com/blog/
- group: other
  title: Boomi Resource Center
  type: eBooks
  url: https://boomi.com/resources/?content_type=ebook
- group: learn
  title: Training & Certification for Boomis iPaaS Platform
  type: Training
  url: https://boomi.com/services/training/
- group: docs
  title: Boomi Documentation
  type: Documentation
  url: https://help.boomi.com/
- group: operate
  title: Support Center - Boomi Community
  type: Support
  url: https://community.boomi.com/s/support
- group: other
  title: Product Updates | Boomi
  type: ' WhatsNew'
  url: https://boomi.com/product-updates/
- group: company
  title: Boomi Partner Ecosystem Leading System Integrators & Innovators
  type: Partners
  url: https://boomi.com/partners/
- group: commercial
  title: Privacy Policy | Boomi
  type: PrivacyPolicy
  url: https://boomi.com/privacy/
- group: commercial
  title: Service Description - Legal | Boomi
  type: TermsOfService
  url: https://boomi.com/legal/service/
- group: auth
  title: 'Security & Privacy Compliance: We Keep Customer Data Safe'
  type: Trust
  url: https://boomi.com/compliance/
- group: start
  title: Boomi Developer Documentation
  type: DeveloperPortal
  url: https://developer.boomi.com/
- group: operate
  title: Boomi User Community
  type: Community
  url: https://community.boomi.com/s/
- group: operate
  title: Boomi Community Forums
  type: Forums
  url: https://community.boomi.com/s/forums
- group: operate
  title: Boomi Status
  type: StatusPage
  url: https://status.boomi.com/
- group: operate
  title: Release Notes | Boomi Documentation
  type: ReleaseNotes
  url: https://help.boomi.com/docs/category/release-notes
- group: company
  title: About Boomi
  type: About
  url: https://boomi.com/company/
- group: operate
  title: Contact Boomi
  type: Contact
  url: https://boomi.com/company/contact/
- group: other
  title: Boomi on X
  type: X
  url: https://twitter.com/boomi
- group: start
  title: Boomi Enterprise Platform Sign In
  type: Login
  url: https://platform.boomi.com/
- group: build
  title: Boomi Application Connectors
  type: Integrations
  url: https://boomi.com/connectors/
- group: other
  title: Boomi Data Hub | Enterprise Data Management
  type: DataHub
  url: https://boomi.com/platform/master-data-hub/
- group: other
  title: API Products | Boomi
  type: Products
  url: https://boomi.com/platform/api-products/
- group: build
  title: Boomi Postman Workspace
  type: PostmanWorkspace
  url: https://www.postman.com/boomi-lp/boomi/overview
- group: company
  title: Careers | Boomi
  type: Careers
  url: https://boomi.com/company/careers/
- group: auth
  title: Authentication in API Management | Boomi
  type: Authentication
  url: https://help.boomi.com/docs/Atomsphere/API%20Management/Topics/c-api-Authentication_3baf0ddd-3532-403f-b66b-4800c1e19098
- group: other
  title: Boomi Agentstudio | AI Agent Management
  type: Agentstudio
  url: https://boomi.com/platform/agentstudio/
- group: docs
  title: Model Context Protocol | Boomi
  type: Documentation
  url: https://boomi.com/model-context-protocol/
- group: docs
  title: Boomi Enterprise Platform APIs | Boomi Documentation
  type: APIReference
  url: https://help.boomi.com/docs/Atomsphere/Integration/int-Boomi_Platform_APIs
- group: build
  title: Enterprise Integration Platform | Boomi
  type: Integrations
  url: https://boomi.com/platform/integration/
- group: other
  title: Agent Management | Boomi
  type: AgentManagement
  url: https://boomi.com/platform/ai/
- group: other
  title: Platform Agents | Boomi
  type: PlatformAgents
  url: https://boomi.com/platform/ai-agents/
- group: other
  title: Agent Connectivity | Boomi
  type: AgentConnectivity
  url: https://boomi.com/agent-connectivity/
- group: other
  title: Responsible AI | Boomi
  type: ResponsibleAI
  url: https://boomi.com/responsible-ai/
- group: other
  title: Boomi Flow | Process Automation
  type: Flow
  url: https://boomi.com/platform/flow/
- group: other
  title: Event Streams | Boomi
  type: EventStreams
  url: https://boomi.com/platform/event-streams/
- group: other
  title: B2B/EDI Management | Boomi
  type: B2BManagement
  url: https://boomi.com/platform/b2b-management/
- group: other
  title: Task Automation | Boomi
  type: TaskAutomation
  url: https://boomi.com/platform/task-automation/
- group: other
  title: Managed File Transfer | Boomi
  type: ManagedFileTransfer
  url: https://boomi.com/platform/managed-file-transfer/
- group: other
  title: API Management | Boomi
  type: APIManagement
  url: https://boomi.com/platform/api-management/
- group: other
  title: API Governance | Boomi
  type: APIGovernance
  url: https://boomi.com/platform/api-governance/
- group: auth
  title: API Security | Boomi
  type: Security
  url: https://boomi.com/platform/api-security/
- group: other
  title: Data Management | Boomi
  type: DataManagement
  url: https://boomi.com/platform/data-management/
- group: other
  title: Data Hub | Boomi
  type: DataHub
  url: https://boomi.com/platform/datahub/
- group: build
  title: Data Integration | Boomi
  type: DataIntegration
  url: https://boomi.com/platform/boomi-data-integration/
- group: other
  title: Meta Hub | Boomi
  type: MetaHub
  url: https://boomi.com/platform/metahub/
- group: other
  title: Boomi Embedded | OEM Integration Platform
  type: BoomiEmbedded
  url: https://boomi.com/platform/embedded/
- group: other
  title: Boomi Solutions
  type: Solutions
  url: https://boomi.com/solutions/
- group: design
  href: https://artifacts.apis.io/boomi/json-ld/boomi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boomi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/boomi/json-schema/boomi-process-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/boomi-process-schema.json
- group: docs
  href: https://artifacts.apis.io/boomi/json-schema/boomi-ai-agent-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/boomi-ai-agent-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.boomi.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/boomi/terms/boomi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boomi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boomi/privacy/boomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boomi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boomi/compliance/boomi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boomi-compliance.yml
- group: other
  href: https://artifacts.apis.io/boomi/eligibility/boomi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boomi-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/agent-trust-scorecard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-agentstudio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-agentstudio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-integration
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-integration
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-apim
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-datahub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-datahub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-cloud-api-management
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-api-control-plane
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-api-gateway
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-connectordev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-connectordev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/boomi-bdi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialboomi/bc-bdi
created: '2025-01-08'
description: Boomi is a leading integration platform that allows organizations to connect applications, data, and people across cloud and on-premise environments. By leveraging Boomi's intuitive visual interface and pre-built connectors, businesses can quickly and easily create integrations that streamline processes, improve productivity, and enhance the overall customer experience.
features:
- features:
  - AI Agents
  - Autonomous Agents
  - Agent Orchestration
  - LLM Integration
  - Intelligent Automation
  - Agent Lifecycle Management
  - Agent Deployment
  name: Agent Management
  url: https://boomi.com/platform/ai/
- features:
  - Agent Builder
  - No-Code Agent Creation
  - Agent Configuration
  - AI Agent Studio
  - Agent Design
  - Agent Management Console
  name: Agentstudio
  url: https://boomi.com/platform/agentstudio/
- features:
  - Pre-Built Agents
  - Enterprise Agents
  - Boomi Agents
  - Platform Automation Agents
  - Out-Of-The-Box Agents
  name: Platform Agents
  url: https://boomi.com/platform/ai-agents/
- features:
  - Agent Integrations
  - Agent Tools
  - API Connectivity
  - MCP Tools
  - Agent Access
  - Tool Connectivity
  - Agent API Access
  name: Agent Connectivity
  url: https://boomi.com/agent-connectivity/
- features:
  - MCP Server
  - Model Context Protocol
  - Tool Connectivity
  - AI Tool Access
  - LLM Tools
  - MCP Integration
  - Anthropic MCP
  name: Model Context Protocol (MCP)
  url: https://boomi.com/model-context-protocol/
- features:
  - AI Governance
  - AI Safety
  - AI Ethics
  - Guardrails
  - Responsible Automation
  - AI Compliance
  - Bias Prevention
  name: Responsible AI
  url: https://boomi.com/responsible-ai/
- features:
  - iPaaS
  - Integration Platform As A Service
  - Workflow Automation
  - Data Synchronization
  - App Connectivity
  - Enterprise Integration
  - API-Led Integration
  name: Integration & Automation
  url: https://boomi.com/platform/integration/
- features:
  - Process Automation
  - Workflow Builder
  - Low-Code Workflow
  - Business Process Automation
  - Decision Flows
  - UI Workflow
  - Citizen Developer
  name: Flow
  url: https://boomi.com/platform/flow/
- features:
  - Event-Driven Integration
  - Pub/Sub Messaging
  - Message Streaming
  - Real-Time Events
  - Event Broker
  - Topic-Based Messaging
  - Asynchronous Integration
  name: Event Streams
  url: https://boomi.com/platform/event-streams/
- features:
  - B2B Integration
  - EDI
  - Trading Partner Management
  - Supply Chain Integration
  - AS2
  - X12
  - EDIFACT
  - ANSI X12
  - Electronic Data Interchange
  name: B2B/EDI Management
  url: https://boomi.com/platform/b2b-management/
- features:
  - RPA
  - Robotic Process Automation
  - Task Scheduling
  - Automated Tasks
  - Process Execution
  - UI Automation
  - Desktop Automation
  name: Task Automation
  url: https://boomi.com/platform/task-automation/
- features:
  - MFT
  - Secure File Transfer
  - SFTP
  - FTP
  - File Exchange
  - Large File Transfer
  - File Automation
  - FTPS
  name: Managed File Transfer
  url: https://boomi.com/platform/managed-file-transfer/
- features:
  - API Gateway
  - API Lifecycle Management
  - API Proxy
  - API Publishing
  - API Versioning
  - API Developer Portal
  - API Monetization
  name: API Management
  url: https://boomi.com/platform/api-management/
- features:
  - API Policies
  - API Standards
  - API Compliance
  - API Quality
  - API Design Governance
  - API Linting
  - API Style Guides
  name: API Governance
  url: https://boomi.com/platform/api-governance/
- features:
  - API Authentication
  - OAuth
  - JWT
  - API Threat Protection
  - API Access Control
  - API Key Management
  - Rate Limiting
  name: API Security
  url: https://boomi.com/platform/api-security/
- features:
  - API Catalog
  - API Productization
  - API Packaging
  - API Marketplace
  - API Bundling
  - API Developer Experience
  - API Consumption
  name: API Products
  url: https://boomi.com/platform/api-products/
- features:
  - Master Data Management
  - MDM
  - Data Quality
  - Data Stewardship
  - Data Governance
  - Data Cleansing
  - Reference Data
  name: Data Management
  url: https://boomi.com/platform/data-management/
- features:
  - Data Hub
  - Golden Records
  - Master Data
  - Data Matching
  - Data Deduplication
  - Data Consolidation
  - Single Source Of Truth
  name: Data Hub
  url: https://boomi.com/platform/datahub/
- features:
  - ETL
  - Data Pipeline
  - Data Transformation
  - Data Migration
  - Data Synchronization
  - Batch Integration
  - Real-Time Data Integration
  name: Data Integration
  url: https://boomi.com/platform/boomi-data-integration/
- features:
  - Metadata Management
  - Data Catalog
  - Data Lineage
  - Data Discovery
  - Metadata Governance
  - Data Observability
  - Schema Registry
  name: Meta Hub
  url: https://boomi.com/platform/metahub/
- features:
  - Embedded iPaaS
  - White-Label Integration
  - OEM Integration
  - Embedded Platform
  - Integration As A Service
  - ISV Integration
  - Native Integrations
  name: Boomi Embedded
  url: https://boomi.com/platform/embedded/
finops:
- has_sources: true
  method: derived
  name: Boomi Finops
  primary_unit: 30-day trial
  service_category: ''
  slug: boomi-finops
  template: false
graphqls:
- description: 'The Boomi API Management API provides programmatic access to API Management service functionality through REST, SOAP, and GraphQL implementations. It supports API objects and object-based operations, '
  name: Boomi GraphQL API
  slug: boomi-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boomi.png
integrations:
- features:
  - SAP Integration
  - S/4HANA
  - SAP ERP
  - SAP BTP
  - BAPI
  - IDoc
  - RFC
  name: SAP
  url: https://boomi.com/solutions/application/sap/
- features:
  - Amazon Web Services
  - AWS Integration
  - S3
  - Lambda
  - SQS
  - DynamoDB
  - EC2
  name: AWS
  url: https://boomi.com/solutions/application/aws/
- features:
  - Salesforce CRM
  - Salesforce Integration
  - Salesforce Objects
  - Sales Cloud
  - Service Cloud
  - Marketing Cloud
  - Salesforce API
  name: Salesforce
  url: https://boomi.com/solutions/application/salesforce/
- features:
  - ServiceNow Integration
  - ITSM
  - IT Service Management
  - Incident Management
  - Change Management
  - ServiceNow API
  - CMDB
  name: ServiceNow
  url: https://boomi.com/solutions/application/servicenow/
- features:
  - NetSuite Integration
  - ERP Integration
  - Oracle NetSuite
  - SuiteAPI
  - Financial Management
  - Order Management
  - NetSuite SuiteTalk
  name: Oracle NetSuite
  url: https://boomi.com/solutions/application/netsuite/
- features:
  - Slack Integration
  - Slack Messaging
  - Slack Notifications
  - Slack API
  - Collaboration Integration
  - Slack Webhooks
  name: Slack
  url: https://boomi.com/solutions/application/slack/
- features:
  - Workday Integration
  - HCM Integration
  - Human Capital Management
  - Workday API
  - Workday Studio
  - HR Data Sync
  - Payroll Integration
  name: Workday
  url: https://boomi.com/solutions/application/workday/
- features:
  - Stripe Integration
  - Payment Processing
  - Stripe API
  - Billing Integration
  - Subscription Management
  - Payment Data Sync
  name: Stripe
  url: https://boomi.com/connectors/
- features:
  - Snowflake Integration
  - Cloud Data Warehouse
  - Snowflake Connector
  - Data Loading
  - Analytics Integration
  - Snowflake SQL
  name: Snowflake
  url: https://boomi.com/connectors/
- features:
  - OpenAI Integration
  - ChatGPT Integration
  - LLM Connectivity
  - AI API Integration
  - GPT Models
  - Generative AI
  name: OpenAI
  url: https://boomi.com/connectors/
- features:
  - Shopify Integration
  - E-Commerce Integration
  - Order Sync
  - Product Catalog Sync
  - Shopify API
  - Retail Integration
  name: Shopify
  url: https://boomi.com/connectors/
- features:
  - Google Drive Integration
  - Google Workspace
  - File Sync
  - Google API
  - Document Management
  - Cloud Storage Integration
  name: Google Drive
  url: https://boomi.com/connectors/
- features:
  - Pinecone Integration
  - Vector Database
  - AI Embeddings
  - Semantic Search
  - RAG
  - Knowledge Base Storage
  name: Pinecone
  url: https://boomi.com/connectors/
json_schemas:
- name: Boomi AI Agent
  property_count: 12
  slug: boomi-ai-agent
- name: Atom
  property_count: 7
  slug: boomi-atom
- name: AtomInput
  property_count: 2
  slug: boomi-atominput
- name: AtomQueryResult
  property_count: 3
  slug: boomi-atomqueryresult
- name: DeployedPackage
  property_count: 7
  slug: boomi-deployedpackage
- name: DeployedPackageInput
  property_count: 3
  slug: boomi-deployedpackageinput
- name: DeployedPackageQueryResult
  property_count: 3
  slug: boomi-deployedpackagequeryresult
- name: Environment
  property_count: 4
  slug: boomi-environment
- name: EnvironmentInput
  property_count: 2
  slug: boomi-environmentinput
- name: EnvironmentQueryResult
  property_count: 3
  slug: boomi-environmentqueryresult
- name: ErrorResponse
  property_count: 2
  slug: boomi-errorresponse
- name: ExecutionRecord
  property_count: 7
  slug: boomi-executionrecord
- name: ExecutionRecordQueryResult
  property_count: 3
  slug: boomi-executionrecordqueryresult
- name: ExecutionRequest
  property_count: 3
  slug: boomi-executionrequest
- name: ExecutionRequestResult
  property_count: 2
  slug: boomi-executionrequestresult
- name: GoldenRecord
  property_count: 5
  slug: boomi-goldenrecord
- name: MessageItem
  property_count: 2
  slug: boomi-messageitem
- name: Model
  property_count: 6
  slug: boomi-model
- name: ModelField
  property_count: 4
  slug: boomi-modelfield
- name: ModelInput
  property_count: 2
  slug: boomi-modelinput
- name: MultiMessageRequest
  property_count: 1
  slug: boomi-multimessagerequest
- name: PackagedComponent
  property_count: 6
  slug: boomi-packagedcomponent
- name: PackagedComponentInput
  property_count: 4
  slug: boomi-packagedcomponentinput
- name: Boomi Integration Process
  property_count: 10
  slug: boomi-process
- name: ProcessInput
  property_count: 2
  slug: boomi-processinput
- name: ProcessQueryResult
  property_count: 3
  slug: boomi-processqueryresult
- name: ProcessSchedules
  property_count: 4
  slug: boomi-processschedules
- name: PublishResponse
  property_count: 2
  slug: boomi-publishresponse
- name: QuarantineEntry
  property_count: 5
  slug: boomi-quarantineentry
- name: QueryRequest
  property_count: 1
  slug: boomi-queryrequest
- name: Repository
  property_count: 4
  slug: boomi-repository
- name: RepositoryInput
  property_count: 2
  slug: boomi-repositoryinput
- name: SingleMessageRequest
  property_count: 0
  slug: boomi-singlemessagerequest
- name: Source
  property_count: 4
  slug: boomi-source
- name: SourceInput
  property_count: 2
  slug: boomi-sourceinput
json_structures:
- name: Boomi Structure
  property_count: 0
  slug: boomi-structure
jsonld:
- class_count: 0
  name: Boomi Context
  property_count: 11
  slug: boomi-context
layout: provider
mcp_servers:
- description: Remote MCP server at boomi.com over HTTP.
  name: Boomi MCP Server
  slug: boomi
modified: '2026-05-19'
name: Boomi
nav: Providers
network: true
overview: 'Boomi publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Atoms API, Components API, Deployments API, and 17 more. Tagged areas include AI Agents, Automation, B2B, Data Integration, and EDI.


  The Boomi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Boomi''s developer surface includes getting-started guide, authentication, GitHub presence, pricing, signup flow, engineering blog, training material, and 100 more developer resources.'
plans:
- name: Boomi Plans Pricing
  plan_count: 9
  slug: boomi-plans-pricing
- name: Boomi Price Estimates
  plan_count: 0
  slug: boomi-price-estimates
random_paper: 14
rate_limits:
- limit_count: 6
  name: Boomi Rate Limits
  slug: boomi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Boomi — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: boomi-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Boomi — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: boomi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Boomi API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: boomi-rules
score:
  band: exemplar
  composite: 69.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.34
  coverage:
    artifact_dirs: 48
    catalog_earned: 70.9
    catalog_earned_first_party: 12.0
    catalog_gap: 44.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 70.3
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 54.5
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/boomi/boomi-2026-06-20T173607.png
security:
- kind: authentication
  name: Boomi Authentication
  slug: boomi-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Boomi Domain Security
  slug: boomi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: boomi-create-repository
  slug: boomi-create-repository
- name: boomi-execute-and-query
  slug: boomi-execute-and-query
slug: boomi
tags:
- AI Agents
- Automation
- B2B
- Data Integration
- EDI
- Integration
- iPaaS
- Management
- MFT
- Platform
- Workflows
- Workflow Automation
use_cases:
- features:
  - Sales Order Processing
  - Invoice Management
  - Revenue Recognition
  - Accounts Receivable
  - Quote To Cash
  - Order Management
  name: Order-to-Cash
  url: https://boomi.com/solutions/
- features:
  - Procurement Integration
  - Purchase Orders
  - Supplier Management
  - Accounts Payable
  - Spend Management
  - Vendor Onboarding
  name: Source-to-Pay
  url: https://boomi.com/solutions/
- features:
  - HR Integration
  - Employee Onboarding
  - Offboarding
  - Payroll Integration
  - Workforce Management
  - HCM Integration
  name: Hire-to-Retire
  url: https://boomi.com/solutions/
- features:
  - COE
  - Integration Governance
  - Reusable Integration
  - Integration Standards
  - Platform Governance
  - Best Practices
  name: Integration Center of Excellence
  url: https://boomi.com/solutions/
- features:
  - AI Adoption
  - Generative AI
  - LLM Integration
  - AI Automation
  - AI Use Cases
  - Agentic AI
  name: Practical AI
  url: https://boomi.com/solutions/
- features:
  - Customer Data Integration
  - CRM Integration
  - Unified Customer Profile
  - Data Unification
  - Customer Insights
  - Omnichannel Data
  name: Customer 360
  url: https://boomi.com/solutions/
- features:
  - Merger Integration
  - System Consolidation
  - Divestiture
  - Application Rationalization
  - Post-Merger Integration
  - IT Integration
  name: M&A and Divestiture
  url: https://boomi.com/solutions/
- features:
  - ERP Migration
  - SAP Migration
  - ERP Integration
  - Legacy ERP
  - Cloud ERP
  - S/4HANA Migration
  name: ERP Modernization
  url: https://boomi.com/solutions/
- features:
  - Cloud Migration
  - Hybrid Integration
  - On-Premises To Cloud
  - Multi-Cloud Connectivity
  - Lift And Shift
  - Cloud-Native Integration
  name: Cloud Migration Connectivity
  url: https://boomi.com/solutions/
- features:
  - Mainframe Integration
  - Legacy System Connectivity
  - Application Modernization
  - Technical Debt Reduction
  - API Enablement
  - System Replacement
  name: Legacy Modernization
  url: https://boomi.com/solutions/
- features:
  - Supply Chain Integration
  - IoT Integration
  - Shop Floor Connectivity
  - MES Integration
  - Industry 4.0
  - ERP To MES
  name: Manufacturing
  url: https://boomi.com/solutions/
- features:
  - HL7
  - FHIR
  - EHR Integration
  - Patient Data Integration
  - Clinical Data Exchange
  - Healthcare Interoperability
  name: Healthcare and Life Sciences
  url: https://boomi.com/solutions/
- features:
  - POS Integration
  - Inventory Management
  - Omnichannel
  - E-Commerce Integration
  - Order Management
  - Supplier Integration
  name: Retail
  url: https://boomi.com/solutions/
- features:
  - Core Banking Integration
  - Payments Integration
  - Regulatory Compliance
  - FinTech Connectivity
  - Risk Data Integration
  - Open Banking
  name: Financial Services
  url: https://boomi.com/solutions/
- features:
  - Student Information Systems
  - LMS Integration
  - Campus Integration
  - SIS Connectivity
  - Enrollment Management
  - Research Data Integration
  name: Higher Education
  url: https://boomi.com/solutions/
- features:
  - Government Integration
  - Citizen Services
  - FISMA Compliance
  - FedRAMP
  - Agency Data Sharing
  - Digital Government
  name: Public Sector
  url: https://boomi.com/solutions/
website: https://boomi.com/
---
