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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 257
  human_in_the_loop: 15
  name: Aiven Agentic Access
  operation_count: 495
  slug: aiven-agentic-access
  summary_line: 495 operations · 257 acting · 15 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Account API from Aiven — 23 operation(s) for account.
  name: Aiven Account API
  slug: aiven-account-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Application_Users API from Aiven — 4 operation(s) for application_users.
  name: Aiven Application_Users API
  slug: aiven-application-users-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Authentication_Methods API from Aiven — 2 operation(s) for authentication_methods.
  name: Aiven Authentication_Methods API
  slug: aiven-authentication-methods-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Billing API from Aiven — 4 operation(s) for billing.
  name: Aiven Billing API
  slug: aiven-billing-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The BillingGroup API from Aiven — 12 operation(s) for billinggroup.
  name: Aiven BillingGroup API
  slug: aiven-billinggroup-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Cloud_platforms API from Aiven — 4 operation(s) for cloud_platforms.
  name: Aiven Cloud_platforms API
  slug: aiven-cloud-platforms-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Custom_Cloud API from Aiven — 4 operation(s) for custom_cloud.
  name: Aiven Custom_Cloud API
  slug: aiven-custom-cloud-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Domains API from Aiven — 3 operation(s) for domains.
  name: Aiven Domains API
  slug: aiven-domains-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Groups API from Aiven — 3 operation(s) for groups.
  name: Aiven Groups API
  slug: aiven-groups-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Organization_Vpc API from Aiven — 9 operation(s) for organization_vpc.
  name: Aiven Organization_Vpc API
  slug: aiven-organization-vpc-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The OrganizationBillingGroup API from Aiven — 10 operation(s) for organizationbillinggroup.
  name: Aiven OrganizationBillingGroup API
  slug: aiven-organizationbillinggroup-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The OrganizationEmissions API from Aiven — 1 operation(s) for organizationemissions.
  name: Aiven OrganizationEmissions API
  slug: aiven-organizationemissions-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The OrganizationPaymentMethod API from Aiven — 7 operation(s) for organizationpaymentmethod.
  name: Aiven OrganizationPaymentMethod API
  slug: aiven-organizationpaymentmethod-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Organizations API from Aiven — 12 operation(s) for organizations.
  name: Aiven Organizations API
  slug: aiven-organizations-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Payment API from Aiven — 2 operation(s) for payment.
  name: Aiven Payment API
  slug: aiven-payment-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Permissions API from Aiven — 1 operation(s) for permissions.
  name: Aiven Permissions API
  slug: aiven-permissions-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Project API from Aiven — 27 operation(s) for project.
  name: Aiven Project API
  slug: aiven-project-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Project_Billing API from Aiven — 3 operation(s) for project_billing.
  name: Aiven Project_Billing API
  slug: aiven-project-billing-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Project_Key_Management API from Aiven — 1 operation(s) for project_key_management.
  name: Aiven Project_Key_Management API
  slug: aiven-project-key-management-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Secrets API from Aiven — 5 operation(s) for secrets.
  name: Aiven Secrets API
  slug: aiven-secrets-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Service API from Aiven — 34 operation(s) for service.
  name: Aiven Service API
  slug: aiven-service-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_ClickHouse API from Aiven — 8 operation(s) for service:_clickhouse.
  name: Aiven Service:_ClickHouse API
  slug: aiven-service-clickhouse-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Flink API from Aiven — 20 operation(s) for service:_flink.
  name: Aiven Service:_Flink API
  slug: aiven-service-flink-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service_Integrations API from Aiven — 7 operation(s) for service_integrations.
  name: Aiven Service_Integrations API
  slug: aiven-service-integrations-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Kafka API from Aiven — 34 operation(s) for service:_kafka.
  name: Aiven Service:_Kafka API
  slug: aiven-service-kafka-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Kafka_MirrorMaker API from Aiven — 2 operation(s) for service:_kafka_mirrormaker.
  name: Aiven Service:_Kafka_MirrorMaker API
  slug: aiven-service-kafka-mirrormaker-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Service:_MySQL API from Aiven — 5 operation(s) for service:_mysql.
  name: Aiven Service:_MySQL API
  slug: aiven-service-mysql-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_OpenSearch API from Aiven — 19 operation(s) for service:_opensearch.
  name: Aiven Service:_OpenSearch API
  slug: aiven-service-opensearch-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Service:_PostgreSQL API from Aiven — 9 operation(s) for service:_postgresql.
  name: Aiven Service:_PostgreSQL API
  slug: aiven-service-postgresql-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Thanos API from Aiven — 1 operation(s) for service:_thanos.
  name: Aiven Service:_Thanos API
  slug: aiven-service-thanos-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The StaticIP API from Aiven — 4 operation(s) for staticip.
  name: Aiven StaticIP API
  slug: aiven-staticip-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Ticket_[deprecated] API from Aiven — 3 operation(s) for ticket_[deprecated].
  name: Aiven Ticket_[deprecated] API
  slug: aiven-ticket-deprecated-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Upgrade_pipeline API from Aiven — 3 operation(s) for upgrade_pipeline.
  name: Aiven Upgrade_pipeline API
  slug: aiven-upgrade-pipeline-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Users API from Aiven — 31 operation(s) for users.
  name: Aiven Users API
  slug: aiven-users-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The AIGateway API from Aiven — 4 operation(s) for aigateway.
  name: Aiven AI Gateway API
  slug: aiven-aigateway-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Kafka_Connect_Custom_Plugins API from Aiven — 12 operation(s) for kafka_connect_custom_plugins.
  name: Aiven Kafka Connect Custom Plugins API
  slug: aiven-kafka-connect-custom-plugins-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The OAuth2 API from Aiven — 1 operation(s) for oauth2.
  name: Aiven O Auth2 API
  slug: aiven-oauth2-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Application API from Aiven — 1 operation(s) for service:_application.
  name: 'Aiven Service: Application API'
  slug: aiven-service-application-api
