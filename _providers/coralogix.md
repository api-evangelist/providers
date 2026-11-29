---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Coralogix is an observability platform providing log analytics, metrics, tracing, and AI-powered insights.
  name: Coralogix
  slug: coralogix
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Dashboards API from Coralogix — 7 operation(s) for dashboards.
  name: Coralogix Dashboards API
  slug: coralogix-dashboards-api
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Dataprime API from Coralogix — 2 operation(s) for dataprime.
  name: Coralogix Dataprime API
  slug: coralogix-dataprime-api
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: The Mgmt API from Coralogix — 1 operation(s) for mgmt.
  name: Coralogix Mgmt API
  slug: coralogix-mgmt-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your Actions.
  name: Coralogix Actions Service API
  slug: coralogix-actions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage the catalog of AI applications discovered from spans.
  name: Coralogix AI Applications Service API
  slug: coralogix-ai-applications-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage AI evaluations and the custom evaluation catalog for AI applications.
  name: Coralogix AI Evaluations Service API
  slug: coralogix-ai-evaluations-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your alerts using alert definitions - data structures that contain the configuration required to create an alert.
  name: Coralogix Alert definitions service API
  slug: coralogix-alert-definitions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Get information regarding your alert events - instances of alerts being triggered.
  name: Coralogix Alert events service API
  slug: coralogix-alert-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your alert scheduler rules.
  name: Coralogix Alert Scheduler Rule service API
  slug: coralogix-alert-scheduler-rule-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Administrative operations for API Keys management.
  name: Coralogix API Keys Admin Service API
  slug: coralogix-api-keys-admin-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your API Keys.
  name: Coralogix API Keys Service API
  slug: coralogix-api-keys-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage case events, comments, and external thread synchronization.
  name: Coralogix Case Events service API
  slug: coralogix-case-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage case settings team configurations.
  name: Coralogix Case Settings service API
  slug: coralogix-case-settings-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Track notification adjacent data for cases.
  name: Coralogix Cases notification service API
  slug: coralogix-cases-notification-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage cases throughout their lifecycle. Create, view, assign, acknowledge, unacknowledge, resolve, and close cases to streamline investigations and follow-ups.
  name: Coralogix Cases service API
  slug: coralogix-cases-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Retrieve connector schemas for notification center integrations
  name: Coralogix Connector Schema service API
  slug: coralogix-connector-schema-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your connectors - integration instances for notification destinations
  name: Coralogix Connectors service API
  slug: coralogix-connectors-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query for contextual data integration information.
  name: Coralogix Contextual data integration service API
  slug: coralogix-contextual-data-integration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your enrichments.
  name: Coralogix Custom Enrichments Service API
  slug: coralogix-custom-enrichments-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your dashboard folders.
  name: Coralogix Dashboard folders service API
  slug: coralogix-dashboard-folders-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Get information about the Coralogix Dashboard catalog.
  name: Coralogix Dashboard service API
  slug: coralogix-dashboard-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query billable data usage through the public Coralogix API using daily or hourly bucketed aggregations over supported labels.
  name: Coralogix Data Usage Query Service API
  slug: coralogix-data-usage-query-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your enrichments.
  name: Coralogix Enrichments Service API
  slug: coralogix-enrichments-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Query information about registered entities in the notification center
  name: Coralogix Entities service API
  slug: coralogix-entities-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service for querying events.
  name: Coralogix Events Service API
  slug: coralogix-events-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your events2metrics.
  name: Coralogix Events2Metrics Service API
  slug: coralogix-events2metrics-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for extension deployment information.
  name: Coralogix Extension deployment service API
  slug: coralogix-extension-deployment-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for extension information.
  name: Coralogix Extension service API
  slug: coralogix-extension-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create, read, update, and archive fleet-manager configuration groups.
  name: Coralogix Fleet Manager Configuration Groups API
  slug: coralogix-fleet-manager-configuration-groups-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create and manage view folders.
  name: Coralogix Folders for views service API
  slug: coralogix-folders-for-views-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your global routers - entities that direct notifications to configured destinations based on conditions
  name: Coralogix Global routers service API
  slug: coralogix-global-routers-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Resolve the team and user behind the presented credentials.
  name: Coralogix Identity Service API
  slug: coralogix-identity-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Handle all operations related to incident management within Coralogix. Identify, manage, and resolve incidents efficiently through automated workflows and team collaboration.
  name: Coralogix Incidents service API
  slug: coralogix-incidents-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service that enables querying for integration information.
  name: Coralogix Integration service API
  slug: coralogix-integration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: IP access service provides the API for managing company IP access settings.
  name: Coralogix IP access service API
  slug: coralogix-ip-access-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your storage targets for metrics.
  name: Coralogix Metrics Data Archive Service API
  slug: coralogix-metrics-data-archive-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Test your notification center configurations including connectors, presets, and templates
  name: Coralogix Notifications testing service API
  slug: coralogix-notifications-testing-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: The Outgoing webhooks service API from Coralogix — 8 operation(s) for outgoing webhooks service.
  name: Coralogix Outgoing webhooks service API
  slug: coralogix-outgoing-webhooks-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your TCO policies
  name: Coralogix Policies Service API
  slug: coralogix-policies-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your presets - pre-configured templates for notification content rendering
  name: Coralogix Presets service API
  slug: coralogix-presets-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage quota allocation rules for different entity types.
  name: Coralogix Quota Allocation Rule Set service API
  slug: coralogix-quota-allocation-rule-set-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage recording rules.
  name: Coralogix Recording Rules Service API
  slug: coralogix-recording-rules-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage retentions
  name: Coralogix Retentions Service API
  slug: coralogix-retentions-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Service for managing system and custom roles.
  name: Coralogix Role Management Service API
  slug: coralogix-role-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage rule groups.
  name: Coralogix Rule Groups Service API
  slug: coralogix-rule-groups-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage your SAML configuration
  name: Coralogix SAML Configuration Service API
  slug: coralogix-saml-configuration-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service to manage scopes
  name: Coralogix Scopes Service API
  slug: coralogix-scopes-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: A service for managing Service Level Objectives (SLOs).
  name: Coralogix Slos Service API
  slug: coralogix-slos-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: View and manage your storage targets for logs.
  name: Coralogix Target Service API
  slug: coralogix-target-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage Team Groups.
  name: Coralogix Team Groups Management Service API
  slug: coralogix-team-groups-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Deprecated. Read and manage the teams in an organization and the daily quota assigned to each of them.
  name: Coralogix Teams Service API
  slug: coralogix-teams-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Manage team members (users) including creation, updates, search, and status management.
  name: Coralogix Users Management Service API
  slug: coralogix-users-management-service-api
