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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 315
  human_in_the_loop: 2
  name: Cortex Agentic Access
  operation_count: 569
  slug: cortex-idp-agentic-access
  summary_line: 569 operations · 315 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: Arbitrary key/value metadata attached to catalog entities.
  name: Cortex Custom Data API
  slug: cortex-idp-custom-data-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: Deployment events recorded per catalog entity.
  name: Cortex Deploys API
  slug: cortex-idp-deploys-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: Time-boxed improvement campaigns driving entities toward a Scorecard target.
  name: Cortex Initiatives API
  slug: cortex-idp-initiatives-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: Standards that measure catalog entities, with scores and exemptions.
  name: Cortex Scorecards API
  slug: cortex-idp-scorecards-api
- description: REST endpoints to list and inspect entity-to-entity dependencies (caller and callee) and the relationships used to build the service graph.
  name: Cortex Dependencies API
  slug: dependencies-api
- description: REST endpoints for managing and querying Workflow runs, used to drive developer self-service actions and scaffolding from the Cortex IDP.
  name: Cortex Workflow Runs API
  slug: workflows-api
- description: Model Context Protocol server exposing Cortex catalog, scorecards, dependencies, and on-call data to AI agents and copilots through MCP tools and resources.
  name: Cortex MCP Server
  slug: mcp
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The API Keys API from Cortex — 2 operation(s) for api keys.
  name: Cortex API Keys API
  slug: cortex-idp-api-keys-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Audit Logs API from Cortex — 1 operation(s) for audit logs.
  name: Cortex Audit Logs API
  slug: cortex-idp-audit-logs-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Catalog Entities API from Cortex — 13 operation(s) for catalog entities.
  name: Cortex Catalog Entities API
  slug: cortex-idp-catalog-entities-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Catalogs API from Cortex — 2 operation(s) for catalogs.
  name: Cortex Catalogs API
  slug: cortex-idp-catalogs-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Custom Data [Advanced] API from Cortex — 1 operation(s) for custom data [advanced].
  name: Cortex Custom Data [Advanced] API
  slug: cortex-idp-custom-data-advanced-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Custom Events API from Cortex — 2 operation(s) for custom events.
  name: Cortex Custom Events API
  slug: cortex-idp-custom-events-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Custom Metrics API from Cortex — 4 operation(s) for custom metrics.
  name: Cortex Custom Metrics API
  slug: cortex-idp-custom-metrics-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Dependencies API from Cortex — 3 operation(s) for dependencies.
  name: Cortex Dependencies API
  slug: cortex-idp-dependencies-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The dev-login-controller API from Cortex — 1 operation(s) for dev-login-controller.
  name: Cortex Dev Login Controller API
  slug: cortex-idp-dev-login-controller-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Discovery Audit API from Cortex — 1 operation(s) for discovery audit.
  name: Cortex Discovery Audit API
  slug: cortex-idp-discovery-audit-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Docs API from Cortex — 1 operation(s) for docs.
  name: Cortex Docs API
  slug: cortex-idp-docs-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: 'The Eng Intel: 1-Registry API from Cortex — 1 operation(s) for eng intel: 1-registry.'
  name: 'Cortex Eng Intel: 1-Registry API'
  slug: cortex-idp-eng-intel-1-registry-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: 'The Eng Intel: 2-Metrics API from Cortex — 1 operation(s) for eng intel: 2-metrics.'
  name: 'Cortex Eng Intel: 2-Metrics API'
  slug: cortex-idp-eng-intel-2-metrics-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: 'The Eng Intel: 3-Trace API from Cortex — 1 operation(s) for eng intel: 3-trace.'
  name: 'Cortex Eng Intel: 3-Trace API'
  slug: cortex-idp-eng-intel-3-trace-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: 'The Eng Intel: User Labels API from Cortex — 3 operation(s) for eng intel: user labels.'
  name: 'Cortex Eng Intel: User Labels API'
  slug: cortex-idp-eng-intel-user-labels-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Entity Relationship Types API from Cortex — 2 operation(s) for entity relationship types.
  name: Cortex Entity Relationship Types API
  slug: cortex-idp-entity-relationship-types-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Entity Relationships API from Cortex — 3 operation(s) for entity relationships.
  name: Cortex Entity Relationships API
  slug: cortex-idp-entity-relationships-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Entity Types API from Cortex — 2 operation(s) for entity types.
  name: Cortex Entity Types API
  slug: cortex-idp-entity-types-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The GitOps Logs API from Cortex — 1 operation(s) for gitops logs.
  name: Cortex GitOps Logs API
  slug: cortex-idp-gitops-logs-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Groups API from Cortex — 1 operation(s) for groups.
  name: Cortex Groups API
  slug: cortex-idp-groups-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Integration Status API from Cortex — 1 operation(s) for integration status.
  name: Cortex Integration Status API
  slug: cortex-idp-integration-status-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Anthropic API from Cortex — 6 operation(s) for [integrations] anthropic.
  name: Cortex [Integrations] Anthropic API
  slug: cortex-idp-integrations-anthropic-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Apiiro API from Cortex — 6 operation(s) for [integrations] apiiro.
  name: Cortex [Integrations] Apiiro API
  slug: cortex-idp-integrations-apiiro-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] ArgoCD API from Cortex — 6 operation(s) for [integrations] argocd.
  name: Cortex [Integrations] ArgoCD API
  slug: cortex-idp-integrations-argocd-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] AWS API from Cortex — 6 operation(s) for [integrations] aws.
  name: Cortex [Integrations] AWS API
  slug: cortex-idp-integrations-aws-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Azure Active Directory API from Cortex — 4 operation(s) for [integrations] azure active directory.
  name: Cortex [Integrations] Azure Active Directory API
  slug: cortex-idp-integrations-azure-active-directory-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Azure Devops API from Cortex — 6 operation(s) for [integrations] azure devops.
  name: Cortex [Integrations] Azure Devops API
  slug: cortex-idp-integrations-azure-devops-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Azure Resources API from Cortex — 7 operation(s) for [integrations] azure resources.
  name: Cortex [Integrations] Azure Resources API
  slug: cortex-idp-integrations-azure-resources-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] BambooHR API from Cortex — 4 operation(s) for [integrations] bamboohr.
  name: Cortex [Integrations] BambooHR API
  slug: cortex-idp-integrations-bamboohr-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Bitbucket API from Cortex — 6 operation(s) for [integrations] bitbucket.
  name: Cortex [Integrations] Bitbucket API
  slug: cortex-idp-integrations-bitbucket-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Bugsnag API from Cortex — 4 operation(s) for [integrations] bugsnag.
  name: Cortex [Integrations] Bugsnag API
  slug: cortex-idp-integrations-bugsnag-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Buildkite API from Cortex — 4 operation(s) for [integrations] buildkite.
  name: Cortex [Integrations] Buildkite API
  slug: cortex-idp-integrations-buildkite-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Checkmarx SAST API from Cortex — 4 operation(s) for [integrations] checkmarx sast.
  name: Cortex [Integrations] Checkmarx SAST API
  slug: cortex-idp-integrations-checkmarx-sast-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] CircleCI API from Cortex — 6 operation(s) for [integrations] circleci.
  name: Cortex [Integrations] CircleCI API
  slug: cortex-idp-integrations-circleci-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] ClickUp API from Cortex — 4 operation(s) for [integrations] clickup.
  name: Cortex [Integrations] ClickUp API
  slug: cortex-idp-integrations-clickup-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Codecov API from Cortex — 4 operation(s) for [integrations] codecov.
  name: Cortex [Integrations] Codecov API
  slug: cortex-idp-integrations-codecov-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Coralogix API from Cortex — 6 operation(s) for [integrations] coralogix.
  name: Cortex [Integrations] Coralogix API
  slug: cortex-idp-integrations-coralogix-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Datadog API from Cortex — 6 operation(s) for [integrations] datadog.
  name: Cortex [Integrations] Datadog API
  slug: cortex-idp-integrations-datadog-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Dynatrace API from Cortex — 4 operation(s) for [integrations] dynatrace.
  name: Cortex [Integrations] Dynatrace API
  slug: cortex-idp-integrations-dynatrace-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Firehydrant API from Cortex — 4 operation(s) for [integrations] firehydrant.
  name: Cortex [Integrations] Firehydrant API
  slug: cortex-idp-integrations-firehydrant-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] GitHub API from Cortex — 8 operation(s) for [integrations] github.
  name: Cortex [Integrations] GitHub API
  slug: cortex-idp-integrations-github-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] GitLab API from Cortex — 6 operation(s) for [integrations] gitlab.
  name: Cortex [Integrations] GitLab API
  slug: cortex-idp-integrations-gitlab-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Harness API from Cortex — 6 operation(s) for [integrations] harness.
  name: Cortex [Integrations] Harness API
  slug: cortex-idp-integrations-harness-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Incident.io API from Cortex — 6 operation(s) for [integrations] incident.io.
  name: Cortex [Integrations] Incident.io API
  slug: cortex-idp-integrations-incident-io-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Instana API from Cortex — 4 operation(s) for [integrations] instana.
  name: Cortex [Integrations] Instana API
  slug: cortex-idp-integrations-instana-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Jenkins API from Cortex — 6 operation(s) for [integrations] jenkins.
  name: Cortex [Integrations] Jenkins API
  slug: cortex-idp-integrations-jenkins-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Jira API from Cortex — 6 operation(s) for [integrations] jira.
  name: Cortex [Integrations] Jira API
  slug: cortex-idp-integrations-jira-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Kubernetes API from Cortex — 1 operation(s) for [integrations] kubernetes.
  name: Cortex [Integrations] Kubernetes API
  slug: cortex-idp-integrations-kubernetes-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] LaunchDarkly API from Cortex — 6 operation(s) for [integrations] launchdarkly.
  name: Cortex [Integrations] LaunchDarkly API
  slug: cortex-idp-integrations-launchdarkly-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Lightstep API from Cortex — 4 operation(s) for [integrations] lightstep.
  name: Cortex [Integrations] Lightstep API
  slug: cortex-idp-integrations-lightstep-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Mend SAST API from Cortex — 4 operation(s) for [integrations] mend sast.
  name: Cortex [Integrations] Mend SAST API
  slug: cortex-idp-integrations-mend-sast-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Mend SCA API from Cortex — 4 operation(s) for [integrations] mend sca.
  name: Cortex [Integrations] Mend SCA API
  slug: cortex-idp-integrations-mend-sca-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] New Relic API from Cortex — 6 operation(s) for [integrations] new relic.
  name: Cortex [Integrations] New Relic API
  slug: cortex-idp-integrations-new-relic-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Okta API from Cortex — 4 operation(s) for [integrations] okta.
  name: Cortex [Integrations] Okta API
  slug: cortex-idp-integrations-okta-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Opsgenie API from Cortex — 4 operation(s) for [integrations] opsgenie.
  name: Cortex [Integrations] Opsgenie API
  slug: cortex-idp-integrations-opsgenie-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] PagerDuty API from Cortex — 4 operation(s) for [integrations] pagerduty.
  name: Cortex [Integrations] PagerDuty API
  slug: cortex-idp-integrations-pagerduty-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Prometheus API from Cortex — 6 operation(s) for [integrations] prometheus.
  name: Cortex [Integrations] Prometheus API
  slug: cortex-idp-integrations-prometheus-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Rollbar API from Cortex — 4 operation(s) for [integrations] rollbar.
  name: Cortex [Integrations] Rollbar API
  slug: cortex-idp-integrations-rollbar-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Rootly API from Cortex — 4 operation(s) for [integrations] rootly.
  name: Cortex [Integrations] Rootly API
  slug: cortex-idp-integrations-rootly-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Semgrep API from Cortex — 6 operation(s) for [integrations] semgrep.
  name: Cortex [Integrations] Semgrep API
  slug: cortex-idp-integrations-semgrep-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Sentry API from Cortex — 4 operation(s) for [integrations] sentry.
  name: Cortex [Integrations] Sentry API
  slug: cortex-idp-integrations-sentry-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] ServiceNow API from Cortex — 4 operation(s) for [integrations] servicenow.
  name: Cortex [Integrations] ServiceNow API
  slug: cortex-idp-integrations-servicenow-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] SignalFx API from Cortex — 4 operation(s) for [integrations] signalfx.
  name: Cortex [Integrations] SignalFx API
  slug: cortex-idp-integrations-signalfx-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Snyk API from Cortex — 4 operation(s) for [integrations] snyk.
  name: Cortex [Integrations] Snyk API
  slug: cortex-idp-integrations-snyk-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] SonarQube API from Cortex — 6 operation(s) for [integrations] sonarqube.
  name: Cortex [Integrations] SonarQube API
  slug: cortex-idp-integrations-sonarqube-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] SumoLogic API from Cortex — 4 operation(s) for [integrations] sumologic.
  name: Cortex [Integrations] SumoLogic API
  slug: cortex-idp-integrations-sumologic-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Veracode API from Cortex — 4 operation(s) for [integrations] veracode.
  name: Cortex [Integrations] Veracode API
  slug: cortex-idp-integrations-veracode-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] VictorOps API from Cortex — 4 operation(s) for [integrations] victorops.
  name: Cortex [Integrations] VictorOps API
  slug: cortex-idp-integrations-victorops-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Wiz API from Cortex — 4 operation(s) for [integrations] wiz.
  name: Cortex [Integrations] Wiz API
  slug: cortex-idp-integrations-wiz-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] Workday API from Cortex — 4 operation(s) for [integrations] workday.
  name: Cortex [Integrations] Workday API
  slug: cortex-idp-integrations-workday-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The [Integrations] xMatters API from Cortex — 4 operation(s) for [integrations] xmatters.
  name: Cortex [Integrations] xMatters API
  slug: cortex-idp-integrations-xmatters-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The IP Allowlist API from Cortex — 2 operation(s) for ip allowlist.
  name: Cortex IP Allowlist API
  slug: cortex-idp-ip-allowlist-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The My Workspace API from Cortex — 1 operation(s) for my workspace.
  name: Cortex My Workspace API
  slug: cortex-idp-my-workspace-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Notification Logs API from Cortex — 2 operation(s) for notification logs.
  name: Cortex Notification Logs API
  slug: cortex-idp-notification-logs-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The On-call API from Cortex — 2 operation(s) for on-call.
  name: Cortex On Call API
  slug: cortex-idp-on-call-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Packages API from Cortex — 18 operation(s) for packages.
  name: Cortex Packages API
  slug: cortex-idp-packages-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Plugins API from Cortex — 2 operation(s) for plugins.
  name: Cortex Plugins API
  slug: cortex-idp-plugins-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The public-scim-schema-controller API from Cortex — 2 operation(s) for public-scim-schema-controller.
  name: Cortex Public SCIM Schema Controller API
  slug: cortex-idp-public-scim-schema-controller-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Queries API from Cortex — 2 operation(s) for queries.
  name: Cortex Queries API
  slug: cortex-idp-queries-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Scaffolder API from Cortex — 2 operation(s) for scaffolder.
  name: Cortex Scaffolder API
  slug: cortex-idp-scaffolder-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The SCIM API from Cortex — 2 operation(s) for scim.
  name: Cortex SCIM API
  slug: cortex-idp-scim-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Secrets API from Cortex — 2 operation(s) for secrets.
  name: Cortex Secrets API
  slug: cortex-idp-secrets-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Team Roles API from Cortex — 1 operation(s) for team roles.
  name: Cortex Team Roles API
  slug: cortex-idp-team-roles-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Teams [Advanced] API from Cortex — 2 operation(s) for teams [advanced].
  name: Cortex Teams [Advanced] API
  slug: cortex-idp-teams-advanced-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Teams API from Cortex — 5 operation(s) for teams.
  name: Cortex Teams API
  slug: cortex-idp-teams-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Teams [Departments] (legacy) API from Cortex — 1 operation(s) for teams [departments] (legacy).
  name: Cortex Teams [Departments] (legacy) API
  slug: cortex-idp-teams-departments-legacy-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Teams Hierarchies API from Cortex — 1 operation(s) for teams hierarchies.
  name: Cortex Teams Hierarchies API
  slug: cortex-idp-teams-hierarchies-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Users API from Cortex — 2 operation(s) for users.
  name: Cortex Users API
  slug: cortex-idp-users-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Verifications API from Cortex — 3 operation(s) for verifications.
  name: Cortex Verifications API
  slug: cortex-idp-verifications-api