- baseURL: https://api.aiven.io/v1
  baseurl_source: declared
  description: The Service:_Managed_Agents API from Aiven — 8 operation(s) for service:_managed_agents.
  name: 'Aiven Service: Managed Agents API'
  slug: aiven-service-managed-agents-api
artifact_total: 249
collections:
- collection_type: open
  name: Aiven API Documentation Account API
  slug: open-aiven-account-api
- collection_type: open
  name: Aiven API Documentation Account Application_Users API
  slug: open-aiven-application-users-api
- collection_type: open
  name: Aiven API Documentation Account Authentication_Methods API
  slug: open-aiven-authentication-methods-api
- collection_type: open
  name: Aiven API Documentation Account Billing API
  slug: open-aiven-billing-api
- collection_type: open
  name: Aiven API Documentation Account BillingGroup API
  slug: open-aiven-billinggroup-api
- collection_type: open
  name: Aiven API Documentation Account Cloud_platforms API
  slug: open-aiven-cloud-platforms-api
- collection_type: open
  name: Aiven API Documentation Account Custom_Cloud API
  slug: open-aiven-custom-cloud-api
- collection_type: open
  name: Aiven API Documentation Account Domains API
  slug: open-aiven-domains-api
- collection_type: open
  name: Aiven API Documentation Account Groups API
  slug: open-aiven-groups-api
- collection_type: open
  name: Aiven API Documentation Account Organization_Vpc API
  slug: open-aiven-organization-vpc-api
- collection_type: open
  name: Aiven API Documentation Account OrganizationBillingGroup API
  slug: open-aiven-organizationbillinggroup-api
- collection_type: open
  name: Aiven API Documentation Account OrganizationEmissions API
  slug: open-aiven-organizationemissions-api
- collection_type: open
  name: Aiven API Documentation Account OrganizationPaymentMethod API
  slug: open-aiven-organizationpaymentmethod-api
- collection_type: open
  name: Aiven API Documentation Account Organizations API
  slug: open-aiven-organizations-api
- collection_type: open
  name: Aiven API Documentation Account Payment API
  slug: open-aiven-payment-api
- collection_type: open
  name: Aiven API Documentation Account Permissions API
  slug: open-aiven-permissions-api
- collection_type: open
  name: Aiven API Documentation Account Project API
  slug: open-aiven-project-api
- collection_type: open
  name: Aiven API Documentation Account Project_Billing API
  slug: open-aiven-project-billing-api
- collection_type: open
  name: Aiven API Documentation Account Project_Key_Management API
  slug: open-aiven-project-key-management-api
- collection_type: open
  name: Aiven API Documentation Account Secrets API
  slug: open-aiven-secrets-api
- collection_type: open
  name: Aiven API Documentation Account Service API
  slug: open-aiven-service-api
- collection_type: open
  name: Aiven API Documentation Account Service:_ClickHouse API
  slug: open-aiven-service-clickhouse-api
- collection_type: open
  name: Aiven API Documentation Account Service:_Flink API
  slug: open-aiven-service-flink-api
- collection_type: open
  name: Aiven API Documentation Account Service_Integrations API
  slug: open-aiven-service-integrations-api