- baseURL: https://api.eu1.coralogix.com/mgmt/openapi/5
  baseurl_source: contract
  description: Create and manage views.
  name: Coralogix Views service API
  slug: coralogix-views-service-api
artifact_total: 129
asyncapis:
- description: AsyncAPI description of Coralogix's publicly documented streaming and event-driven surfaces. This document covers only what Coralogix publishes in https://coralogix.com/docs/ and does not enumerate un
  name: Coralogix Streaming Surfaces
  slug: coralogix-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/coralogix/finops/coralogix-finops.yml
  title: ''
  type: FinOps
  url: finops/coralogix-finops.yml
- group: operate
  href: https://artifacts.apis.io/coralogix/rate-limits/coralogix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coralogix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coralogix/plans/coralogix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coralogix-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coralogix/rules/coralogix-rules.yml
  title: ''
  type: Spectral
  url: rules/coralogix-rules.yml
- group: design
  href: https://artifacts.apis.io/coralogix/rules/coralogix-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/coralogix-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/coralogix/json-ld/coralogix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coralogix-context.jsonld
- group: design
  href: https://artifacts.apis.io/coralogix/vocabulary/coralogix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coralogix-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/coralogix/asyncapi/coralogix-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/coralogix-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/coralogix/data-model/coralogix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coralogix-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coralogix/changelog/coralogix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coralogix-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.coralogix.com/
- group: design
  href: https://artifacts.apis.io/coralogix/conformance/coralogix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coralogix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coralogix/llms/coralogix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coralogix-llms.txt
- group: other
  href: https://artifacts.apis.io/coralogix/a2a/coralogix-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coralogix-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coralogix/well-known/coralogix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coralogix-well-known.yml
- group: other
  href: https://artifacts.apis.io/coralogix/hosts/coralogix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coralogix-hosts.yml
- group: other
  href: https://artifacts.apis.io/coralogix/vendors/coralogix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coralogix-vendors.yml
- group: build
  href: https://artifacts.apis.io/coralogix/packages/coralogix-packages.yml
  title: ''
  type: SDKs
  url: packages/coralogix-packages.yml
- group: build
  href: https://artifacts.apis.io/coralogix/packages/coralogix-packages.yml
  title: ''
  type: Packages
  url: packages/coralogix-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://coralogix.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coralogix.com/developers/
- group: auth
  href: https://artifacts.apis.io/coralogix/security/coralogix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coralogix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coralogix/security/coralogix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coralogix-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coralogix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coralogix
