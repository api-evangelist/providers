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
    agent_skills: verified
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
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 83
  human_in_the_loop: 3
  name: SigNoz Agentic Access
  operation_count: 162
  slug: signoz-agentic-access
  summary_line: 162 operations · 83 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The alerts API from SigNoz — 1 operation(s) for alerts.
  name: SigNoz Alerts API
  slug: signoz-alerts-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The authdomains API from SigNoz — 2 operation(s) for authdomains.
  name: SigNoz Authdomains API
  slug: signoz-authdomains-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The authz API from SigNoz — 2 operation(s) for authz.
  name: SigNoz Authz API
  slug: signoz-authz-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The channels API from SigNoz — 4 operation(s) for channels.
  name: SigNoz Channels API
  slug: signoz-channels-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The dashboard API from SigNoz — 3 operation(s) for dashboard.
  name: SigNoz Dashboard API
  slug: signoz-dashboard-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The downtimeschedules API from SigNoz — 2 operation(s) for downtimeschedules.
  name: SigNoz Downtimeschedules API
  slug: signoz-downtimeschedules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The features API from SigNoz — 1 operation(s) for features.
  name: SigNoz Features API
  slug: signoz-features-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The fields API from SigNoz — 2 operation(s) for fields.
  name: SigNoz Fields API
  slug: signoz-fields-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The gateway API from SigNoz — 5 operation(s) for gateway.
  name: SigNoz Gateway API
  slug: signoz-gateway-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The global API from SigNoz — 1 operation(s) for global.
  name: SigNoz Global API
  slug: signoz-global-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The health API from SigNoz — 3 operation(s) for health.
  name: SigNoz Health API
  slug: signoz-health-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The inframonitoring API from SigNoz — 2 operation(s) for inframonitoring.
  name: SigNoz Inframonitoring API
  slug: signoz-inframonitoring-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The llmpricingrules API from SigNoz — 2 operation(s) for llmpricingrules.
  name: SigNoz Llmpricingrules API
  slug: signoz-llmpricingrules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The logs API from SigNoz — 2 operation(s) for logs.
  name: SigNoz Logs API
  slug: signoz-logs-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The metrics API from SigNoz — 10 operation(s) for metrics.
  name: SigNoz Metrics API
  slug: signoz-metrics-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The orgs API from SigNoz — 1 operation(s) for orgs.
  name: SigNoz Orgs API
  slug: signoz-orgs-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The preferences API from SigNoz — 4 operation(s) for preferences.
  name: SigNoz Preferences API
  slug: signoz-preferences-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The querier API from SigNoz — 2 operation(s) for querier.
  name: SigNoz Querier API
  slug: signoz-querier-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The role API from SigNoz — 3 operation(s) for role.
  name: SigNoz Role API
  slug: signoz-role-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The routepolicies API from SigNoz — 2 operation(s) for routepolicies.
  name: SigNoz Routepolicies API
  slug: signoz-routepolicies-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The rules API from SigNoz — 9 operation(s) for rules.
  name: SigNoz Rules API
  slug: signoz-rules-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The sessions API from SigNoz — 7 operation(s) for sessions.
  name: SigNoz Sessions API
  slug: signoz-sessions-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The spanmapper API from SigNoz — 4 operation(s) for spanmapper.
  name: SigNoz Spanmapper API
  slug: signoz-spanmapper-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The tracedetail API from SigNoz — 1 operation(s) for tracedetail.
  name: SigNoz Tracedetail API
  slug: signoz-tracedetail-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The traces API from SigNoz — 1 operation(s) for traces.
  name: SigNoz Traces API
  slug: signoz-traces-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The users API from SigNoz — 16 operation(s) for users.
  name: SigNoz Users API
  slug: signoz-users-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The zeus API from SigNoz — 2 operation(s) for zeus.
  name: SigNoz Zeus API
  slug: signoz-zeus-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The Cloud Integration API from SigNoz, for cloud integration.
  name: SigNoz Cloud Integration API
  slug: signoz-cloud-integration-api