- collection_type: open
  name: Aiven API Documentation Account Service:_Kafka API
  slug: open-aiven-service-kafka-api
- collection_type: open
  name: Aiven API Documentation Account Service:_Kafka_MirrorMaker API
  slug: open-aiven-service-kafka-mirrormaker-api
- collection_type: open
  name: Aiven API Documentation Account Service:_MySQL API
  slug: open-aiven-service-mysql-api
- collection_type: open
  name: Aiven API Documentation Account Service:_OpenSearch API
  slug: open-aiven-service-opensearch-api
- collection_type: open
  name: Aiven API Documentation Account Service:_PostgreSQL API
  slug: open-aiven-service-postgresql-api
- collection_type: open
  name: Aiven API Documentation Account Service:_Thanos API
  slug: open-aiven-service-thanos-api
- collection_type: open
  name: Aiven API Documentation Account StaticIP API
  slug: open-aiven-staticip-api
- collection_type: open
  name: Aiven API Documentation Account Ticket_[deprecated] API
  slug: open-aiven-ticket-deprecated-api
- collection_type: open
  name: Aiven API Documentation Account Upgrade_pipeline API
  slug: open-aiven-upgrade-pipeline-api
- collection_type: open
  name: Aiven API Documentation Account Users API
  slug: open-aiven-users-api
common:
- group: start
  title: ''
  type: Login
  url: https://console.azure.aiven.io/login
- group: start
  title: ''
  type: SignUp
  url: https://console.aiven.io/signup?campaign=mcp
- group: design
  href: https://artifacts.apis.io/aiven/rules/aiven-rules.yml
  title: ''
  type: Spectral
  url: rules/aiven-rules.yml
- group: design
  href: https://artifacts.apis.io/aiven/rules/aiven-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aiven-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aiven/json-ld/aiven-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiven-context.jsonld
- group: agent
  href: https://artifacts.apis.io/aiven/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiven/data-model/aiven-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiven-data-model.yml
- group: build
  href: https://artifacts.apis.io/aiven/cli/aiven-cli.yml
  title: ''
  type: CLI
  url: cli/aiven-cli.yml
- group: operate
  href: https://artifacts.apis.io/aiven/changelog/aiven-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aiven-changelog.yml
- group: operate
  href: https://artifacts.apis.io/aiven/lifecycle/aiven-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aiven-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiven/lifecycle/aiven-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aiven-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiven/errors/aiven-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiven-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiven/conformance/aiven-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiven-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiven/llms/aiven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiven-llms.txt
- group: auth
  href: https://artifacts.apis.io/aiven/well-known/aiven-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiven-security.txt
- group: auth
  href: https://artifacts.apis.io/aiven/well-known/aiven-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiven-console-security.txt
- group: agent
  href: https://artifacts.apis.io/aiven/well-known/aiven-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiven-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiven/hosts/aiven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiven-hosts.yml
- group: build
  href: https://artifacts.apis.io/aiven/integrations/aiven-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aiven-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aiven/vendors/aiven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiven-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiven.io/terms
- group: operate
  title: ''
  type: Support
  url: https://support.aiven.io/auth/v3/signin?brand_id=20045000763537&locale=en-us&return_to=https%3A%2F%2Fsupport.aiven.io%2Fhc%2Fen-us&role=end_user
- group: auth
  title: ''
  type: Security
  url: https://aiven.io/blog/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiven.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://aiven.io/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aiven.io/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://aiven.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://aiven.io/docs/tools/mcp-server
- group: docs
  title: ''
  type: APIReference
  url: https://api.aiven.io/doc/
- group: other
  href: https://artifacts.apis.io/aiven/capabilities/aiven-capability-edges.yml
  title: Aiven Business Capability Map
  type: CapabilityMap
  url: capabilities/aiven-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aiven/agentic-access/aiven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiven-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aiven/security/aiven-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aiven-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aiven/security/aiven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiven-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aiven/authentication/aiven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiven-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiven/scopes/aiven-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiven-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://aiven.io
- group: docs
  title: ''
  type: Documentation
  url: https://aiven.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/aiven
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Aiven-Open
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aiven
- group: company
  title: ''
  type: Blog
  url: https://aiven.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aiven.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aiven.io
- group: other
  title: ''
  type: X
  url: https://x.com/aiven_io