- group: company
  title: ''
  type: Website
  url: https://coralogix.com
- group: docs
  title: ''
  type: Documentation
  url: https://coralogix.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://coralogix.com/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://coralogix.com/docs/user-guides/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://coralogix.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://coralogix.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signup.coralogix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coralogix.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coralogix.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://coralogix.com/feed/
- group: commercial
  href: https://artifacts.apis.io/coralogix/terms/coralogix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coralogix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coralogix/privacy/coralogix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coralogix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coralogix/eligibility/coralogix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coralogix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coralogix/ai-preferences/coralogix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coralogix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coralogix/data-license/coralogix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coralogix-data-license.yml
created: '2026-03-27'
description: Coralogix is a comprehensive observability platform that delivers real‑time log analytics, metrics, tracing, and AI‑driven insights. It enables developers, DevOps, and SRE teams to monitor applications, infrastructure, and services across cloud, on‑premise, and hybrid environments. Features include infinite data retention, customizable dashboards, alerting, OpenTelemetry support, and integrations with major cloud providers and third‑party tools, helping organizations ensure performance, reliability, and security at scale.
finops:
- has_sources: true
  method: derived
  name: Coralogix Finops
  primary_unit: gb
  service_category: ''
  slug: coralogix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coralogix.png
json_schemas:
- name: Access policy action
  property_count: 2
  slug: coralogix-access-policy-action
- name: ActionExecutionRequest
  property_count: 3
  slug: coralogix-action-execution-request
- name: Alert definition properties
  property_count: 30
  slug: coralogix-alert-def-properties
- name: Alert definition to replace
  property_count: 3
  slug: coralogix-alert-def-to-replace
- name: AlertSchedulerRule
  property_count: 10
  slug: coralogix-alert-scheduler-rule
- name: API Key Status Update
  property_count: 2
  slug: coralogix-api-key-status-update
- name: AtomicBatchExecuteActionsResponse
  property_count: 1
  slug: coralogix-atomic-batch-execute-actions-response
- name: Bulk delete alert definitions response
  property_count: 2
  slug: coralogix-bulk-delete-alert-defs-response
- name: Bulk replace alert definitions response
  property_count: 4
  slug: coralogix-bulk-replace-alert-defs-response
- name: Case filters
  property_count: 14
  slug: coralogix-case-filters
- name: Case lifecycle settings
  property_count: 6
  slug: coralogix-case-lifecycle
- name: Get case filter values response
  property_count: 8
  slug: coralogix-cases-v1-get-filter-values-response
- name: Pagination request
  property_count: 3
  slug: coralogix-cases-v1-pagination-request
- name: Comment attachment
  property_count: 3
  slug: coralogix-comment-attachment
- name: Create alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-create-alert-scheduler-rule-response
- name: Key Permissions
  property_count: 2
  slug: coralogix-create-api-key-request-key-permissions
- name: Create Api Key Response
  property_count: 3
  slug: coralogix-create-api-key-response
- name: Create bulk alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-create-bulk-alert-scheduler-rule-response
- name: Create case settings response
  property_count: 1
  slug: coralogix-create-case-settings-response
- name: Create comment event response
  property_count: 1
  slug: coralogix-create-comment-response
- name: CustomEvaluationExample
  property_count: 2
  slug: coralogix-custom-evaluation-example
- name: DeleteAiApplicationResponse
  property_count: 1
  slug: coralogix-delete-ai-application-response
- name: DeleteAiEvaluationResponse
  property_count: 1
  slug: coralogix-delete-ai-evaluation-response
- name: Delete API Keys Response
  property_count: 0
  slug: coralogix-delete-api-keys-response
- name: DeleteCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-delete-company-model-pricing-response
- name: DeleteCustomEvaluationResponse
  property_count: 1
  slug: coralogix-delete-custom-evaluation-response
- name: Download alerts response
  property_count: 2
  slug: coralogix-download-alerts-response
- name: EvaluationConfig
  property_count: 19
  slug: coralogix-evaluation-config
- name: Get active case settings response
  property_count: 1
  slug: coralogix-get-active-case-settings-response
- name: Get alert event response
  property_count: 4
  slug: coralogix-get-alert-event-response
- name: Get alert event statistics response
  property_count: 1
  slug: coralogix-get-alert-event-stats-response
- name: Get Api Keys Response
  property_count: 1
  slug: coralogix-get-api-keys-response
- name: Get bulk alert scheduler rule response data structure
  property_count: 2
  slug: coralogix-get-bulk-alert-scheduler-rule-response
- name: Get case settings response
  property_count: 1
  slug: coralogix-get-case-settings-response