- baseURL: https://{host}:{port}
  baseurl_source: declared
  description: The Service Account API from SigNoz, for service account.
  name: SigNoz Service Account API
  slug: signoz-service-account-api
artifact_total: 205
collections:
- collection_type: postman
  name: SigNoz alerts API
  slug: postman-signoz-alerts-api
- collection_type: postman
  name: SigNoz alerts authdomains API
  slug: postman-signoz-authdomains-api
- collection_type: postman
  name: SigNoz alerts authz API
  slug: postman-signoz-authz-api
- collection_type: postman
  name: SigNoz alerts channels API
  slug: postman-signoz-channels-api
- collection_type: postman
  name: SigNoz alerts cloudintegration API
  slug: postman-signoz-cloudintegration-api
- collection_type: postman
  name: SigNoz alerts dashboard API
  slug: postman-signoz-dashboard-api
- collection_type: postman
  name: SigNoz alerts downtimeschedules API
  slug: postman-signoz-downtimeschedules-api
- collection_type: postman
  name: SigNoz alerts features API
  slug: postman-signoz-features-api
- collection_type: postman
  name: SigNoz alerts fields API
  slug: postman-signoz-fields-api
- collection_type: postman
  name: SigNoz alerts gateway API
  slug: postman-signoz-gateway-api
- collection_type: postman
  name: SigNoz alerts global API
  slug: postman-signoz-global-api
- collection_type: postman
  name: SigNoz alerts health API
  slug: postman-signoz-health-api
- collection_type: postman
  name: SigNoz alerts inframonitoring API
  slug: postman-signoz-inframonitoring-api
- collection_type: postman
  name: SigNoz alerts llmpricingrules API
  slug: postman-signoz-llmpricingrules-api
- collection_type: postman
  name: SigNoz alerts logs API
  slug: postman-signoz-logs-api
- collection_type: postman
  name: SigNoz alerts metrics API
  slug: postman-signoz-metrics-api
- collection_type: postman
  name: SigNoz alerts orgs API
  slug: postman-signoz-orgs-api
- collection_type: postman
  name: SigNoz alerts preferences API
  slug: postman-signoz-preferences-api
- collection_type: postman
  name: SigNoz alerts querier API
  slug: postman-signoz-querier-api
- collection_type: postman
  name: SigNoz alerts role API
  slug: postman-signoz-role-api
- collection_type: postman
  name: SigNoz alerts routepolicies API
  slug: postman-signoz-routepolicies-api
- collection_type: postman
  name: SigNoz alerts rules API
  slug: postman-signoz-rules-api
- collection_type: postman
  name: SigNoz alerts serviceaccount API
  slug: postman-signoz-serviceaccount-api
- collection_type: postman
  name: SigNoz alerts sessions API
  slug: postman-signoz-sessions-api
- collection_type: postman
  name: SigNoz alerts spanmapper API
  slug: postman-signoz-spanmapper-api
- collection_type: postman
  name: SigNoz alerts tracedetail API
  slug: postman-signoz-tracedetail-api
- collection_type: postman
  name: SigNoz alerts traces API
  slug: postman-signoz-traces-api
- collection_type: postman
  name: SigNoz alerts users API
  slug: postman-signoz-users-api
- collection_type: postman
  name: SigNoz alerts zeus API
  slug: postman-signoz-zeus-api
- collection_type: open
  name: SigNoz alerts API
  slug: open-signoz-alerts-api
- collection_type: open
  name: SigNoz alerts authdomains API
  slug: open-signoz-authdomains-api
- collection_type: open
  name: SigNoz alerts authz API
  slug: open-signoz-authz-api
- collection_type: open
  name: SigNoz alerts channels API
  slug: open-signoz-channels-api
- collection_type: open
  name: SigNoz alerts cloudintegration API
  slug: open-signoz-cloudintegration-api