- baseURL: https://api.getcortexapp.com/api/v1
  baseurl_source: declared
  description: The Workflows API from Cortex — 7 operation(s) for workflows.
  name: Cortex Workflows API
  slug: cortex-idp-workflows-api
artifact_total: 355
collections:
- collection_type: open
  name: Cortex REST Catalog API
  slug: open-cortex-idp-catalog-api
- collection_type: open
  name: Cortex REST Catalog Custom Data API
  slug: open-cortex-idp-custom-data-api
- collection_type: open
  name: Cortex REST Catalog Deploys API
  slug: open-cortex-idp-deploys-api
- collection_type: open
  name: Cortex REST Catalog Initiatives API
  slug: open-cortex-idp-initiatives-api
- collection_type: open
  name: Cortex REST Catalog Integrations API
  slug: open-cortex-idp-integrations-api
- collection_type: open
  name: Cortex REST Catalog Scorecards API
  slug: open-cortex-idp-scorecards-api
- collection_type: open
  name: Cortex REST API
  slug: open-cortex-idp
common:
- group: operate
  href: https://artifacts.apis.io/cortex-idp/changelog/cortex-idp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cortex-idp-changelog.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cortex.io/guides/dev-onboarding/env-setup-workflow
- group: design
  href: https://artifacts.apis.io/cortex-idp/rules/cortex-idp-rules.yml
  title: ''
  type: Spectral
  url: rules/cortex-idp-rules.yml