- group: design
  href: https://artifacts.apis.io/aiven/vocabulary/aiven-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiven-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiven/json-ld/aiven-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/aiven-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/aiven/plans/aiven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aiven/rate-limits/aiven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiven/finops/aiven-finops.yml
  title: ''
  type: FinOps
  url: finops/aiven-finops.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://aiven.io/docs/tools/mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aiven-open/aiven-skills-bundle
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aiven/aiven-ai-plugins
created: '2026-06-13'
description: Aiven is a managed open-source data infrastructure platform that enables developers and organizations to provision, operate, and scale open-source data services across all major cloud providers. The platform offers fully managed Apache Kafka, PostgreSQL, OpenSearch, Redis, MySQL, ClickHouse, and other data technologies through a unified REST API and console. Aiven handles infrastructure provisioning, backups, upgrades, monitoring, and security so teams can focus on building applications rather than managing infrastructure. Pricing is all-inclusive and hourly-billed, covering VMs, networking, backups, and maintenance with no hidden fees across Free, Developer, Startup, Business, and Premium tiers.
examples:
- key_count: 4
  name: Aiven Create Kafka Service
  slug: aiven-create-kafka-service
- key_count: 4
  name: Aiven Create Postgresql Service
  slug: aiven-create-postgresql-service
- key_count: 4
  name: Aiven Create Project
  slug: aiven-create-project
- key_count: 4
  name: Aiven List Services
  slug: aiven-list-services
finops:
- has_sources: true
  method: derived
  name: Aiven Finops
  primary_unit: service plan
  service_category: ''
  slug: aiven-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aiven.png
json_schemas:
- name: AccountAuthenticationMethodCreateRequestBody
  property_count: 20
  slug: aiven-account-auth
- name: AIGatewayKeyCreateResponse
  property_count: 8
  slug: aiven-aigateway-key-create-response
- name: AIGatewayKeyGetResponse
  property_count: 1
  slug: aiven-aigateway-key-get-response
- name: AIGatewayKeyListResponse
  property_count: 5
  slug: aiven-aigateway-key-list-response
- name: AIGatewayKeyUpdateResponse
  property_count: 7
  slug: aiven-aigateway-key-update-response
- name: AIGatewayModelListResponse
  property_count: 1
  slug: aiven-aigateway-model-list-response
- name: AIGatewayUsageGetResponse
  property_count: 1
  slug: aiven-aigateway-usage-get-response
- name: ApplicationUserAccessTokenCreateRequestBody
  property_count: 5
  slug: aiven-application-user-access-token-create-request-body
- name: ApplicationUserAccessTokensListResponse
  property_count: 1
  slug: aiven-application-user-access-tokens-list-response
- name: ApplicationUserCreateResponse
  property_count: 5
  slug: aiven-application-user-create-response
- name: ApplicationUserGetResponse
  property_count: 5
  slug: aiven-application-user-get-response
- name: ApplicationUserUpdateResponse
  property_count: 5
  slug: aiven-application-user-update-response
- name: ApplicationUsersListResponse
  property_count: 1
  slug: aiven-application-users-list-response
- name: BankTransferGetResponse
  property_count: 7
  slug: aiven-bank-transfer-get-response
- name: BankTransferListResponse
  property_count: 1
  slug: aiven-bank-transfer-list-response
- name: BillingGroupCreateRequestBody
  property_count: 17
  slug: aiven-billing-group
- name: CMKAccessCheckTriggerResponse
  property_count: 1
  slug: aiven-cmkaccess-check-trigger-response
- name: CMKAccessorsListResponse
  property_count: 1
  slug: aiven-cmkaccessors-list-response
- name: CMKCreateResponse
  property_count: 3
  slug: aiven-cmkcreate-response
- name: CMKDeleteResponse
  property_count: 1
  slug: aiven-cmkdelete-response
- name: CMKListResponse
  property_count: 1
  slug: aiven-cmklist-response
- name: CMKUpdateResponse
  property_count: 1
  slug: aiven-cmkupdate-response
- name: CreditCardCreateResponse
  property_count: 10
  slug: aiven-credit-card-create-response
- name: CreditCardDeleteResponse
  property_count: 10
  slug: aiven-credit-card-delete-response
- name: CreditCardGetResponse
  property_count: 10
  slug: aiven-credit-card-get-response
- name: CreditCardListResponse
  property_count: 1
  slug: aiven-credit-card-list-response
- name: CustomCloudEnvironmentCreateRequestBody
  property_count: 7
  slug: aiven-custom-cloud-environment-create-request-body
- name: CustomCloudEnvironmentCreateResponse
  property_count: 3
  slug: aiven-custom-cloud-environment-create-response
- name: CustomCloudEnvironmentGetResponse
  property_count: 3
  slug: aiven-custom-cloud-environment-get-response