- collection_type: open
  name: SigNoz alerts dashboard API
  slug: open-signoz-dashboard-api
- collection_type: open
  name: SigNoz alerts downtimeschedules API
  slug: open-signoz-downtimeschedules-api
- collection_type: open
  name: SigNoz alerts features API
  slug: open-signoz-features-api
- collection_type: open
  name: SigNoz alerts fields API
  slug: open-signoz-fields-api
- collection_type: open
  name: SigNoz alerts gateway API
  slug: open-signoz-gateway-api
- collection_type: open
  name: SigNoz alerts global API
  slug: open-signoz-global-api
- collection_type: open
  name: SigNoz alerts health API
  slug: open-signoz-health-api
- collection_type: open
  name: SigNoz alerts inframonitoring API
  slug: open-signoz-inframonitoring-api
- collection_type: open
  name: SigNoz alerts llmpricingrules API
  slug: open-signoz-llmpricingrules-api
- collection_type: open
  name: SigNoz alerts logs API
  slug: open-signoz-logs-api
- collection_type: open
  name: SigNoz alerts metrics API
  slug: open-signoz-metrics-api
- collection_type: open
  name: SigNoz alerts orgs API
  slug: open-signoz-orgs-api
- collection_type: open
  name: SigNoz alerts preferences API
  slug: open-signoz-preferences-api
- collection_type: open
  name: SigNoz alerts querier API
  slug: open-signoz-querier-api
- collection_type: open
  name: SigNoz alerts role API
  slug: open-signoz-role-api
- collection_type: open
  name: SigNoz alerts routepolicies API
  slug: open-signoz-routepolicies-api
- collection_type: open
  name: SigNoz alerts rules API
  slug: open-signoz-rules-api
- collection_type: open
  name: SigNoz alerts serviceaccount API
  slug: open-signoz-serviceaccount-api
- collection_type: open
  name: SigNoz alerts sessions API
  slug: open-signoz-sessions-api
- collection_type: open
  name: SigNoz alerts spanmapper API
  slug: open-signoz-spanmapper-api
- collection_type: open
  name: SigNoz alerts tracedetail API
  slug: open-signoz-tracedetail-api
- collection_type: open
  name: SigNoz alerts traces API
  slug: open-signoz-traces-api
- collection_type: open
  name: SigNoz alerts users API
  slug: open-signoz-users-api
- collection_type: open
  name: SigNoz alerts zeus API
  slug: open-signoz-zeus-api
- collection_type: open
  name: SigNoz
  slug: open-signoz
common:
- group: design
  href: https://artifacts.apis.io/signoz/rules/signoz-rules.yml
  title: ''
  type: Spectral
  url: rules/signoz-rules.yml
- group: design
  href: https://artifacts.apis.io/signoz/rules/signoz-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/signoz-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/signoz/json-ld/signoz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signoz-context.jsonld
- group: design
  href: https://artifacts.apis.io/signoz/vocabulary/signoz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signoz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signoz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signoz/data-model/signoz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signoz-data-model.yml
- group: design
  href: https://artifacts.apis.io/signoz/errors/signoz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signoz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signoz/conformance/signoz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signoz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signoz/llms/signoz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signoz-llms.txt
- group: other
  href: https://artifacts.apis.io/signoz/hosts/signoz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signoz-hosts.yml
- group: build
  href: https://artifacts.apis.io/signoz/integrations/signoz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/signoz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/signoz/vendors/signoz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signoz-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.signoz.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signoz.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signoz.io/legal/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://signoz.io/docs/install/
- group: commercial
  href: https://artifacts.apis.io/signoz/plans/signoz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signoz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signoz/rate-limits/signoz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signoz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signoz/finops/signoz-finops.yml
  title: ''
  type: FinOps
  url: finops/signoz-finops.yml
