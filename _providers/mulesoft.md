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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: MuleSoft Agentic Access
  operation_count: 15
  slug: mulesoft-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth through Anypoint Platform connected apps) giving AI assistants governed access to discover, govern and monitor APIs, agents, MCP servers and LLMs across an An
  name: MuleSoft Platform MCP Server
  slug: mulesoft-platform-mcp-server
- description: MuleSoft Anypoint Platform unifies API management with integration, providing a complete solution to connect any application, data source, or device with reusable APIs and integrations.
  name: MuleSoft Anypoint Platform
  slug: mulesoft
- description: The Anypoint Exchange API provides programmatic access to MuleSoft's asset marketplace, enabling discovery, publishing, and management of reusable integration assets including APIs, connectors, templa
  name: MuleSoft Anypoint Exchange API
  slug: mulesoft-anypoint-exchange-api
- description: The Anypoint Runtime Manager API provides programmatic control over Mule application deployments across CloudHub, Runtime Fabric, and hybrid deployment targets. It enables CI/CD automation for deployi
  name: MuleSoft Anypoint Runtime Manager API
  slug: mulesoft-anypoint-runtime-manager-api
- description: The Anypoint MQ API provides a cloud messaging service built on the Anypoint Platform for asynchronous messaging between Mule applications and other systems. It supports queues, exchanges, and dead-le
  name: MuleSoft Anypoint MQ API
  slug: mulesoft-anypoint-mq-api
- description: The Anypoint Design Center API provides access to the MuleSoft web-based API design environment for creating and editing API specifications in RAML and OAS formats. It supports project management, fil
  name: MuleSoft Anypoint Design Center API
  slug: mulesoft-anypoint-design-center-api
- baseURL: https://anypoint.mulesoft.com
  baseurl_source: declared
  description: Manage Mule applications deployed to CloudHub, Runtime Fabric, or hybrid targets. Includes operations for deploying, starting, stopping, and monitoring application instances.
  name: MuleSoft Applications API
  phrasing_intents:
  - id: listApplications
    intent: List CloudHub applications
    question: Which Mule applications are deployed to CloudHub in my environment?
  - id: createApplication
    intent: Deploy a new Mule app to CloudHub
    question: How do I deploy a new Mule application to CloudHub?
  - id: getApplication
    intent: Get a CloudHub app's details
    question: What runtime version and worker configuration does a CloudHub app have?
  - id: updateApplication
    intent: Update a CloudHub app's configuration
    question: Can I change the runtime version of an app already deployed to CloudHub?
  - id: deleteApplication
    intent: Delete a CloudHub app
    question: How do I delete a Mule application from CloudHub?
  - id: getApplicationStatus
    intent: Get a CloudHub app's worker status
    question: Are all the workers of my CloudHub app running?
  phrasing_ops: 6
  slug: mulesoft-applications-api
- baseURL: https://anypoint.mulesoft.com
  baseurl_source: declared
  description: Manage deployment environments within an organization. Environments provide isolated contexts for deploying and running Mule applications, such as Design, Sandbox, and Production.
  name: MuleSoft Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in an organization
    question: What environments exist in my Anypoint Platform organization?
  - id: createEnvironment
    intent: Create an environment
    question: How do I add a new sandbox or production environment to an organization?
  - id: getEnvironment
    intent: Get an environment's details
    question: What type and client ID does a specific environment have?
  - id: updateEnvironment
    intent: Rename or retag an environment
    question: Can I rename an existing environment?
  - id: deleteEnvironment
    intent: Delete an environment and its resources
    question: How do I delete an environment and everything deployed in it?
  phrasing_ops: 5
  slug: mulesoft-environments-api
- baseURL: https://anypoint.mulesoft.com
  baseurl_source: declared
  description: Manage organizations and business groups within the Anypoint Platform. Organizations are the top-level containers for all platform resources including environments, users, and applications.
  name: MuleSoft Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations and business groups
    question: Which organizations and business groups can I see?
  - id: getOrganization
    intent: Get an organization's details
    question: Who owns an organization and what entitlements does it have?
  - id: updateOrganization
    intent: Update an organization's settings
    question: Can I change an organization's session timeout or MFA requirement?
  - id: deleteOrganization
    intent: Delete a business group
    question: Can I delete a business group and its environments?
  phrasing_ops: 4
  slug: mulesoft-organizations-api
