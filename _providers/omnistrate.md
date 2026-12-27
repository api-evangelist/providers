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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 318
  human_in_the_loop: 18
  name: Omnistrate Agentic Access
  operation_count: 585
  slug: omnistrate-agentic-access
  summary_line: 585 operations · 318 acting · 18 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: 'The set of APIs that manage service provider cluster access requests. End-customer callers are forbidden. Decisions and single or batch revocation require current configured approver membership; root '
  name: Omnistrate Access Requests API
  slug: omnistrate-access-requests-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Account Config API manages the access information for a Service Provider account
  name: Omnistrate Account Config API
  slug: omnistrate-account-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs to manage org-bounded long-lived API keys.
  name: Omnistrate API Key API
  slug: omnistrate-api-key-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: Validate the caller's current JWT session and return minimal verified identity
  name: Omnistrate Auth Session API
  slug: omnistrate-auth-session-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Availability Zone API provides read-only access to availability zones
  name: Omnistrate Availability Zone API
  slug: omnistrate-availability-zone-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Cloud Provider API provides read-only access to cloud provider metadata
  name: Omnistrate Cloud Provider API
  slug: omnistrate-cloud-provider-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The compose-gen-api API from Omnistrate, for compose-gen-api.
  name: Omnistrate Compose Gen API
  slug: omnistrate-compose-gen-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The compute config API manages the compute config for Omnistrate entities
  name: Omnistrate Compute Config API
  slug: omnistrate-compute-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Consumption Invoice API retrieves the billing information for consumption users
  name: Omnistrate Consumption Billing API
  slug: omnistrate-consumption-billing-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Consumption Invoice API retrieves the invoice data for consumption users
  name: Omnistrate Consumption Invoice API
  slug: omnistrate-consumption-invoice-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: Payment method management for end customers (SP-tier billing via Stripe Connect)
  name: Omnistrate Consumption Payment Method API
  slug: omnistrate-consumption-payment-method-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Consumption Usage API retrieves the usage data for consumption users
  name: Omnistrate Consumption Usage API
  slug: omnistrate-consumption-usage-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Consumption Signin API signs the user into the consumption service
  name: Omnistrate Consumption User API
  slug: omnistrate-consumption-user-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Contactus API for customers to reach out to us
  name: Omnistrate Contactus API
  slug: omnistrate-contactus-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The cost API provides insights into the cost of operating a fleet
  name: Omnistrate Cost API
  slug: omnistrate-cost-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Custom Domain API manages the delegated domain names for the Service Provider
  name: Omnistrate Custom Domain API
  slug: omnistrate-custom-domain-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The custom-network-api API from Omnistrate, for custom-network-api.
  name: Omnistrate Custom Network API
  slug: omnistrate-custom-network-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The custom-workflow-api API from Omnistrate, for custom-workflow-api.
  name: Omnistrate Custom Workflow API
  slug: omnistrate-custom-workflow-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The customer-onboardings-api API from Omnistrate, for customer-onboardings-api.
  name: Omnistrate Customer Onboardings API
  slug: omnistrate-customer-onboardings-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Demo API provides a demo of the system
  name: Omnistrate Demo API
  slug: omnistrate-demo-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The deployment artifact API manages the deployment artifacts for Omnistrate entities
  name: Omnistrate Deployment Artifact API
  slug: omnistrate-deployment-artifact-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The deployment config API manages the deployment config for Omnistrate entities
  name: Omnistrate Deployment Config API
  slug: omnistrate-deployment-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs manage the events for service providers.
  name: Omnistrate Events API
  slug: omnistrate-events-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The API to evaluate expressions.
  name: Omnistrate Expression Evaluator API
  slug: omnistrate-expression-evaluator-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The fleet-custom-network-api API from Omnistrate, for fleet-custom-network-api.
  name: Omnistrate Fleet Custom Network API
  slug: omnistrate-fleet-custom-network-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs that manage service workflows.
  name: Omnistrate Fleet Workflows API
  slug: omnistrate-fleet-workflows-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: Common API for all Omnistrate API endpoints
  name: Omnistrate Global API
  slug: omnistrate-global-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs manage the host clusters for service providers.
  name: Omnistrate Hostcluster API
  slug: omnistrate-hostcluster-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The identity-provider-api API from Omnistrate, for identity-provider-api.
  name: Omnistrate Identity Provider API
  slug: omnistrate-identity-provider-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The image config API manages the image config for Omnistrate entities
  name: Omnistrate Image Config API
  slug: omnistrate-image-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The image registry API manages the image registry for Omnistrate resources
  name: Omnistrate Image Registry API
  slug: omnistrate-image-registry-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The infra config API manages the infra for Omnistrate resources
  name: Omnistrate Infra Config API
  slug: omnistrate-infra-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The input-parameter-api API from Omnistrate, for input-parameter-api.
  name: Omnistrate Input Parameter API
  slug: omnistrate-input-parameter-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Instance Snapshot API manages the snapshots of resource instances
  name: Omnistrate Instance Snapshot API
  slug: omnistrate-instance-snapshot-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs manage the inventory for service providers.
  name: Omnistrate Inventory API
  slug: omnistrate-inventory-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The limit API manages the limit for Omnistrate entities
  name: Omnistrate Limit API
  slug: omnistrate-limit-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: Tenant-scoped managed artifact release history, Base Amenities release policy, and provisioner-target synchronization API.
  name: Omnistrate Managed Artifact API
  slug: omnistrate-managed-artifact-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: Internal API for publishing complete managed artifact release revisions.
  name: Omnistrate Managed Release API
  slug: omnistrate-managed-release-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs that manage marketplace fulfillment.
  name: Omnistrate Marketplace API
  slug: omnistrate-marketplace-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The network config API manages the network config for Omnistrate entities
  name: Omnistrate Network Config API
  slug: omnistrate-network-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The notifications-api API from Omnistrate, for notifications-api.
  name: Omnistrate Notifications API
  slug: omnistrate-notifications-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs manage the operations and observe overall fleet health for service providers
  name: Omnistrate Operations API
  slug: omnistrate-operations-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The output-parameter-api API from Omnistrate, for output-parameter-api.
  name: Omnistrate Output Parameter API
  slug: omnistrate-output-parameter-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Plan API is for payment info. It's explicitly empty for free plans.
  name: Omnistrate Plan API
  slug: omnistrate-plan-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The product-tier-api API from Omnistrate, for product-tier-api.
  name: Omnistrate Product Tier API
  slug: omnistrate-product-tier-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Region API provides read-only access to regions
  name: Omnistrate Region API
  slug: omnistrate-region-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs provide aggregated reporting insights for service providers
  name: Omnistrate Report API
  slug: omnistrate-report-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The resource-api API from Omnistrate, for resource-api.
  name: Omnistrate Resource API
  slug: omnistrate-resource-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Resource Instance API manages the instances of a resource
  name: Omnistrate Resource Instance API
  slug: omnistrate-resource-instance-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The saas-portal-api API from Omnistrate, for saas-portal-api.
  name: Omnistrate Saas Portal API
  slug: omnistrate-saas-portal-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The API to get the latest JSON schema for various extensions and spec types.
  name: Omnistrate Schema API
  slug: omnistrate-schema-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs to manage secrets for service providers.
  name: Omnistrate Secrets API
  slug: omnistrate-secrets-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service-api-api API from Omnistrate, for service-api-api.
  name: Omnistrate Service API API
  slug: omnistrate-service-api-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service-api API from Omnistrate, for service-api.
  name: Omnistrate Service API
  slug: omnistrate-service-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service-environment-api API from Omnistrate, for service-environment-api.
  name: Omnistrate Service Environment API
  slug: omnistrate-service-environment-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service-model-api API from Omnistrate, for service-model-api.
  name: Omnistrate Service Model API
  slug: omnistrate-service-model-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service offering API provides a public API to list all public services
  name: Omnistrate Service Offering API
  slug: omnistrate-service-offering-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The service-plan-api API from Omnistrate, for service-plan-api.
  name: Omnistrate Service Plan API
  slug: omnistrate-service-plan-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Services Orchestration API manages the orchestration of services
  name: Omnistrate Services Orchestration API
  slug: omnistrate-services-orchestration-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The signin API for customers to authenticate with us
  name: Omnistrate Signin API
  slug: omnistrate-signin-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Signup API for customers to signup with us
  name: Omnistrate Signup API
  slug: omnistrate-signup-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The Organization API for managing service provider organizations
  name: Omnistrate Sp Organization API
  slug: omnistrate-sp-organization-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The storage config API manages the storage config for Omnistrate entities
  name: Omnistrate Storage Config API
  slug: omnistrate-storage-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The storage volume config API manages the storage volume config for Omnistrate entities
  name: Omnistrate Storage Volume Config API
  slug: omnistrate-storage-volume-config-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The API to manage stripe connected accounts
  name: Omnistrate Stripe Connect API
  slug: omnistrate-stripe-connect-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The subscription management API to manage subscription metadata
  name: Omnistrate Subscription API
  slug: omnistrate-subscription-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The subscription request API for end customers to issue subscription requests
  name: Omnistrate Subscription Request API
  slug: omnistrate-subscription-request-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The API to manage tenant billing
  name: Omnistrate Tenant Billing API
  slug: omnistrate-tenant-billing-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The tier-version-set-api API from Omnistrate, for tier-version-set-api.
  name: Omnistrate Tier Version Set API
  slug: omnistrate-tier-version-set-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The user management API to manage user metadata
  name: Omnistrate Users API
  slug: omnistrate-users-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The external facing VUnit API
  name: Omnistrate Vunit API
  slug: omnistrate-vunit-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The webhooks-api API from Omnistrate, for webhooks-api.
  name: Omnistrate Webhooks API
  slug: omnistrate-webhooks-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs for auditing fleet events for service providers.
  name: Omnistrate Audit Events API
  slug: omnistrate-audit-events-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The helm-package-api API from Omnistrate, for helm-package-api.
  name: Omnistrate Helm Package API
  slug: omnistrate-helm-package-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The set of APIs to manage invoices for service providers.
  name: Omnistrate Invoice API
  slug: omnistrate-invoice-api-api