- name: CustomCloudEnvironmentProvisionResponse
  property_count: 3
  slug: aiven-custom-cloud-environment-provision-response
- name: CustomCloudEnvironmentUpdateRequestBody
  property_count: 10
  slug: aiven-custom-cloud-environment-update-request-body
- name: CustomCloudEnvironmentUpdateResponse
  property_count: 3
  slug: aiven-custom-cloud-environment-update-response
- name: KafkaConnectCustomPluginFileCreateResponse
  property_count: 15
  slug: aiven-kafka-connect-custom-plugin-file-create-response
- name: KafkaConnectCustomPluginFileGetLatestResponse
  property_count: 14
  slug: aiven-kafka-connect-custom-plugin-file-get-latest-response
- name: KafkaConnectCustomPluginFileGetResponse
  property_count: 17
  slug: aiven-kafka-connect-custom-plugin-file-get-response
- name: KafkaConnectCustomPluginFileListByNameResponse
  property_count: 1
  slug: aiven-kafka-connect-custom-plugin-file-list-by-name-response
- name: KafkaConnectCustomPluginFileListResponse
  property_count: 1
  slug: aiven-kafka-connect-custom-plugin-file-list-response
- name: KafkaConnectCustomPluginFileUpdateResponse
  property_count: 14
  slug: aiven-kafka-connect-custom-plugin-file-update-response
- name: ListCloudsResponse
  property_count: 3
  slug: aiven-list-clouds-response
- name: ListProjectCloudsResponse
  property_count: 3
  slug: aiven-list-project-clouds-response
- name: ManagedAgentsAgentListResponse
  property_count: 1
  slug: aiven-managed-agents-agent-list-response
- name: ManagedAgentsAgentScheduleCreateRequestBody
  property_count: 6
  slug: aiven-managed-agents-agent-schedule-create-request-body
- name: ManagedAgentsAgentScheduleCreateResponse
  property_count: 10
  slug: aiven-managed-agents-agent-schedule-create-response
- name: ManagedAgentsAgentScheduleUpdateResponse
  property_count: 10
  slug: aiven-managed-agents-agent-schedule-update-response
- name: ManagedAgentsAgentUpdateResponse
  property_count: 6
  slug: aiven-managed-agents-agent-update-response
- name: ManagedAgentsIntegrationCatalogResponse
  property_count: 1
  slug: aiven-managed-agents-integration-catalog-response
- name: MySQLAccountQueryOptimizeRequestBody
  property_count: 5
  slug: aiven-my-sqlaccount-query-optimize-request-body
- name: MySQLAccountQueryOptimizeResponse
  property_count: 1
  slug: aiven-my-sqlaccount-query-optimize-response
- name: MySQLServiceMetadataValidateRequestBody
  property_count: 2
  slug: aiven-my-sqlservice-metadata-validate-request-body
- name: MySQLServiceQueryStatisticsRequestBody
  property_count: 3
  slug: aiven-my-sqlservice-query-statistics-request-body
- name: MySQLServiceQueryStatisticsResponse
  property_count: 3
  slug: aiven-my-sqlservice-query-statistics-response
- name: MySQLServiceQueryValidateRequestBody
  property_count: 2
  slug: aiven-my-sqlservice-query-validate-request-body
- name: OrganizationAuthDomainLinkRequestBody
  property_count: 1
  slug: aiven-organization-auth-domain-link-request-body
- name: OrganizationAuthDomainListResponse
  property_count: 1
  slug: aiven-organization-auth-domain-list-response
- name: OrganizationBillingGroupCreateResponse
  property_count: 11
  slug: aiven-organization-billing-group-create-response
- name: OrganizationBillingGroupGetResponse
  property_count: 11
  slug: aiven-organization-billing-group-get-response
- name: OrganizationBillingGroupListResponse
  property_count: 1
  slug: aiven-organization-billing-group-list-response
- name: OrganizationBillingGroupUpdateResponse
  property_count: 11
  slug: aiven-organization-billing-group-update-response
- name: OrganizationBillingInvoiceGetResponse
  property_count: 14
  slug: aiven-organization-billing-invoice-get-response
- name: OrganizationBillingInvoiceListResponse
  property_count: 1
  slug: aiven-organization-billing-invoice-list-response
- name: OrganizationAddressCreateRequestBody
  property_count: 6
  slug: aiven-organization-create
- name: OrganizationDomainAddRequestBody
  property_count: 2
  slug: aiven-organization-domain-add-request-body