arazzos:
- description: Walk from organization to environment to the applications running in it.
  name: MuleSoft Audit Application Inventory
  slug: mulesoft-audit-application-inventory-workflow
- description: Confirm an application exists, delete it, then verify it is gone.
  name: MuleSoft Decommission Application
  slug: mulesoft-decommission-app-workflow
- description: Deploy a CloudHub application and poll its status until it reaches STARTED.
  name: MuleSoft Deploy Application and Poll Until Started
  slug: mulesoft-deploy-app-and-poll-status-workflow
- description: Read an organization, apply MFA and session-timeout settings, then confirm.
  name: MuleSoft Harden Organization Security
  slug: mulesoft-harden-organization-security-workflow
- description: Read an application's config in one environment and deploy a copy into another.
  name: MuleSoft Promote Application Between Environments
  slug: mulesoft-promote-app-between-environments-workflow
- description: Create a new Anypoint environment and deploy a CloudHub application into it.
  name: MuleSoft Provision Environment and Deploy Application
  slug: mulesoft-provision-environment-and-deploy-app-workflow
- description: Find an organization by name, fetch its details, and list its environments.
  name: MuleSoft Resolve Organization and List Environments
  slug: mulesoft-resolve-org-and-list-environments-workflow
- description: Delete an application from an environment, then delete the environment itself.
  name: MuleSoft Tear Down Environment
  slug: mulesoft-teardown-environment-workflow
- description: Update a CloudHub application's runtime version then verify it redeploys.
  name: MuleSoft Update Application Runtime and Verify
  slug: mulesoft-update-app-runtime-and-verify-workflow
- description: Find an environment by name and update it if it exists, otherwise create it.
  name: MuleSoft Upsert Environment
  slug: mulesoft-upsert-environment-workflow
artifact_total: 130
collections:
- collection_type: postman
  name: MuleSoft Anypoint Platform API
  slug: postman-mulesoft-anypoint-platform
- collection_type: open
  name: MuleSoft Anypoint Platform API
  slug: open-mulesoft-anypoint-platform
- collection_type: open
  name: MuleSoft Anypoint Platform Applications API
  slug: open-mulesoft-applications-api
- collection_type: open
  name: MuleSoft Anypoint Platform Applications Environments API
  slug: open-mulesoft-environments-api
- collection_type: open
  name: MuleSoft Anypoint Platform Applications Organizations API
  slug: open-mulesoft-organizations-api
common:
- group: build
  href: https://artifacts.apis.io/mulesoft/cli/mulesoft-cli.yml
  title: ''
  type: CLI
  url: cli/mulesoft-cli.yml
- group: operate
  href: https://artifacts.apis.io/mulesoft/changelog/mulesoft-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mulesoft-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mulesoft/scopes/mulesoft-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mulesoft-scopes.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/lifecycle/mulesoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mulesoft-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/mulesoft/packages/mulesoft-packages.yml
  title: ''
  type: Packages
  url: packages/mulesoft-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mulesoft.com/pricing
- group: design
  href: https://artifacts.apis.io/mulesoft/rules/mulesoft-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mulesoft-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/rules/mulesoft-rules.yml
  title: ''
  type: Spectral
  url: rules/mulesoft-rules.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/rules/mulesoft-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mulesoft-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/json-ld/mulesoft-anypoint-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mulesoft-anypoint-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/mulesoft/vocabulary/mulesoft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mulesoft-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/data-model/mulesoft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mulesoft-data-model.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/errors/mulesoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mulesoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/conformance/mulesoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mulesoft-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mulesoft/llms/mulesoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mulesoft-llms.txt
- group: agent
  href: https://artifacts.apis.io/mulesoft/well-known/mulesoft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mulesoft-well-known.yml
- group: other
  href: https://artifacts.apis.io/mulesoft/hosts/mulesoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mulesoft-hosts.yml
- group: build
  href: https://artifacts.apis.io/mulesoft/integrations/mulesoft-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mulesoft-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mulesoft/vendors/mulesoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mulesoft-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.mulesoft.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://www.mulesoft.com/api/security
- group: company
  title: ''
  type: Newsroom
  url: https://blogs.mulesoft.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.mulesoft.com/api/management
- group: commercial
  href: https://artifacts.apis.io/mulesoft/plans/mulesoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mulesoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mulesoft/rate-limits/mulesoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mulesoft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mulesoft/finops/mulesoft-finops.yml
  title: ''
  type: FinOps
  url: finops/mulesoft-finops.yml