- group: design
  href: https://artifacts.apis.io/cortex-idp/json-ld/cortex-idp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cortex-idp-context.jsonld
- group: design
  href: https://artifacts.apis.io/cortex-idp/vocabulary/cortex-idp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cortex-idp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cortex-idp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cortex-idp/data-model/cortex-idp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cortex-idp-data-model.yml
- group: design
  href: https://artifacts.apis.io/cortex-idp/errors/cortex-idp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cortex-idp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cortex-idp/conformance/cortex-idp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cortex-idp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cortex-idp/llms/cortex-idp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cortex-idp-llms.txt
- group: other
  href: https://artifacts.apis.io/cortex-idp/a2a/cortex-idp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cortex-idp-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cortex-idp/mcp/cortex-idp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cortex-idp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cortex-idp/well-known/cortex-idp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cortex-idp-well-known.yml
- group: other
  href: https://artifacts.apis.io/cortex-idp/hosts/cortex-idp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cortex-idp-hosts.yml
- group: build
  href: https://artifacts.apis.io/cortex-idp/integrations/cortex-idp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cortex-idp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cortex-idp/vendors/cortex-idp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cortex-idp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cortex.io/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cortex.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cortex.io/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cortex.io/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cortexapps
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cortex.io/changelog
- group: auth
  href: https://artifacts.apis.io/cortex-idp/security/cortex-idp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cortex-idp-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cortex.io/blog