- name: OrganizationDomainAddResponse
  property_count: 8
  slug: aiven-organization-domain-add-response
- name: OrganizationDomainUpdateRequestBody
  property_count: 1
  slug: aiven-organization-domain-update-request-body
- name: OrganizationDomainUpdateResponse
  property_count: 8
  slug: aiven-organization-domain-update-response
- name: OrganizationDomainVerifyResponse
  property_count: 8
  slug: aiven-organization-domain-verify-response
- name: OrganizationDomainsListResponse
  property_count: 1
  slug: aiven-organization-domains-list-response
- name: OrganizationEmissionsGetResponse
  property_count: 4
  slug: aiven-organization-emissions-get-response
- name: OrganizationGovernanceAccessCreateResponse
  property_count: 1
  slug: aiven-organization-governance-access-create-response
- name: OrganizationGovernanceAccessGetResponse
  property_count: 1
  slug: aiven-organization-governance-access-get-response
- name: OrganizationGovernanceAccessListResponse
  property_count: 6
  slug: aiven-organization-governance-access-list-response
- name: OrganizationProjectsCreateResponse
  property_count: 10
  slug: aiven-organization-projects-create-response
- name: OrganizationProjectsListResponse
  property_count: 2
  slug: aiven-organization-projects-list-response
- name: OrganizationProjectsUpdateResponse
  property_count: 10
  slug: aiven-organization-projects-update-response
- name: OrganizationTicketListResponse
  property_count: 3
  slug: aiven-organization-ticket-list-response
- name: PermissionsGetResponse
  property_count: 1
  slug: aiven-permissions-get-response
- name: PermissionsSetRequestBody
  property_count: 1
  slug: aiven-permissions-set-request-body
- name: PermissionsUpdateRequestBody
  property_count: 2
  slug: aiven-permissions-update-request-body
- name: PGAccountQueryOptimizeResponse
  property_count: 1
  slug: aiven-pgaccount-query-optimize-response
- name: PGServiceAvailableExtensionsResponse
  property_count: 3
  slug: aiven-pgservice-available-extensions-response
- name: PGServiceQueryStatisticsDeprecatedResponse
  property_count: 3
  slug: aiven-pgservice-query-statistics-deprecated-response
- name: PGServiceQueryStatisticsRequestBody
  property_count: 3
  slug: aiven-pgservice-query-statistics-request-body
- name: PGServiceQueryStatisticsResponse
  property_count: 3
  slug: aiven-pgservice-query-statistics-response
- name: ProjectCreateRequestBody
  property_count: 23
  slug: aiven-project-create
- name: ProjectCreditsClaimResponse
  property_count: 3
  slug: aiven-project-credits-claim-response
- name: ProjectCreditsListResponse
  property_count: 3
  slug: aiven-project-credits-list-response
- name: ProjectInvoiceListResponse
  property_count: 3
  slug: aiven-project-invoice-list-response
- name: ProjectKmsGetCAResponse
  property_count: 3
  slug: aiven-project-kms-get-caresponse
- name: ProjectStaticIPAssociateResponse
  property_count: 8
  slug: aiven-project-static-ipassociate-response
- name: ProjectStaticIPDissociateResponse
  property_count: 8
  slug: aiven-project-static-ipdissociate-response
- name: ProjectStaticIPPatchResponse
  property_count: 8
  slug: aiven-project-static-ippatch-response
- name: ProjectTicketCreateResponse
  property_count: 3
  slug: aiven-project-ticket-create-response
- name: ProjectTicketInviteResponse
  property_count: 2
  slug: aiven-project-ticket-invite-response
- name: ProjectTicketListResponse
  property_count: 3
  slug: aiven-project-ticket-list-response
- name: PublicPrivatelinkAvailabilityListResponse
  property_count: 3
  slug: aiven-public-privatelink-availability-list-response
- name: PublicStaticIPAvailabilityListResponse
  property_count: 3
  slug: aiven-public-static-ipavailability-list-response
- name: ServiceClickHouseQueryResponse
  property_count: 5
  slug: aiven-service-click-house-query-response
- name: ServiceClickHouseQueryStatsResponse
  property_count: 3
  slug: aiven-service-click-house-query-stats-response
- name: ServiceClickHouseRoleListResponse
  property_count: 3
  slug: aiven-service-click-house-role-list-response
- name: ServiceClickHouseTieredStorageSummaryResponse
  property_count: 7
  slug: aiven-service-click-house-tiered-storage-summary-response
- name: ServiceClickHouseUserCreateResponse
  property_count: 3
  slug: aiven-service-click-house-user-create-response