- group: other
  href: https://artifacts.apis.io/mulesoft/vendor-facets/mulesoft-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/mulesoft-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://mulesoft.com
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/mulesoft/agentic-access/mulesoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mulesoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mulesoft/security/mulesoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mulesoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mulesoft/authentication/mulesoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mulesoft-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mulesoft/overview
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-audit-application-inventory-workflow.yml
  title: MuleSoft Audit Application Inventory
  type: Arazzo
  url: arazzo/mulesoft-audit-application-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-decommission-app-workflow.yml
  title: MuleSoft Decommission Application
  type: Arazzo
  url: arazzo/mulesoft-decommission-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-deploy-app-and-poll-status-workflow.yml
  title: MuleSoft Deploy Application and Poll Until Started
  type: Arazzo
  url: arazzo/mulesoft-deploy-app-and-poll-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-harden-organization-security-workflow.yml
  title: MuleSoft Harden Organization Security
  type: Arazzo
  url: arazzo/mulesoft-harden-organization-security-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-promote-app-between-environments-workflow.yml
  title: MuleSoft Promote Application Between Environments
  type: Arazzo
  url: arazzo/mulesoft-promote-app-between-environments-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-provision-environment-and-deploy-app-workflow.yml
  title: MuleSoft Provision Environment and Deploy Application
  type: Arazzo
  url: arazzo/mulesoft-provision-environment-and-deploy-app-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-resolve-org-and-list-environments-workflow.yml
  title: MuleSoft Resolve Organization and List Environments
  type: Arazzo
  url: arazzo/mulesoft-resolve-org-and-list-environments-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-teardown-environment-workflow.yml
  title: MuleSoft Tear Down Environment
  type: Arazzo
  url: arazzo/mulesoft-teardown-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-update-app-runtime-and-verify-workflow.yml
  title: MuleSoft Update Application Runtime and Verify
  type: Arazzo
  url: arazzo/mulesoft-update-app-runtime-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/arazzo/mulesoft-upsert-environment-workflow.yml
  title: MuleSoft Upsert Environment
  type: Arazzo
  url: arazzo/mulesoft-upsert-environment-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mulesoft
- group: start
  title: ''
  type: Portal
  url: https://www.mulesoft.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anypoint.mulesoft.com/exchange/portals/anypoint-platform/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mulesoft.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mulesoft.com/general/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.mulesoft.com/access-management/connected-apps-overview
- group: start
  title: ''
  type: Console
  url: https://anypoint.mulesoft.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.mulesoft.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mulesoft.com/release-notes/
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.mulesoft.com/
- group: operate
  title: ''
  type: Support
  url: https://help.mulesoft.com/s/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mulesoft.com/legal/terms/EULA
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mulesoft
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/mule
- group: build
  title: ''
  type: SDKs
  url: https://docs.mulesoft.com/mule-sdk/latest/
- group: other
  title: ''
  type: Glossary
  url: https://docs.mulesoft.com/general/glossary
- group: start
  title: ''
  type: Signup
  url: https://anypoint.mulesoft.com/login/signup?apintent=generic
- group: start
  title: ''
  type: Login
  url: https://anypoint.mulesoft.com/login/signin?apintent=generic
- group: company
  title: ''
  type: Partners
  url: https://www.mulesoft.com/integration-partner/partnermax-retirement
- group: design
  href: https://artifacts.apis.io/mulesoft/rules/mulesoft-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mulesoft-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mulesoft/vocabulary/mulesoft-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/mulesoft-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.mulesoft.com/llms.txt
- group: other
  href: https://artifacts.apis.io/mulesoft/compliance/mulesoft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mulesoft-compliance.yml
created: '2026-03-18'
description: MuleSoft Anypoint Platform is an enterprise integration and API management platform offering an API gateway, design center, exchange marketplace, and monitoring for hybrid deployments connecting applications and data.
examples:
- key_count: 8
  name: MuleSoft Anypoint Platform Application Create Example
  slug: mulesoft-anypoint-platform-application-create-example
- key_count: 19
  name: MuleSoft Anypoint Platform Application Example
  slug: mulesoft-anypoint-platform-application-example
- key_count: 4
  name: MuleSoft Anypoint Platform Application Status Example
  slug: mulesoft-anypoint-platform-application-status-example