- baseURL: https://api.omnistrate.cloud
  baseurl_source: declared
  description: The usage APIs provide visibility into the customer usage.
  name: Omnistrate Usage API
  slug: omnistrate-usage-api-api
artifact_total: 103
asyncapis:
- description: ''
  name: Omnistrate Webhooks
  slug: omnistrate-webhooks
common:
- group: design
  href: https://artifacts.apis.io/omnistrate/asyncapi/omnistrate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/omnistrate-webhooks.yml
- group: other
  href: https://artifacts.apis.io/omnistrate/overlays/omnistrate-fleet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/omnistrate-fleet-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/omnistrate/agentic-access/omnistrate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omnistrate-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/omnistrate/plans/omnistrate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omnistrate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/rules/omnistrate-rules.yml
  title: ''
  type: Spectral
  url: rules/omnistrate-rules.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/json-ld/omnistrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnistrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnistrate/vocabulary/omnistrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnistrate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/omnistrate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/data-model/omnistrate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnistrate-data-model.yml
- group: build
  href: https://artifacts.apis.io/omnistrate/cli/omnistrate-cli.yml
  title: ''
  type: CLI
  url: cli/omnistrate-cli.yml
- group: operate
  href: https://artifacts.apis.io/omnistrate/changelog/omnistrate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/omnistrate-changelog.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/conventions/omnistrate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/omnistrate-conventions.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/conventions/omnistrate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/omnistrate-conventions.yml