- name: ServiceClickHouseUserListResponse
  property_count: 3
  slug: aiven-service-click-house-user-list-response
- name: ServiceCreateRequestBody
  property_count: 16
  slug: aiven-service-create
- name: ServiceFlinkCreateApplicationResponse
  property_count: 10
  slug: aiven-service-flink-create-application-response
- name: ServiceFlinkCreateJarApplicationResponse
  property_count: 10
  slug: aiven-service-flink-create-jar-application-response
- name: ServiceFlinkDeleteApplicationResponse
  property_count: 10
  slug: aiven-service-flink-delete-application-response
- name: ServiceFlinkGetApplicationResponse
  property_count: 10
  slug: aiven-service-flink-get-application-response
- name: ServiceFlinkUpdateApplicationResponse
  property_count: 10
  slug: aiven-service-flink-update-application-response
- name: ServiceFlinkValidateApplicationVersionResponse
  property_count: 6
  slug: aiven-service-flink-validate-application-version-response
- name: ServiceIntegrationCreateRequestBody
  property_count: 8
  slug: aiven-service-integration-create-request-body
- name: ServiceIntegrationCreateResponse
  property_count: 3
  slug: aiven-service-integration-create-response
- name: ServiceIntegrationEndpointListResponse
  property_count: 3
  slug: aiven-service-integration-endpoint-list-response
- name: ServiceIntegrationGetResponse
  property_count: 3
  slug: aiven-service-integration-get-response
- name: ServiceIntegrationListResponse
  property_count: 3
  slug: aiven-service-integration-list-response
- name: ServiceIntegrationUpdateResponse
  property_count: 3
  slug: aiven-service-integration-update-response
- name: ServiceKafkaConnectCreateConnectorResponse
  property_count: 3
  slug: aiven-service-kafka-connect-create-connector-response
- name: ServiceKafkaConnectListResponse
  property_count: 4
  slug: aiven-service-kafka-connect-list-response
- name: ServiceKafkaMirrorMakerCreateReplicationFlowRequestBody
  property_count: 19
  slug: aiven-service-kafka-mirror-maker-create-replication-flow-request-body
- name: ServiceKafkaMirrorMakerCreateReplicationFlowResponse
  property_count: 2
  slug: aiven-service-kafka-mirror-maker-create-replication-flow-response
- name: ServiceKafkaMirrorMakerGetReplicationFlowResponse
  property_count: 3
  slug: aiven-service-kafka-mirror-maker-get-replication-flow-response
- name: ServiceKafkaMirrorMakerGetReplicationFlowsResponse
  property_count: 3
  slug: aiven-service-kafka-mirror-maker-get-replication-flows-response
- name: ServiceKafkaMirrorMakerPatchReplicationFlowRequestBody
  property_count: 17
  slug: aiven-service-kafka-mirror-maker-patch-replication-flow-request-body
- name: ServiceKafkaMirrorMakerPatchReplicationFlowResponse
  property_count: 3
  slug: aiven-service-kafka-mirror-maker-patch-replication-flow-response
- name: ServiceKafkaTopicCreateRequestBody
  property_count: 11
  slug: aiven-service-kafka-topic-create-request-body
- name: ServiceKafkaTopicGetResponse
  property_count: 3
  slug: aiven-service-kafka-topic-get-response
- name: ServiceKafkaTopicListResponse
  property_count: 3
  slug: aiven-service-kafka-topic-list-response
- name: ServiceKafkaTopicUpdateRequestBody
  property_count: 9
  slug: aiven-service-kafka-topic-update-request-body
- name: ServiceListResponse
  property_count: 3
  slug: aiven-service-list
- name: ServiceOpenSearchAclGetResponse
  property_count: 3
  slug: aiven-service-open-search-acl-get-response
- name: ServiceOpenSearchAclSetResponse
  property_count: 3
  slug: aiven-service-open-search-acl-set-response
- name: ServiceOpenSearchAclUpdateResponse
  property_count: 3
  slug: aiven-service-open-search-acl-update-response
- name: ServiceOpenSearchIndexListResponse
  property_count: 3
  slug: aiven-service-open-search-index-list-response
- name: ServiceOpensearchCustomRepoRestoreSnapshotRequestBody
  property_count: 11
  slug: aiven-service-opensearch-custom-repo-restore-snapshot-request-body
- name: ServiceOpensearchTieredStorageSummaryResponse
  property_count: 7
  slug: aiven-service-opensearch-tiered-storage-summary-response