- key_count: 7
  name: MuleSoft Anypoint Platform Application Update Example
  slug: mulesoft-anypoint-platform-application-update-example
- key_count: 3
  name: MuleSoft Anypoint Platform Entitlements Example
  slug: mulesoft-anypoint-platform-entitlements-example
- key_count: 2
  name: MuleSoft Anypoint Platform Environment Create Example
  slug: mulesoft-anypoint-platform-environment-create-example
- key_count: 8
  name: MuleSoft Anypoint Platform Environment Example
  slug: mulesoft-anypoint-platform-environment-example
- key_count: 2
  name: MuleSoft Anypoint Platform Environment Update Example
  slug: mulesoft-anypoint-platform-environment-update-example
- key_count: 2
  name: MuleSoft Anypoint Platform Error Example
  slug: mulesoft-anypoint-platform-error-example
- key_count: 16
  name: MuleSoft Anypoint Platform Organization Example
  slug: mulesoft-anypoint-platform-organization-example
- key_count: 4
  name: MuleSoft Anypoint Platform Organization Update Example
  slug: mulesoft-anypoint-platform-organization-update-example
- key_count: 2
  name: MuleSoft Anypoint Platform Resource Allocation Example
  slug: mulesoft-anypoint-platform-resource-allocation-example
- key_count: 3
  name: MuleSoft Anypoint Platform Subscription Example
  slug: mulesoft-anypoint-platform-subscription-example
- key_count: 2
  name: MuleSoft Anypoint Platform Worker Config Example
  slug: mulesoft-anypoint-platform-worker-config-example
- key_count: 6
  name: MuleSoft Createapplication Example
  slug: mulesoft-createapplication-example
- key_count: 6
  name: MuleSoft Createenvironment Example
  slug: mulesoft-createenvironment-example
- key_count: 6
  name: MuleSoft Getapplication Example
  slug: mulesoft-getapplication-example
- key_count: 6
  name: MuleSoft Getapplicationstatus Example
  slug: mulesoft-getapplicationstatus-example
- key_count: 6
  name: MuleSoft Getenvironment Example
  slug: mulesoft-getenvironment-example
- key_count: 6
  name: MuleSoft Getorganization Example
  slug: mulesoft-getorganization-example
- key_count: 6
  name: MuleSoft Listapplications Example
  slug: mulesoft-listapplications-example
- key_count: 6
  name: MuleSoft Listenvironments Example
  slug: mulesoft-listenvironments-example
- key_count: 6
  name: MuleSoft Listorganizations Example
  slug: mulesoft-listorganizations-example
- key_count: 6
  name: MuleSoft Updateapplication Example
  slug: mulesoft-updateapplication-example
- key_count: 6
  name: MuleSoft Updateenvironment Example
  slug: mulesoft-updateenvironment-example
- key_count: 6
  name: MuleSoft Updateorganization Example
  slug: mulesoft-updateorganization-example
features:
- description: Enterprise-grade API gateway for securing, governing, and managing API traffic across cloud and on-premises environments.
  name: API Gateway
- description: Centralized marketplace for discovering, sharing, and reusing APIs, connectors, templates, and integration assets across the organization.
  name: Anypoint Exchange
- description: Web-based API design environment for creating and editing API specifications in RAML and OAS formats with real-time collaboration.
  name: Design Center
- description: Unified management console for deploying, monitoring, and managing Mule applications across CloudHub, Runtime Fabric, and hybrid targets.
  name: Runtime Manager
- description: Cloud-native messaging service supporting queues, exchanges, and dead-letter queues for reliable asynchronous integration patterns.
  name: Anypoint MQ
- description: Powerful data transformation language for mapping and converting data between formats within Mule integration flows.
  name: DataWeave
- description: Eclipse-based IDE for building Mule applications with visual flow design and integrated debugging capabilities.
  name: Anypoint Studio
- description: Browser-based low-code tool for building simple integrations and automations without needing Anypoint Studio.
  name: Flow Designer
- description: Policy enforcement and governance framework for ensuring API consistency, security, and compliance across the platform.
  name: API Governance
- description: Real-time visibility into API and integration performance with dashboards, alerts, and log management.
  name: Anypoint Monitoring
finops:
- has_sources: true
  method: generated
  name: MuleSoft Finops
  primary_unit: ''
  service_category: Integration Platform / API Management
  slug: mulesoft-finops
  template: false