- group: start
  href: https://artifacts.apis.io/omnistrate/sandbox/omnistrate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/omnistrate-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.omnistrate.cloud/
- group: auth
  href: https://artifacts.apis.io/omnistrate/security/omnistrate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omnistrate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omnistrate/authentication/omnistrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omnistrate-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omnistrate.cloud/
- group: design
  href: https://artifacts.apis.io/omnistrate/lifecycle/omnistrate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omnistrate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/errors/omnistrate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omnistrate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omnistrate/conformance/omnistrate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnistrate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnistrate/llms/omnistrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnistrate-llms.txt
- group: other
  href: https://artifacts.apis.io/omnistrate/hosts/omnistrate-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/omnistrate-hosts.yml
- group: build
  href: https://artifacts.apis.io/omnistrate/integrations/omnistrate-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/omnistrate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/omnistrate/vendors/omnistrate-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/omnistrate-vendors.yml
- group: build
  href: https://artifacts.apis.io/omnistrate/packages/omnistrate-packages.yml
  title: ''
  type: SDKs
  url: packages/omnistrate-packages.yml
- group: build
  href: https://artifacts.apis.io/omnistrate/packages/omnistrate-packages.yml
  title: ''
  type: Packages
  url: packages/omnistrate-packages.yml
- group: company
  title: ''
  type: Website
  url: https://omnistrate.com/
- group: auth
  href: https://artifacts.apis.io/omnistrate/security/omnistrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnistrate-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omnistrate.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omnistrate.com/api/api-resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omnistrate.com/getting-started/overview/
- group: company
  title: ''
  type: Blog
  url: https://omnistrate.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://omnistrate.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://omnistrate.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://omnistrate.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omnistrate.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omnistrate.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omnistrate-oss
- group: start
  title: ''
  type: SignUp
  url: https://omnistrate.cloud/signup
- group: start
  title: ''
  type: Login
  url: https://omnistrate.cloud/signin
- group: company
  title: ''
  type: Partners
  url: https://omnistrate.com/partners
- group: company
  title: ''
  type: About
  url: https://omnistrate.com/about
- group: build
  title: ''
  type: SDK
  url: https://github.com/omnistrate-oss/omnistrate-sdk-go
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/omnistrate/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@omnistrate
- group: other
  title: ''
  type: X
  url: https://x.com/omnistrate