- group: other
  href: https://artifacts.apis.io/signoz/capabilities/signoz-capability-edges.yml
  title: SigNoz Business Capability Map
  type: CapabilityMap
  url: capabilities/signoz-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SigNoz/signoz/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SigNoz/signoz/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/SigNoz/signoz/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/SigNoz/signoz/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SigNoz/signoz/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/signoz/overview
- group: agent
  href: https://artifacts.apis.io/signoz/agentic-access/signoz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signoz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signoz/security/signoz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signoz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signoz/authentication/signoz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signoz-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signozio
- group: company
  title: ''
  type: Website
  url: https://signoz.io
- group: docs
  title: ''
  type: Documentation
  url: https://signoz.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://signoz.io/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SigNoz
- group: company
  title: ''
  type: Blog
  url: https://signoz.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://signoz.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://signoz.io/support/
- group: operate
  title: ''
  type: Community
  url: https://signoz.io/slack/
- group: other
  title: ''
  type: Enterprise
  url: https://signoz.io/enterprise/
- group: operate
  title: ''
  type: ChangeLog
  url: https://signoz.io/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signoz.io/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/SigNoz/signoz-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/SigNoz/agent-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://signoz.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/signoz/signoz
created: '2026-03-25'
description: SigNoz is an open source observability platform with logs, traces, and metrics in a single pane, built natively on OpenTelemetry. It is a full-stack open-source APM and observability tool that serves as an open-source alternative to DataDog, NewRelic, and other proprietary monitoring solutions. SigNoz provides distributed tracing, log management, infrastructure monitoring, and alerting capabilities unified under a single interface.
examples:
- key_count: 3
  name: SigNoz Create Alert Example
  slug: signoz-create-alert-example
- key_count: 3
  name: SigNoz List Ingestion Keys Example
  slug: signoz-list-ingestion-keys-example
- key_count: 3
  name: SigNoz Query Traces Example
  slug: signoz-query-traces-example
finops:
- has_sources: true
  method: derived
  name: SigNoz Finops
  primary_unit: account
  service_category: ''
  slug: signoz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signoz.png
json_schemas:
- name: SigNoz Alert
  property_count: 15
  slug: signoz-alert
- name: AlertmanagertypesChannel
  property_count: 7
  slug: signoz-alertmanagertypes-channel
- name: AlertmanagertypesDeprecatedGettableAlert
  property_count: 8
  slug: signoz-alertmanagertypes-deprecated-gettable-alert
- name: AlertmanagertypesGettableRoutePolicy
  property_count: 11
  slug: signoz-alertmanagertypes-gettable-route-policy
- name: AlertmanagertypesPostableRoutePolicy
  property_count: 6
  slug: signoz-alertmanagertypes-postable-route-policy
- name: AuthtypesGettableAuthDomain
  property_count: 12
  slug: signoz-authtypes-gettable-auth-domain
- name: AuthtypesGettableObjects
  property_count: 2
  slug: signoz-authtypes-gettable-objects
- name: AuthtypesGettableResources
  property_count: 2
  slug: signoz-authtypes-gettable-resources
- name: AuthtypesGettableToken
  property_count: 4
  slug: signoz-authtypes-gettable-token
- name: AuthtypesGettableTransaction
  property_count: 3
  slug: signoz-authtypes-gettable-transaction
- name: AuthtypesPatchableObjects
  property_count: 2
  slug: signoz-authtypes-patchable-objects
- name: AuthtypesPatchableRole
  property_count: 1
  slug: signoz-authtypes-patchable-role
- name: AuthtypesPostableAuthDomain
  property_count: 2
  slug: signoz-authtypes-postable-auth-domain
- name: AuthtypesPostableRole
  property_count: 2
  slug: signoz-authtypes-postable-role
- name: AuthtypesRole
  property_count: 7
  slug: signoz-authtypes-role
- name: AuthtypesSessionContext
  property_count: 2
  slug: signoz-authtypes-session-context
- name: AuthtypesTransaction
  property_count: 2
  slug: signoz-authtypes-transaction