- group: other
  href: https://artifacts.apis.io/cortex-idp/capabilities/cortex-idp-capability-edges.yml
  title: Cortex Business Capability Map
  type: CapabilityMap
  url: capabilities/cortex-idp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cortex-idp/agentic-access/cortex-idp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cortex-idp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cortex-idp/authentication/cortex-idp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cortex-idp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cortexapp
- group: company
  title: ''
  type: Website
  url: https://www.cortex.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cortex.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cortex.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cortex.io/api
- group: company
  title: ''
  type: Blog
  url: https://www.cortex.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cortex.io
- group: commercial
  href: https://artifacts.apis.io/cortex-idp/plans/cortex-idp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cortex-idp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cortex-idp/rate-limits/cortex-idp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cortex-idp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cortex-idp/finops/cortex-idp-finops.yml
  title: ''
  type: FinOps
  url: finops/cortex-idp-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cortex.io/pricing
created: '2026-07-11'
description: Cortex (cortex.io) is an internal developer portal (IDP) and software catalog platform. It gives engineering organizations a catalog of services and entities, Scorecards that measure those entities against production-readiness and reliability standards, Initiatives for driving improvement campaigns, and roughly thirty integrations (GitHub, PagerDuty, Datadog, Kubernetes, and more) that hydrate the catalog. Cortex exposes a documented REST API (base https://api.getcortexapp.com/api/v1) with Bearer/API-key authentication covering the Catalog/Entities, Scorecards, Custom Data, Initiatives, Deploys, Teams, and Integrations. NOTE - this is Cortex.io the internal developer portal / service catalog & scorecards company, NOT Cortex XSOAR (Palo Alto Networks), NOT the Cortex crypto token, and NOT Orange Logic's Cortex DAM.
finops:
- has_sources: true
  method: generated
  name: Cortex Finops
  primary_unit: ''
  service_category: Developer Tools and Platform Engineering
  slug: cortex-idp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cortex-idp.png
json_schemas:
- name: ActiveDirectoryConfigurationRequest
  property_count: 4
  slug: cortex-idp-active-directory-configuration-request
- name: ActiveDirectoryConfiguration
  property_count: 4
  slug: cortex-idp-active-directory-configuration
- name: AllGithubConfigurationResponse
  property_count: 1
  slug: cortex-idp-all-github-configuration-response
- name: AnthropicConfigurationRequest
  property_count: 4
  slug: cortex-idp-anthropic-configuration-request
- name: AnthropicConfiguration
  property_count: 4
  slug: cortex-idp-anthropic-configuration
- name: AnthropicUpdateConfigurationRequest
  property_count: 4
  slug: cortex-idp-anthropic-update-configuration-request
- name: ApiKeyDefinition
  property_count: 7
  slug: cortex-idp-api-key-definition
- name: ApiiroConfigurationRequest
  property_count: 4
  slug: cortex-idp-apiiro-configuration-request
- name: ApiiroConfiguration
  property_count: 4
  slug: cortex-idp-apiiro-configuration
- name: ApiiroUpdateConfigurationRequest
  property_count: 4
  slug: cortex-idp-apiiro-update-configuration-request
- name: ArgoCDConfigurationRequest
  property_count: 5
  slug: cortex-idp-argo-cdconfiguration-request
- name: ArgoCDConfiguration
  property_count: 5
  slug: cortex-idp-argo-cdconfiguration
- name: AuditLogsResponse
  property_count: 4
  slug: cortex-idp-audit-logs-response
- name: AwsCatalogResponse
  property_count: 2
  slug: cortex-idp-aws-catalog-response
- name: AwsCloudControlTypeResponse
  property_count: 5
  slug: cortex-idp-aws-cloud-control-type-response
- name: AwsCloudControlTypesConfigurationRequest
  property_count: 1
  slug: cortex-idp-aws-cloud-control-types-configuration-request
- name: AwsCloudControlTypesResponse
  property_count: 1
  slug: cortex-idp-aws-cloud-control-types-response
- name: AzureDevopsConfigurationRequest
  property_count: 5
  slug: cortex-idp-azure-devops-configuration-request
- name: AzureDevopsConfiguration
  property_count: 5
  slug: cortex-idp-azure-devops-configuration
- name: AzureDevopsUpdateConfigurationRequest
  property_count: 5
  slug: cortex-idp-azure-devops-update-configuration-request
- name: AzureResourceTypesResponse
  property_count: 5
  slug: cortex-idp-azure-resource-types-response
- name: AzureResourcesConfigurationRequest
  property_count: 6
  slug: cortex-idp-azure-resources-configuration-request
- name: AzureResourcesConfiguration
  property_count: 6
  slug: cortex-idp-azure-resources-configuration
- name: AzureResourcesUpdateConfigurationRequest
  property_count: 6
  slug: cortex-idp-azure-resources-update-configuration-request
- name: BambooHRConfigurationRequest
  property_count: 4
  slug: cortex-idp-bamboo-hrconfiguration-request
- name: BambooHRConfigurationResponse
  property_count: 4
  slug: cortex-idp-bamboo-hrconfiguration-response
- name: BatchPointInTimeRequest
  property_count: 13
  slug: cortex-idp-batch-point-in-time-request
- name: BitbucketCloudPersonalRequest
  property_count: 6
  slug: cortex-idp-bitbucket-cloud-personal-request
- name: BitbucketConfigurationResponse
  property_count: 7
  slug: cortex-idp-bitbucket-configuration-response
- name: BitbucketOnPremBasicRequest
  property_count: 6
  slug: cortex-idp-bitbucket-on-prem-basic-request
- name: BitbucketWorkspaceTokenRequest
  property_count: 5
  slug: cortex-idp-bitbucket-workspace-token-request
- name: BugsnagConfigurationRequest
  property_count: 4
  slug: cortex-idp-bugsnag-configuration-request
- name: BuildkiteConfigurationRequest
  property_count: 2
  slug: cortex-idp-buildkite-configuration-request
- name: BuildkiteConfigurationResponse
  property_count: 2
  slug: cortex-idp-buildkite-configuration-response
- name: BulkCustomDataRequest
  property_count: 1
  slug: cortex-idp-bulk-custom-data-request
- name: BulkCustomDataResponse
  property_count: 2
  slug: cortex-idp-bulk-custom-data-response
- name: BulkDependencyRequest
  property_count: 1
  slug: cortex-idp-bulk-dependency-request
- name: BulkDependencyResponse
  property_count: 1
  slug: cortex-idp-bulk-dependency-response
- name: BulkUpdateEntityRelationshipsResponse
  property_count: 2
  slug: cortex-idp-bulk-update-entity-relationships-response
- name: BulkUserLabelAssignmentRequest
  property_count: 1
  slug: cortex-idp-bulk-user-label-assignment-request
- name: BulkUserLabelAssignmentResponse
  property_count: 1
  slug: cortex-idp-bulk-user-label-assignment-response
- name: CatalogDefinitionResponse
  property_count: 6
  slug: cortex-idp-catalog-definition-response
- name: CatalogDefinitionsListResponse
  property_count: 4
  slug: cortex-idp-catalog-definitions-list-response
- name: CatalogPageListResponse
  property_count: 4
  slug: cortex-idp-catalog-page-list-response
- name: CatalogPageRequest
  property_count: 8
  slug: cortex-idp-catalog-page-request
- name: CatalogPage
  property_count: 11
  slug: cortex-idp-catalog-page
- name: CheckmarxSastConfigurationRequest
  property_count: 3
  slug: cortex-idp-checkmarx-sast-configuration-request
- name: CheckmarxSastConfigurationResponse
  property_count: 3
  slug: cortex-idp-checkmarx-sast-configuration-response
- name: CircleCiConfigurationRequest
  property_count: 4
  slug: cortex-idp-circle-ci-configuration-request
- name: CircleCiConfiguration
  property_count: 4
  slug: cortex-idp-circle-ci-configuration
- name: CircleCiUpdateConfigurationRequest
  property_count: 4
  slug: cortex-idp-circle-ci-update-configuration-request
- name: ClickupConfigurationRequest
  property_count: 1
  slug: cortex-idp-clickup-configuration-request
- name: ClickupConfigurationResponse
  property_count: 1
  slug: cortex-idp-clickup-configuration-response
- name: CodecovConfigurationRequest
  property_count: 2
  slug: cortex-idp-codecov-configuration-request
- name: CodecovConfigurationResponse
  property_count: 2
  slug: cortex-idp-codecov-configuration-response
- name: ConfigurationsRequestAnthropicConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-anthropic-configuration-request
- name: ConfigurationsRequestApiiroConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-apiiro-configuration-request
- name: ConfigurationsRequestArgoCDConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-argo-cdconfiguration-request
- name: ConfigurationsRequestAzureDevopsConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-azure-devops-configuration-request
- name: ConfigurationsRequestBitbucketConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-bitbucket-configuration-request
- name: ConfigurationsRequestCircleCiConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-circle-ci-configuration-request
- name: ConfigurationsRequestCoralogixConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-coralogix-configuration-request
- name: ConfigurationsRequestDatadogConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-datadog-configuration-request
- name: ConfigurationsRequestGitlabConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-gitlab-configuration-request
- name: ConfigurationsRequestHarnessConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-harness-configuration-request
- name: ConfigurationsRequestIncidentIoConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-incident-io-configuration-request
- name: ConfigurationsRequestJiraConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-jira-configuration-request
- name: ConfigurationsRequestLaunchDarklyConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-launch-darkly-configuration-request
- name: ConfigurationsRequestNewrelicConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-newrelic-configuration-request
- name: ConfigurationsRequestPrometheusConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-prometheus-configuration-request
- name: ConfigurationsRequestSemgrepConfigurationRequest
  property_count: 1
  slug: cortex-idp-configurations-request-semgrep-configuration-request
- name: ConfigurationsResponseActiveDirectoryConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-active-directory-configuration
- name: ConfigurationsResponseArgoCDConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-argo-cdconfiguration
- name: ConfigurationsResponseBambooHRConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-bamboo-hrconfiguration-response
- name: ConfigurationsResponseBuildkiteConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-buildkite-configuration-response
- name: ConfigurationsResponseCheckmarxSastConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-checkmarx-sast-configuration-response
- name: ConfigurationsResponseClickupConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-clickup-configuration-response
- name: ConfigurationsResponseCodecovConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-codecov-configuration-response
- name: ConfigurationsResponseDynatraceConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-dynatrace-configuration-response
- name: ConfigurationsResponseFirehydrantConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-firehydrant-configuration
- name: ConfigurationsResponseIncidentIoConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-incident-io-configuration
- name: ConfigurationsResponseInstanaConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-instana-configuration-response
- name: ConfigurationsResponseLightstepConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-lightstep-configuration-response
- name: ConfigurationsResponseMendSastConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-mend-sast-configuration
- name: ConfigurationsResponseMendScaConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-mend-sca-configuration-response
- name: ConfigurationsResponseOktaConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-okta-configuration-response
- name: ConfigurationsResponseOpsgenieConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-opsgenie-configuration
- name: ConfigurationsResponsePagerdutyConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-pagerduty-configuration
- name: ConfigurationsResponseRollbarConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-rollbar-configuration
- name: ConfigurationsResponseRootlyConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-rootly-configuration
- name: ConfigurationsResponseSentryConfiguration
  property_count: 1
  slug: cortex-idp-configurations-response-sentry-configuration
- name: ConfigurationsResponseServiceNowConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-service-now-configuration-response
- name: ConfigurationsResponseSignalFxConfigurationResponse
  property_count: 1
  slug: cortex-idp-configurations-response-signal-fx-configuration-response
- name: CoralogixConfigurationRequest
  property_count: 4
  slug: cortex-idp-coralogix-configuration-request
- name: CoralogixConfiguration
  property_count: 4
  slug: cortex-idp-coralogix-configuration
- name: CoralogixUpdateConfigurationRequest
  property_count: 4
  slug: cortex-idp-coralogix-update-configuration-request
- name: CreateApiRequest
  property_count: 4
  slug: cortex-idp-create-api-request
- name: CreateApiResponse
  property_count: 5
  slug: cortex-idp-create-api-response
- name: CreateCatalogDefinitionRequest
  property_count: 5
  slug: cortex-idp-create-catalog-definition-request
- name: CreateCustomDataRequest
  property_count: 2
  slug: cortex-idp-create-custom-data-request
- name: CreateCustomMetricDefinitionRequest
  property_count: 6
  slug: cortex-idp-create-custom-metric-definition-request
- name: CustomData
  property_count: 6
  slug: cortex-idp-custom-data
- name: CustomDeployListPaginatedResponse
  property_count: 4
  slug: cortex-idp-custom-deploy-list-paginated-response
- name: CustomDeploy
  property_count: 12
  slug: cortex-idp-custom-deploy
- name: CustomEventListResponse
  property_count: 4
  slug: cortex-idp-custom-event-list-response
- name: CustomEventResponse
  property_count: 7
  slug: cortex-idp-custom-event-response
- name: CustomMetricDataResponse
  property_count: 4
  slug: cortex-idp-custom-metric-data-response
- name: CustomMetricDefinition
  property_count: 8
  slug: cortex-idp-custom-metric-definition
- name: DataCreateRequest
  property_count: 3
  slug: cortex-idp-data-create-request
- name: DatadogConfigurationRequest
  property_count: 7
  slug: cortex-idp-datadog-configuration-request
- name: DatadogConfiguration
  property_count: 7
  slug: cortex-idp-datadog-configuration
- name: DatadogUpdateConfigurationRequest
  property_count: 7
  slug: cortex-idp-datadog-update-configuration-request
- name: DecryptedPersonalAccessToken
  property_count: 4
  slug: cortex-idp-decrypted-personal-access-token
- name: DependencyCreateRequest
  property_count: 2
  slug: cortex-idp-dependency-create-request
- name: DependencyResponse
  property_count: 8
  slug: cortex-idp-dependency-response
- name: DependencyUpdateRequest
  property_count: 2
  slug: cortex-idp-dependency-update-request
- name: DeployEnvironmentsResponse
  property_count: 1
  slug: cortex-idp-deploy-environments-response
- name: DeploysResponse
  property_count: 1
  slug: cortex-idp-deploys-response
- name: DetailsResponse
  property_count: 17
  slug: cortex-idp-details-response
- name: DiscoveryAuditReportResponse
  property_count: 4
  slug: cortex-idp-discovery-audit-report-response
- name: DynatraceConfigurationRequest
  property_count: 2
  slug: cortex-idp-dynatrace-configuration-request
- name: DynatraceConfigurationResponse
  property_count: 2
  slug: cortex-idp-dynatrace-configuration-response
- name: EntityCIDListResponse
  property_count: 4
  slug: cortex-idp-entity-cidlist-response
- name: EntityDestinationsResponse
  property_count: 1
  slug: cortex-idp-entity-destinations-response
- name: EntityRelationshipTypeResponse
  property_count: 19
  slug: cortex-idp-entity-relationship-type-response
- name: EntityVerification
  property_count: 6
  slug: cortex-idp-entity-verification
- name: FirehydrantConfigurationRequest
  property_count: 1
  slug: cortex-idp-firehydrant-configuration-request
- name: FirehydrantConfiguration
  property_count: 1
  slug: cortex-idp-firehydrant-configuration
- name: GitOpsLogPaginatedResponse
  property_count: 4
  slug: cortex-idp-git-ops-log-paginated-response
- name: GithubAppRequest
  property_count: 8
  slug: cortex-idp-github-app-request
- name: APP
  property_count: 6
  slug: cortex-idp-github-configuration-response-app
- name: GithubConfigurationResponse
  property_count: 4
  slug: cortex-idp-github-configuration-response
- name: GitlabConfigurationRequest
  property_count: 6
  slug: cortex-idp-gitlab-configuration-request
- name: GitlabConfiguration
  property_count: 6
  slug: cortex-idp-gitlab-configuration
- name: GitlabUpdateConfigurationRequest
  property_count: 6
  slug: cortex-idp-gitlab-update-configuration-request
- name: GroupMembershipsRequest
  property_count: 1
  slug: cortex-idp-group-memberships-request
- name: GroupMembershipsResponse
  property_count: 4
  slug: cortex-idp-group-memberships-response
- name: HarnessConfigurationRequest
  property_count: 5
  slug: cortex-idp-harness-configuration-request
- name: HarnessConfiguration
  property_count: 5
  slug: cortex-idp-harness-configuration
- name: HarnessUpdateConfigurationRequest
  property_count: 5
  slug: cortex-idp-harness-update-configuration-request
- name: IncidentIoConfigurationRequest
  property_count: 3
  slug: cortex-idp-incident-io-configuration-request
- name: IncidentIoConfiguration
  property_count: 3
  slug: cortex-idp-incident-io-configuration
- name: InitiativeListResponse
  property_count: 4
  slug: cortex-idp-initiative-list-response
- name: InitiativeRequest
  property_count: 9
  slug: cortex-idp-initiative-request
- name: Initiative
  property_count: 13
  slug: cortex-idp-initiative
- name: InstanaConfigurationRequest
  property_count: 2
  slug: cortex-idp-instana-configuration-request
- name: InstanaConfigurationResponse
  property_count: 2
  slug: cortex-idp-instana-configuration-response
- name: IntegrationStatusesResponse
  property_count: 1
  slug: cortex-idp-integration-statuses-response
- name: JenkinsConfigurationRequest
  property_count: 5
  slug: cortex-idp-jenkins-configuration-request
- name: JenkinsConfiguration
  property_count: 5
  slug: cortex-idp-jenkins-configuration
- name: JiraCloudBasicRequest
  property_count: 7
  slug: cortex-idp-jira-cloud-basic-request
- name: JiraCloudScopedRequest
  property_count: 8
  slug: cortex-idp-jira-cloud-scoped-request
- name: JiraCloudScopedUpdateRequest
  property_count: 8
  slug: cortex-idp-jira-cloud-scoped-update-request
- name: JiraConfigurationResponse
  property_count: 10
  slug: cortex-idp-jira-configuration-response
- name: JiraOnPremBasicRequest
  property_count: 7
  slug: cortex-idp-jira-on-prem-basic-request
- name: JsonNode
  property_count: 0
  slug: cortex-idp-json-node
- name: K8sCatalogResponse
  property_count: 4
  slug: cortex-idp-k8s-catalog-response
- name: LaunchDarklyConfigurationRequest
  property_count: 4
  slug: cortex-idp-launch-darkly-configuration-request
- name: LaunchDarklyConfiguration
  property_count: 4
  slug: cortex-idp-launch-darkly-configuration
- name: LaunchDarklyUpdateConfigurationRequest
  property_count: 4
  slug: cortex-idp-launch-darkly-update-configuration-request
- name: LightstepConfigurationRequest
  property_count: 3
  slug: cortex-idp-lightstep-configuration-request
- name: LightstepConfigurationResponse
  property_count: 3
  slug: cortex-idp-lightstep-configuration-response
- name: ListApiKeyResponse
  property_count: 4
  slug: cortex-idp-list-api-key-response
- name: ListCatalogEntities
  property_count: 4
  slug: cortex-idp-list-catalog-entities
- name: ListCustomMetricDefinitions
  property_count: 4
  slug: cortex-idp-list-custom-metric-definitions
- name: ListEntityVerifications
  property_count: 4
  slug: cortex-idp-list-entity-verifications
- name: ListRelationships
  property_count: 4
  slug: cortex-idp-list-relationships
- name: MendSastConfigurationRequest
  property_count: 1
  slug: cortex-idp-mend-sast-configuration-request
- name: MendSastConfiguration
  property_count: 1
  slug: cortex-idp-mend-sast-configuration
- name: MendScaConfigurationRequest
  property_count: 5
  slug: cortex-idp-mend-sca-configuration-request
- name: MendScaConfigurationResponse
  property_count: 5
  slug: cortex-idp-mend-sca-configuration-response
- name: MetricDefinitionsResponse
  property_count: 2
  slug: cortex-idp-metric-definitions-response
- name: MultipleConfigurationsResponseAnthropicConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-anthropic-configuration
- name: MultipleConfigurationsResponseApiiroConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-apiiro-configuration
- name: MultipleConfigurationsResponseArgoCDConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-argo-cdconfiguration
- name: MultipleConfigurationsResponseAzureDevopsConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-azure-devops-configuration
- name: MultipleConfigurationsResponseAzureResourcesConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-azure-resources-configuration
- name: MultipleConfigurationsResponseBitbucketConfigurationResponse
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-bitbucket-configuration-response
- name: MultipleConfigurationsResponseCircleCiConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-circle-ci-configuration
- name: MultipleConfigurationsResponseCoralogixConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-coralogix-configuration
- name: MultipleConfigurationsResponseDatadogConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-datadog-configuration
- name: MultipleConfigurationsResponseGitlabConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-gitlab-configuration
- name: MultipleConfigurationsResponseHarnessConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-harness-configuration
- name: MultipleConfigurationsResponseIncidentIoConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-incident-io-configuration
- name: MultipleConfigurationsResponseJenkinsConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-jenkins-configuration
- name: MultipleConfigurationsResponseLaunchDarklyConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-launch-darkly-configuration
- name: MultipleConfigurationsResponseNewrelicConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-newrelic-configuration
- name: MultipleConfigurationsResponsePrometheusConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-prometheus-configuration
- name: MultipleConfigurationsResponseSemgrepConfiguration
  property_count: 2
  slug: cortex-idp-multiple-configurations-response-semgrep-configuration
- name: MultipleIntegrationConfigValidation
  property_count: 1
  slug: cortex-idp-multiple-integration-config-validation
- name: NewrelicConfigurationRequest
  property_count: 5
  slug: cortex-idp-newrelic-configuration-request
- name: NewrelicConfiguration
  property_count: 5
  slug: cortex-idp-newrelic-configuration
- name: NewrelicUpdateConfigurationRequest
  property_count: 5
  slug: cortex-idp-newrelic-update-configuration-request
- name: OktaConfigurationRequest
  property_count: 3
  slug: cortex-idp-okta-configuration-request
- name: OktaConfigurationResponse
  property_count: 3
  slug: cortex-idp-okta-configuration-response
- name: OpenAPISpecification
  property_count: 1
  slug: cortex-idp-open-apispecification
- name: OpsgenieConfigurationRequest
  property_count: 3
  slug: cortex-idp-opsgenie-configuration-request
- name: OpsgenieConfiguration
  property_count: 3
  slug: cortex-idp-opsgenie-configuration
- name: PagerdutyConfigurationRequest
  property_count: 2
  slug: cortex-idp-pagerduty-configuration-request
- name: PagerdutyConfiguration
  property_count: 2
  slug: cortex-idp-pagerduty-configuration
- name: PaginatedRuleExemptionsResponse
  property_count: 4
  slug: cortex-idp-paginated-rule-exemptions-response
- name: PaginatedScorecardsResponse
  property_count: 4
  slug: cortex-idp-paginated-scorecards-response
- name: PointInTimeResponse
  property_count: 2
  slug: cortex-idp-point-in-time-response
- name: PrometheusConfigurationRequest
  property_count: 6
  slug: cortex-idp-prometheus-configuration-request
- name: PrometheusConfiguration
  property_count: 6
  slug: cortex-idp-prometheus-configuration
- name: PrometheusUpdateConfigurationRequest
  property_count: 6
  slug: cortex-idp-prometheus-update-configuration-request
- name: RevokeRuleExemptionRequest
  property_count: 2
  slug: cortex-idp-revoke-rule-exemption-request
- name: RollbarConfigurationRequest
  property_count: 2
  slug: cortex-idp-rollbar-configuration-request
- name: RollbarConfiguration
  property_count: 2
  slug: cortex-idp-rollbar-configuration
- name: RootlyConfigurationRequest
  property_count: 3
  slug: cortex-idp-rootly-configuration-request
- name: RootlyConfiguration
  property_count: 3
  slug: cortex-idp-rootly-configuration
- name: RootlyUpdateConfigurationRequest
  property_count: 3
  slug: cortex-idp-rootly-update-configuration-request
- name: RuleExemptionDefinition
  property_count: 5
  slug: cortex-idp-rule-exemption-definition
- name: RuleExemptionRequest
  property_count: 3
  slug: cortex-idp-rule-exemption-request
- name: SaveCustomEventRequest
  property_count: 6
  slug: cortex-idp-save-custom-event-request
- name: SaveDeployRequest
  property_count: 8
  slug: cortex-idp-save-deploy-request
- name: ScorecardServiceScore
  property_count: 5
  slug: cortex-idp-scorecard-service-score
- name: SemgrepConfigurationRequest
  property_count: 5
  slug: cortex-idp-semgrep-configuration-request
- name: SemgrepConfiguration
  property_count: 5
  slug: cortex-idp-semgrep-configuration
- name: SemgrepUpdateConfigurationRequest
  property_count: 5
  slug: cortex-idp-semgrep-update-configuration-request
- name: SentryConfigurationRequest
  property_count: 3
  slug: cortex-idp-sentry-configuration-request
- name: SentryConfiguration
  property_count: 3
  slug: cortex-idp-sentry-configuration
- name: ServiceNowConfigurationRequest
  property_count: 3
  slug: cortex-idp-service-now-configuration-request
- name: ServiceNowConfigurationResponse
  property_count: 3
  slug: cortex-idp-service-now-configuration-response
- name: SingleAwsConfigurationRequest
  property_count: 2
  slug: cortex-idp-single-aws-configuration-request
- name: SingleAwsConfigurationResponse
  property_count: 3
  slug: cortex-idp-single-aws-configuration-response
- name: TraceEventsRequest
  property_count: 10
  slug: cortex-idp-trace-events-request
- name: TraceEventsResponse
  property_count: 2
  slug: cortex-idp-trace-events-response
- name: UpdateApiRequest
  property_count: 2
  slug: cortex-idp-update-api-request
- name: UpdateCatalogDefinitionRequest
  property_count: 4
  slug: cortex-idp-update-catalog-definition-request
- name: UpdateConfiguredAzureResourcesTypesRequest
  property_count: 1
  slug: cortex-idp-update-configured-azure-resources-types-request
- name: UpdateCustomMetricDefinitionRequest
  property_count: 5
  slug: cortex-idp-update-custom-metric-definition-request
- name: UpdateEntityRelationshipDestinations
  property_count: 1
  slug: cortex-idp-update-entity-relationship-destinations
- name: UpdateEntityRelationshipSources
  property_count: 1
  slug: cortex-idp-update-entity-relationship-sources
- name: UpdateEntityRelationships
  property_count: 1
  slug: cortex-idp-update-entity-relationships
- name: UserLabelListResponse
  property_count: 4
  slug: cortex-idp-user-label-list-response
- name: UserLabel
  property_count: 4
  slug: cortex-idp-user-label
- name: VerifyEntityRequest
  property_count: 2
  slug: cortex-idp-verify-entity-request
jsonld:
- class_count: 120
  name: Cortex Idp Context
  property_count: 191
  slug: cortex-idp-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cortex.io over HTTP.
  name: Cortex MCP Server
  slug: cortex-idp
modified: '2026-10-06'
name: Cortex
nav: Providers
network: true
overview: 'Cortex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including Custom Data API, Deploys API, Initiatives API, and 94 more. Tagged areas include Software Catalog, Internal Developer Portal, Service Catalog, Developer Experience, and Scorecards.


  The Cortex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cortex''s developer surface includes changelog, getting-started guide, engineering blog, authentication, documentation, API reference, pricing, and 31 more developer resources.'
plans:
- name: Cortex Plans Pricing
  plan_count: 3
  slug: cortex-idp-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Cortex Rate Limits
  slug: cortex-idp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Cortex API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: cortex-idp-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.47
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 54.1
    discoverability: 76.7
    operational_transparency: 38.1
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 94
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cortex-idp/cortex-idp-2026-07-25T210650.png
security:
- kind: authentication
  name: Cortex Authentication
  slug: cortex-idp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cortex Domain Security
  slug: cortex-idp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: cortex-idp-create-or-update-entity
  slug: cortex-idp-create-or-update-entity
  url: https://artifacts.apis.io/cortex-idp/skills/cortex-idp-create-or-update-entity.md
- name: cortex-idp-manage-custom-event
  slug: cortex-idp-manage-custom-event
  url: https://artifacts.apis.io/cortex-idp/skills/cortex-idp-manage-custom-event.md
- name: cortex-idp-manage-entity-relationships
  slug: cortex-idp-manage-entity-relationships
  url: https://artifacts.apis.io/cortex-idp/skills/cortex-idp-manage-entity-relationships.md
- name: cortex-idp-upload-java-package
  slug: cortex-idp-upload-java-package
  url: https://artifacts.apis.io/cortex-idp/skills/cortex-idp-upload-java-package.md
slug: cortex-idp
tags:
- Software Catalog
- Internal Developer Portal
- Service Catalog
- Developer Experience
- Scorecards
- Platform Engineering
- Developer Portal
- Developer Tools
- Engineering
- Platform
- Artificial Intelligence
- Developer Productivity
website: https://www.cortex.io
---