image: /assets/icons/mulesoft.png
integrations:
- description: Native integration with Salesforce CRM, Service Cloud, and Marketing Cloud for bidirectional data sync and event-driven workflows.
  name: Salesforce
- description: Pre-built connector for SAP ERP, S/4HANA, and BTP enabling real-time data exchange with SAP systems.
  name: SAP
- description: Connector for syncing HR, finance, and planning data between Workday and other enterprise applications.
  name: Workday
- description: Integration with ServiceNow ITSM and ITOM for automated ticket creation, incident management, and CMDB sync.
  name: ServiceNow
- description: Connectors for Amazon S3, SQS, SNS, Lambda, and other AWS services for hybrid cloud integration.
  name: AWS
- description: Integration with Azure Service Bus, Blob Storage, SQL Database, and Active Directory services.
  name: Microsoft Azure
- description: Connector for sending notifications, creating channels, and automating workflows within Slack workspaces.
  name: Slack
- description: Pre-built connector for Oracle NetSuite ERP enabling financial, inventory, and order management integration.
  name: NetSuite
json_schemas:
- name: ApplicationCreate
  property_count: 8
  slug: mulesoft-anypoint-platform-application-create
- name: Application
  property_count: 19
  slug: mulesoft-anypoint-platform-application
- name: ApplicationStatus
  property_count: 4
  slug: mulesoft-anypoint-platform-application-status
- name: ApplicationUpdate
  property_count: 7
  slug: mulesoft-anypoint-platform-application-update
- name: Entitlements
  property_count: 3
  slug: mulesoft-anypoint-platform-entitlements
- name: EnvironmentCreate
  property_count: 2
  slug: mulesoft-anypoint-platform-environment-create
- name: Environment
  property_count: 8
  slug: mulesoft-anypoint-platform-environment
- name: EnvironmentUpdate
  property_count: 2
  slug: mulesoft-anypoint-platform-environment-update
- name: Error
  property_count: 2
  slug: mulesoft-anypoint-platform-error
- name: Organization
  property_count: 16
  slug: mulesoft-anypoint-platform-organization
- name: OrganizationUpdate
  property_count: 4
  slug: mulesoft-anypoint-platform-organization-update
- name: ResourceAllocation
  property_count: 2
  slug: mulesoft-anypoint-platform-resource-allocation
- name: Subscription
  property_count: 3
  slug: mulesoft-anypoint-platform-subscription
- name: WorkerConfig
  property_count: 2
  slug: mulesoft-anypoint-platform-worker-config
- name: MuleSoft Anypoint Application
  property_count: 27
  slug: mulesoft-application
- name: ApplicationCreate
  property_count: 9
  slug: mulesoft-applicationcreate
- name: ApplicationStatus
  property_count: 4
  slug: mulesoft-applicationstatus
- name: ApplicationUpdate
  property_count: 8
  slug: mulesoft-applicationupdate
- name: Entitlements
  property_count: 9
  slug: mulesoft-entitlements
- name: Environment
  property_count: 8
  slug: mulesoft-environment
- name: EnvironmentCreate
  property_count: 2
  slug: mulesoft-environmentcreate
- name: EnvironmentUpdate
  property_count: 2
  slug: mulesoft-environmentupdate
- name: Error
  property_count: 2
  slug: mulesoft-error
- name: Organization
  property_count: 18
  slug: mulesoft-organization
- name: OrganizationUpdate
  property_count: 4
  slug: mulesoft-organizationupdate
- name: ResourceAllocation
  property_count: 2
  slug: mulesoft-resourceallocation
- name: Subscription
  property_count: 3
  slug: mulesoft-subscription
- name: WorkerConfig
  property_count: 2
  slug: mulesoft-workerconfig
json_structures:
- name: MuleSoft Anypoint Platform Application Create Structure
  property_count: 8
  slug: mulesoft-anypoint-platform-application-create-structure
- name: MuleSoft Anypoint Platform Application Status Structure
  property_count: 4
  slug: mulesoft-anypoint-platform-application-status-structure
- name: MuleSoft Anypoint Platform Application Structure
  property_count: 19
  slug: mulesoft-anypoint-platform-application-structure
- name: MuleSoft Anypoint Platform Application Update Structure
  property_count: 7
  slug: mulesoft-anypoint-platform-application-update-structure