- name: AuthtypesUpdateableAuthDomain
  property_count: 1
  slug: signoz-authtypes-updateable-auth-domain
- name: AuthtypesUserWithRoles
  property_count: 9
  slug: signoz-authtypes-user-with-roles
- name: CloudintegrationtypesAccount
  property_count: 9
  slug: signoz-cloudintegrationtypes-account
- name: CloudintegrationtypesCredentials
  property_count: 4
  slug: signoz-cloudintegrationtypes-credentials
- name: CloudintegrationtypesGettableAgentCheckIn
  property_count: 8
  slug: signoz-cloudintegrationtypes-gettable-agent-check-in
- name: CloudintegrationtypesPostableAccount
  property_count: 2
  slug: signoz-cloudintegrationtypes-postable-account
- name: CloudintegrationtypesPostableAgentCheckIn
  property_count: 5
  slug: signoz-cloudintegrationtypes-postable-agent-check-in
- name: CloudintegrationtypesService
  property_count: 9
  slug: signoz-cloudintegrationtypes-service
- name: ConfigReceiver
  property_count: 19
  slug: signoz-config-receiver
- name: SigNoz Dashboard
  property_count: 9
  slug: signoz-dashboard
- name: DashboardtypesGettablePublicDasbhboard
  property_count: 3
  slug: signoz-dashboardtypes-gettable-public-dasbhboard
- name: DashboardtypesGettablePublicDashboardData
  property_count: 2
  slug: signoz-dashboardtypes-gettable-public-dashboard-data
- name: DashboardtypesPostablePublicDashboard
  property_count: 2
  slug: signoz-dashboardtypes-postable-public-dashboard
- name: DashboardtypesUpdatablePublicDashboard
  property_count: 2
  slug: signoz-dashboardtypes-updatable-public-dashboard
- name: FactoryResponse
  property_count: 2
  slug: signoz-factory-response
- name: FeaturetypesGettableFeature
  property_count: 7
  slug: signoz-featuretypes-gettable-feature
- name: GatewaytypesGettableCreatedIngestionKeyLimit
  property_count: 1
  slug: signoz-gatewaytypes-gettable-created-ingestion-key-limit
- name: GatewaytypesGettableCreatedIngestionKey
  property_count: 2
  slug: signoz-gatewaytypes-gettable-created-ingestion-key
- name: GatewaytypesGettableIngestionKeys
  property_count: 2
  slug: signoz-gatewaytypes-gettable-ingestion-keys
- name: GatewaytypesPostableIngestionKeyLimit
  property_count: 3
  slug: signoz-gatewaytypes-postable-ingestion-key-limit
- name: GatewaytypesPostableIngestionKey
  property_count: 3
  slug: signoz-gatewaytypes-postable-ingestion-key
- name: GatewaytypesUpdatableIngestionKeyLimit
  property_count: 2
  slug: signoz-gatewaytypes-updatable-ingestion-key-limit
- name: GlobaltypesConfig
  property_count: 4
  slug: signoz-globaltypes-config
- name: InframonitoringtypesHosts
  property_count: 6
  slug: signoz-inframonitoringtypes-hosts
- name: InframonitoringtypesPods
  property_count: 6
  slug: signoz-inframonitoringtypes-pods
- name: InframonitoringtypesPostableHosts
  property_count: 7
  slug: signoz-inframonitoringtypes-postable-hosts
- name: InframonitoringtypesPostablePods
  property_count: 7
  slug: signoz-inframonitoringtypes-postable-pods
- name: SigNoz Ingestion Key
  property_count: 7
  slug: signoz-ingestion-key
- name: LlmpricingruletypesGettablePricingRules
  property_count: 4
  slug: signoz-llmpricingruletypes-gettable-pricing-rules
- name: LlmpricingruletypesLLMPricingRule
  property_count: 15
  slug: signoz-llmpricingruletypes-llmpricing-rule