- name: ServicePGBouncerCreateRequestBody
  property_count: 5
  slug: aiven-service-pgbouncer-create-request-body
- name: ServiceThanosStorageSummaryResponse
  property_count: 7
  slug: aiven-service-thanos-storage-summary-response
- name: StaticIPCreateResponse
  property_count: 8
  slug: aiven-static-ipcreate-response
- name: StaticIPListResponse
  property_count: 3
  slug: aiven-static-iplist-response
- name: UpgradePipelineStepCreateRequestBody
  property_count: 5
  slug: aiven-upgrade-pipeline-step-create-request-body
- name: UpgradePipelineStepCreateResponse
  property_count: 7
  slug: aiven-upgrade-pipeline-step-create-response
- name: UpgradePipelineStepGetResponse
  property_count: 7
  slug: aiven-upgrade-pipeline-step-get-response
- name: UpgradePipelineStepListResponse
  property_count: 6
  slug: aiven-upgrade-pipeline-step-list-response
- name: UpgradePipelineStepUpdateRequestBody
  property_count: 1
  slug: aiven-upgrade-pipeline-step-update-request-body
- name: UpgradePipelineStepUpdateResponse
  property_count: 7
  slug: aiven-upgrade-pipeline-step-update-response
- name: UserCreditCardAddResponse
  property_count: 3
  slug: aiven-user-credit-card-add-response
- name: UserCreditCardDeleteResponse
  property_count: 2
  slug: aiven-user-credit-card-delete-response
- name: UserCreditCardUpdateResponse
  property_count: 3
  slug: aiven-user-credit-card-update-response
- name: UserCreditCardsListResponse
  property_count: 3
  slug: aiven-user-credit-cards-list-response
- name: UserGroupCreateResponse
  property_count: 6
  slug: aiven-user-group-create-response
- name: UserGroupGetResponse
  property_count: 6
  slug: aiven-user-group-get-response
- name: UserGroupMemberListResponse
  property_count: 1
  slug: aiven-user-group-member-list-response
- name: UserGroupMembersUpdateRequestBody
  property_count: 2
  slug: aiven-user-group-members-update-request-body
- name: UserGroupUpdateResponse
  property_count: 6
  slug: aiven-user-group-update-response
- name: UserGroupsListResponse
  property_count: 1
  slug: aiven-user-groups-list-response
- name: UserInfoGetResponse
  property_count: 5
  slug: aiven-user-info-get-response
- name: UserInfoResponse
  property_count: 3
  slug: aiven-user-info
- name: OrganizationVpcCreateRequestBody
  property_count: 3
  slug: aiven-vpc-create
jsonld:
- class_count: 4
  name: Aiven Context
  property_count: 20
  slug: aiven-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-07-12'
name: Aiven
nav: Providers
network: true
overview: 'Aiven publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Account API, Application_Users API, Authentication_Methods API, and 36 more. Tagged areas include Managed Data Infrastructure, Apache Kafka, PostgreSQL, OpenSearch, and ClickHouse.


  The Aiven catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Aiven''s developer surface includes signup flow, CLI, changelog, support, getting-started guide, API reference, authentication, and 45 more developer resources.'
plans:
- name: Aiven Plans Pricing
  plan_count: 6
  slug: aiven-plans-pricing
- name: Aiven Price Estimates
  plan_count: 0
  slug: aiven-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: Aiven Rate Limits
  slug: aiven-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Aiven — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aiven-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Aiven API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 10
  slug: aiven-rules
scopes:
- name: Aiven Scopes
  scope_count: 34
  slug: aiven-scopes
  summary_line: 34 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 84.4
    developer_ergonomics: 66.9
    discoverability: 91.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.2
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aiven/aiven-2026-06-20T171443.png
security:
- kind: authentication
  name: Aiven Authentication
  slug: aiven-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Aiven Domain Security
  slug: aiven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aiven Vulnerability Disclosure
  slug: aiven-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 2
skills:
- name: aiven-create-and-view-service
  slug: aiven-create-and-view-service
  url: https://artifacts.apis.io/aiven/skills/aiven-create-and-view-service.md
- name: aiven-payment-add-and-list-card
  slug: aiven-payment-add-and-list-card
  url: https://artifacts.apis.io/aiven/skills/aiven-payment-add-and-list-card.md
slug: aiven
tags:
- Managed Data Infrastructure
- Apache Kafka
- PostgreSQL
- OpenSearch
- ClickHouse
- Redis
- MySQL
- Open Source
- Cloud Database
- Database-as-a-Service
- Data Streaming
- Data Platform
- Database
website: https://aiven.io
---