- name: MuleSoft Anypoint Platform Entitlements Structure
  property_count: 3
  slug: mulesoft-anypoint-platform-entitlements-structure
- name: MuleSoft Anypoint Platform Environment Create Structure
  property_count: 2
  slug: mulesoft-anypoint-platform-environment-create-structure
- name: MuleSoft Anypoint Platform Environment Structure
  property_count: 8
  slug: mulesoft-anypoint-platform-environment-structure
- name: MuleSoft Anypoint Platform Environment Update Structure
  property_count: 2
  slug: mulesoft-anypoint-platform-environment-update-structure
- name: MuleSoft Anypoint Platform Error Structure
  property_count: 2
  slug: mulesoft-anypoint-platform-error-structure
- name: MuleSoft Anypoint Platform Organization Structure
  property_count: 16
  slug: mulesoft-anypoint-platform-organization-structure
- name: MuleSoft Anypoint Platform Organization Update Structure
  property_count: 4
  slug: mulesoft-anypoint-platform-organization-update-structure
- name: MuleSoft Anypoint Platform Resource Allocation Structure
  property_count: 2
  slug: mulesoft-anypoint-platform-resource-allocation-structure
- name: MuleSoft Anypoint Platform Subscription Structure
  property_count: 3
  slug: mulesoft-anypoint-platform-subscription-structure
- name: MuleSoft Anypoint Platform Worker Config Structure
  property_count: 2
  slug: mulesoft-anypoint-platform-worker-config-structure
- name: MuleSoft Structure
  property_count: 0
  slug: mulesoft-structure
jsonld:
- class_count: 0
  name: Mulesoft Anypoint Platform Context
  property_count: 0
  slug: mulesoft-anypoint-platform-context
- class_count: 0
  name: Mulesoft Context
  property_count: 7
  slug: mulesoft-context
layout: provider
mcp_servers:
- description: 'MuleSoft publishes two first-party MCP servers: MuleSoft Platform MCP Server (remote, Streamable HTTP, OAuth via Anypoint connected apps; no DCR) and MuleSoft DX MCP Server (local stdio via npx muleso'
  name: MuleSoft MCP Servers
  slug: mulesoft-mcp-servers
modified: '2026-09-16'
name: MuleSoft
nav: Providers
network: true
overview: 'MuleSoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Environments API, Organizations API, and 6 more. Tagged areas include API Gateway, API Management, Enterprise, and Integration.


  The MuleSoft catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  MuleSoft''s developer surface includes CLI, changelog, pricing, authentication, developer portal, documentation, getting-started guide, and 59 more developer resources.'
plans:
- name: MuleSoft Plans Pricing
  plan_count: 4
  slug: mulesoft-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: MuleSoft Rate Limits
  slug: mulesoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: MuleSoft — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: mulesoft-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: MuleSoft API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: mulesoft-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: MuleSoft API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: mulesoft-spectral-rules
scopes:
- name: MuleSoft Scopes
  scope_count: 14
  slug: mulesoft-scopes
  summary_line: 14 scopes
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.21
  coverage:
    artifact_dirs: 47
    catalog_earned: 52.4
    catalog_earned_first_party: 0.0
    catalog_gap: 62.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 73.4
    developer_ergonomics: 73.3
    discoverability: 61.7
    operational_transparency: 42.9
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mulesoft/mulesoft-2026-06-20T185854.png
security:
- kind: authentication
  name: MuleSoft Authentication
  slug: mulesoft-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MuleSoft Domain Security
  slug: mulesoft-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mulesoft
tags:
- API Gateway
- API Management
- Enterprise
- Integration
use_cases:
- description: Connect SaaS and on-premises applications to create unified business processes and eliminate data silos.
  name: Application Integration
- description: Build reusable APIs organized in system, process, and experience layers to accelerate digital transformation.
  name: API-Led Connectivity
- description: Automate partner onboarding and EDI/AS2 data exchange with trading partners using pre-built connectors.
  name: B2B Integration
- description: Migrate on-premises integrations to the cloud while maintaining connectivity with legacy systems.
  name: Cloud Migration
- description: Unify customer data across CRM, ERP, and marketing systems to create a single view of the customer.
  name: Customer 360
- description: Connect AI agents to enterprise systems, models, and vector stores to orchestrate complex agentic workflows.
  name: AI Agent Integration
website: https://mulesoft.com
---