- name: LlmpricingruletypesUpdatableLLMPricingRules
  property_count: 1
  slug: signoz-llmpricingruletypes-updatable-llmpricing-rules
- name: MetricsexplorertypesMetricHighlightsResponse
  property_count: 4
  slug: signoz-metricsexplorertypes-metric-highlights-response
- name: MetricsexplorertypesMetricMetadata
  property_count: 5
  slug: signoz-metricsexplorertypes-metric-metadata
- name: MetricsexplorertypesStatsRequest
  property_count: 6
  slug: signoz-metricsexplorertypes-stats-request
- name: MetricsexplorertypesTreemapRequest
  property_count: 5
  slug: signoz-metricsexplorertypes-treemap-request
- name: MetricsexplorertypesTreemapResponse
  property_count: 2
  slug: signoz-metricsexplorertypes-treemap-response
- name: MetricsexplorertypesUpdateMetricMetadataRequest
  property_count: 6
  slug: signoz-metricsexplorertypes-update-metric-metadata-request
- name: PreferencetypesPreference
  property_count: 7
  slug: signoz-preferencetypes-preference
- name: PreferencetypesUpdatablePreference
  property_count: 1
  slug: signoz-preferencetypes-updatable-preference
- name: PromotetypesPromotePath
  property_count: 3
  slug: signoz-promotetypes-promote-path
- name: Querybuildertypesv5QueryRangeRequest
  property_count: 8
  slug: signoz-querybuildertypesv5-query-range-request
- name: Querybuildertypesv5QueryRangeResponse
  property_count: 4
  slug: signoz-querybuildertypesv5-query-range-response
- name: RulestatehistorytypesGettableRuleStateHistoryContributor
  property_count: 5
  slug: signoz-rulestatehistorytypes-gettable-rule-state-history-contributor
- name: RulestatehistorytypesGettableRuleStateHistoryStats
  property_count: 8
  slug: signoz-rulestatehistorytypes-gettable-rule-state-history-stats
- name: RulestatehistorytypesGettableRuleStateTimeline
  property_count: 3
  slug: signoz-rulestatehistorytypes-gettable-rule-state-timeline
- name: RuletypesPlannedMaintenance
  property_count: 11
  slug: signoz-ruletypes-planned-maintenance
- name: RuletypesPostablePlannedMaintenance
  property_count: 4
  slug: signoz-ruletypes-postable-planned-maintenance
- name: RuletypesPostableRule
  property_count: 16
  slug: signoz-ruletypes-postable-rule
- name: RuletypesRule
  property_count: 22
  slug: signoz-ruletypes-rule
- name: ServiceaccounttypesGettableFactorAPIKey
  property_count: 7
  slug: signoz-serviceaccounttypes-gettable-factor-apikey
- name: ServiceaccounttypesPostableFactorAPIKey
  property_count: 2
  slug: signoz-serviceaccounttypes-postable-factor-apikey
- name: ServiceaccounttypesServiceAccount
  property_count: 7
  slug: signoz-serviceaccounttypes-service-account
- name: ServiceaccounttypesServiceAccountWithRoles
  property_count: 8
  slug: signoz-serviceaccounttypes-service-account-with-roles
- name: ServiceaccounttypesUpdatableFactorAPIKey
  property_count: 2
  slug: signoz-serviceaccounttypes-updatable-factor-apikey
- name: SpantypesPostableSpanMapperGroup
  property_count: 4
  slug: signoz-spantypes-postable-span-mapper-group
- name: SpantypesPostableSpanMapper
  property_count: 4
  slug: signoz-spantypes-postable-span-mapper
- name: SpantypesSpanMapperGroup
  property_count: 10
  slug: signoz-spantypes-span-mapper-group
- name: SpantypesSpanMapper
  property_count: 10
  slug: signoz-spantypes-span-mapper
- name: SpantypesUpdatableSpanMapperGroup
  property_count: 3
  slug: signoz-spantypes-updatable-span-mapper-group