- group: agent
  href: https://artifacts.apis.io/omnistrate/mcp/omnistrate-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omnistrate-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://omnistrate.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://omnistrate.com/privacy-policy
created: '2026-12-23'
description: Omnistrate is a universal software distribution platform and agentic control plane generator that helps ISVs and SaaS teams package their software once and deliver it to customers as Hosted SaaS, BYOC (bring your own cloud), BYO-VPC, existing Kubernetes, on-prem or air-gapped deployments across AWS, Azure, GCP and Nebius. It provides fleet-wide upgrades, monitoring, metering, billing, marketplace fulfillment, private-label customer portals, RBAC and audit logs, exposed through REST APIs (Build, Consumption and Fleet), a Go SDK, the omnistrate-ctl CLI, a local MCP server and published agent skills. Backed by Y Combinator.
image: https://omnistrate.com/assets/images/og-default.png
json_schemas:
- name: FleetListLinkedInstancesResult
  property_count: 4
  slug: omnistrate-fleet-list-linked-instances-result
- name: ListAccountConfigResult
  property_count: 3
  slug: omnistrate-list-account-config-result
- name: ListAccountConfigsResult
  property_count: 3
  slug: omnistrate-list-account-configs-result
- name: ListAllInstancesInHostClusterResult
  property_count: 2
  slug: omnistrate-list-all-instances-in-host-cluster-result
- name: ListAllResourceInstancesResult
  property_count: 2
  slug: omnistrate-list-all-resource-instances-result
- name: ListBYOAConfigResult
  property_count: 3
  slug: omnistrate-list-byoaconfig-result
- name: ListCustomerOnboardingResult
  property_count: 1
  slug: omnistrate-list-customer-onboarding-result
- name: ListFleetResourceInstancesResultInternal
  property_count: 4
  slug: omnistrate-list-fleet-resource-instances-result-internal
- name: ListManagedArtifactSyncsResult
  property_count: 2
  slug: omnistrate-list-managed-artifact-syncs-result
- name: ListManagedReleaseRevisionsResult2
  property_count: 1
  slug: omnistrate-list-managed-release-revisions-result2
- name: ListResourcesResult
  property_count: 3
  slug: omnistrate-list-resources-result
- name: ListWorkflowExecutionsResult
  property_count: 5
  slug: omnistrate-list-workflow-executions-result
jsonld:
- class_count: 120
  name: Omnistrate Context
  property_count: 324
  slug: omnistrate-context
layout: provider
mcp_servers:
- description: Omnistrate MCP is Omnistrate's official MCP server. It is a local MCP server that gives AI tools secure access to your Omnistrate projects and resources through the omnistrate-ctl command-line interfa
  name: Omnistrate MCP
  slug: omnistrate-mcp
modified: '2026-12-23'
name: Omnistrate
nav: Providers
network: true
overview: 'Omnistrate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Access Requests API, Account Config API, API Key API, and 73 more. Tagged areas include Company, Control Plane, Software-as-a-Service, BYOC, and Cloud Infrastructure.


  The Omnistrate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Omnistrate''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: Omnistrate Plans Pricing
  plan_count: 3
  slug: omnistrate-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Omnistrate Rate Limits
  slug: omnistrate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Omnistrate API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 21
  slug: omnistrate-rules
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 63.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 71.5
    discoverability: 73.3
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.7
      total: 76
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Omnistrate Authentication
  slug: omnistrate-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Omnistrate Domain Security
  slug: omnistrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Omnistrate Trust Center
  slug: omnistrate-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: omnistrate-fleet-upgrade-path
  slug: omnistrate-fleet-upgrade-path
  url: https://artifacts.apis.io/omnistrate/skills/omnistrate-fleet-upgrade-path.md
- name: omnistrate-provision-customer-deployment
  slug: omnistrate-provision-customer-deployment
  url: https://artifacts.apis.io/omnistrate/skills/omnistrate-provision-customer-deployment.md
- name: omnistrate-rotate-api-key
  slug: omnistrate-rotate-api-key
  url: https://artifacts.apis.io/omnistrate/skills/omnistrate-rotate-api-key.md
- name: omnistrate-snapshot-and-restore
  slug: omnistrate-snapshot-and-restore
  url: https://artifacts.apis.io/omnistrate/skills/omnistrate-snapshot-and-restore.md
- name: omnistrate-webhook-notifications
  slug: omnistrate-webhook-notifications
  url: https://artifacts.apis.io/omnistrate/skills/omnistrate-webhook-notifications.md
slug: omnistrate
tags:
- Company
- Control Plane
- Software-as-a-Service
- BYOC
- Cloud Infrastructure
- Kubernetes
- Software Distribution
- Multi-Cloud
- DevOps
- Marketplace
website: https://omnistrate.com/
---