- name: GetCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-get-company-model-pricing-response
- name: GetDashboardsDashboardsV1DashboardidResponse
  property_count: 14
  slug: coralogix-get-dashboards-dashboards-v1-dashboardid-response
- name: GetDashboardsDashboardsV1SlugsSlugResponse
  property_count: 14
  slug: coralogix-get-dashboards-dashboards-v1-slugs-slug-response
- name: Get Api Key Response
  property_count: 1
  slug: coralogix-get-send-data-api-keys-response
- name: Get default case settings response
  property_count: 2
  slug: coralogix-get-system-default-case-settings-response
- name: Get Team Members API Keys Response
  property_count: 1
  slug: coralogix-get-team-members-api-keys-response
- name: Global indicator settings
  property_count: 2
  slug: coralogix-global-indicator-settings
- name: LinkCustomEvaluationResponse
  property_count: 2
  slug: coralogix-link-custom-evaluation-response
- name: ListActionsResponse
  property_count: 1
  slug: coralogix-list-actions-response
- name: ListAiApplicationsResponse
  property_count: 1
  slug: coralogix-list-ai-applications-response
- name: List notification deliveries response
  property_count: 1
  slug: coralogix-list-notification-deliveries-response
- name: ModelPrice
  property_count: 4
  slug: coralogix-model-price
- name: Owner
  property_count: 3
  slug: coralogix-owner
- name: PostApiV1DataprimeBackgroundQueryBackgroundqueryidRequest
  property_count: 1
  slug: coralogix-post-api-v1-dataprime-background-query-backgroundqueryid-request
- name: PostApiV1DataprimeDataprimeidRequest
  property_count: 5
  slug: coralogix-post-api-v1-dataprime-dataprimeid-request
- name: PostDashboardsDashboardsV1Request
  property_count: 14
  slug: coralogix-post-dashboards-dashboards-v1-request
- name: PostDashboardsDashboardsV1Response
  property_count: 14
  slug: coralogix-post-dashboards-dashboards-v1-response
- name: PostMgmtOpenapi5Request
  property_count: 9
  slug: coralogix-post-mgmt-openapi5-request
- name: PutDashboardsDashboardsV1Request
  property_count: 14
  slug: coralogix-put-dashboards-dashboards-v1-request
- name: SetCompanyModelPricingResponse
  property_count: 1
  slug: coralogix-set-company-model-pricing-response
- name: Sync external Case events response
  property_count: 1
  slug: coralogix-sync-external-case-events-response
- name: UnlinkCustomEvaluationFromAppResponse
  property_count: 2
  slug: coralogix-unlink-custom-evaluation-from-app-response
- name: Create alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-update-alert-scheduler-rule-response
- name: Permissions
  property_count: 1
  slug: coralogix-update-api-key-request-permissions
- name: Update API Keys Status Response
  property_count: 0
  slug: coralogix-update-api-keys-status-response
- name: Update bulk alert scheduler rule response data structure
  property_count: 1
  slug: coralogix-update-bulk-alert-scheduler-rule-response
- name: Update comment event response
  property_count: 1
  slug: coralogix-update-comment-response
- name: UrlField
  property_count: 2
  slug: coralogix-url-field
- name: Get event response
  property_count: 1
  slug: coralogix-v1-get-event-response
- name: List events response
  property_count: 1
  slug: coralogix-v1-list-events-response
- name: v2.Action
  property_count: 12
  slug: coralogix-v2-action
- name: v2.SourceType
  property_count: 0
  slug: coralogix-v2-source-type
jsonld:
- class_count: 15
  name: Coralogix Context
  property_count: 29
  slug: coralogix-context
layout: provider
modified: '2026-05-29'
name: Coralogix
nav: Providers
network: true
overview: 'Coralogix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Coralogix, Dashboards API, Dataprime API, and 51 more. Tagged areas include AIOps, Observability, Monitoring, Cloud, and DevOps.


  The Coralogix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Coralogix''s developer surface includes changelog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Coralogix Plans Pricing
  plan_count: 5
  slug: coralogix-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Coralogix Rate Limits
  slug: coralogix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Coralogix — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: coralogix-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Coralogix API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: coralogix-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.25
  coverage:
    artifact_dirs: 35
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 52.4
    discoverability: 66.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 54
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/coralogix/coralogix-2026-06-20T175022.png
security:
- kind: domain-security
  name: Coralogix Domain Security
  slug: coralogix-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Coralogix Trust Center
  slug: coralogix-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
slug: coralogix
tags:
- AIOps
- Observability
- Monitoring
- Cloud
- DevOps
website: https://coralogix.com
---