- name: SpantypesUpdatableSpanMapper
  property_count: 3
  slug: signoz-spantypes-updatable-span-mapper
- name: TelemetrytypesGettableFieldKeys
  property_count: 2
  slug: signoz-telemetrytypes-gettable-field-keys
- name: TelemetrytypesGettableFieldValues
  property_count: 2
  slug: signoz-telemetrytypes-gettable-field-values
- name: TracedetailtypesGettableWaterfallTrace
  property_count: 12
  slug: signoz-tracedetailtypes-gettable-waterfall-trace
- name: TracedetailtypesPostableWaterfall
  property_count: 4
  slug: signoz-tracedetailtypes-postable-waterfall
- name: TypesDeprecatedUser
  property_count: 9
  slug: signoz-types-deprecated-user
- name: TypesIdentifiable
  property_count: 1
  slug: signoz-types-identifiable
- name: TypesInvite
  property_count: 9
  slug: signoz-types-invite
- name: TypesOrganization
  property_count: 7
  slug: signoz-types-organization
- name: TypesResetPasswordToken
  property_count: 4
  slug: signoz-types-reset-password-token
- name: TypesUser
  property_count: 8
  slug: signoz-types-user
- name: ZeustypesGettableHost
  property_count: 4
  slug: signoz-zeustypes-gettable-host
- name: ZeustypesPostableHost
  property_count: 1
  slug: signoz-zeustypes-postable-host
- name: ZeustypesPostableProfile
  property_count: 9
  slug: signoz-zeustypes-postable-profile
json_structures:
- name: SigNoz Alert Structure
  property_count: 0
  slug: signoz-alert-structure
- name: SigNoz Dashboard Structure
  property_count: 0
  slug: signoz-dashboard-structure
jsonld:
- class_count: 35
  name: Signoz Context
  property_count: 3
  slug: signoz-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: SigNoz
nav: Providers
network: true
overview: 'SigNoz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Alerts API, Authdomains API, Authz API, and 26 more. Tagged areas include APM, Alerting, Cloud Monitoring, Dashboards, and Distributed Tracing.


  The SigNoz catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SigNoz''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, support, and 38 more developer resources.'
plans:
- name: SigNoz Plans Pricing
  plan_count: 4
  slug: signoz-plans-pricing
- name: SigNoz Price Estimates
  plan_count: 0
  slug: signoz-price-estimates
random_paper: 26
rate_limits:
- limit_count: 5
  name: SigNoz Rate Limits
  slug: signoz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SigNoz — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: signoz-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SigNoz API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 6
  slug: signoz-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.94
  coverage:
    artifact_dirs: 40
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.2
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 72.5
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/signoz/signoz-2026-06-20T193914.png
security:
- kind: authentication
  name: SigNoz Authentication
  slug: signoz-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SigNoz Domain Security
  slug: signoz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: signoz-creating-alerts
  slug: signoz-creating-alerts
- name: signoz-creating-dashboards
  slug: signoz-creating-dashboards
- name: signoz-explaining-alerts
  slug: signoz-explaining-alerts
- name: signoz-explaining-dashboards
  slug: signoz-explaining-dashboards
- name: signoz-generating-queries
  slug: signoz-generating-queries
- name: signoz-investigating-alerts
  slug: signoz-investigating-alerts
- name: signoz-managing-views
  slug: signoz-managing-views
- name: signoz-mcp-setup
  slug: signoz-mcp-setup
- name: signoz-modifying-dashboards
  slug: signoz-modifying-dashboards
- name: signoz-searching-docs
  slug: signoz-searching-docs
- name: signoz-writing-clickhouse-queries
  slug: signoz-writing-clickhouse-queries
slug: signoz
tags:
- APM
- Alerting
- Cloud Monitoring
- Dashboards
- Distributed Tracing
- Infrastructure Monitoring
- Logs
- Metrics
- Observability
- OpenTelemetry
- Open Source
- Monitoring
website: https://signoz.io
---
