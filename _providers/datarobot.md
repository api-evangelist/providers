---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: templated
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 824
  human_in_the_loop: 31
  name: DataRobot Agentic Access
  operation_count: 1761
  slug: datarobot-agentic-access
  summary_line: 1761 operations · 824 acting · 31 human-in-the-loop
api_count: 1
apis:
- description: DataRobot's public REST API (v2) for projects, modeling, predictions, deployments, MLOps monitoring, governance, and agentic workflows. Personal API keys are sent as bearer tokens against regional bas
  name: DataRobot REST API v2
  slug: datarobot-rest-api-v2
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The DataRobot API API from DataRobot — 2 operation(s) for datarobot api.
  name: DataRobot DataRobot API
  slug: datarobot-datarobot-api-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Datarobot Oss API from DataRobot — 2 operation(s) for datarobot oss.
  name: DataRobot Datarobot Oss API
  slug: datarobot-datarobot-oss-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Homebrew API from DataRobot — 1 operation(s) for homebrew.
  name: DataRobot Homebrew API
  slug: datarobot-homebrew-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Info API from DataRobot — 1 operation(s) for info.
  name: DataRobot Info API
  slug: datarobot-info-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Install API from DataRobot — 2 operation(s) for install.
  name: DataRobot Install API
  slug: datarobot-install-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Mcp API from DataRobot — 1 operation(s) for mcp.
  name: DataRobot MCP API
  slug: datarobot-mcp-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Memory API from DataRobot — 1 operation(s) for memory.
  name: DataRobot Memory API
  slug: datarobot-memory-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Oauth2 API from DataRobot — 2 operation(s) for oauth2.
  name: DataRobot Oauth2 API
  slug: datarobot-oauth2-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Projects API from DataRobot — 1 operation(s) for projects.
  name: DataRobot Projects API
  slug: datarobot-projects-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Registereddeployments API from DataRobot — 2 operation(s) for registereddeployments.
  name: DataRobot Registereddeployments API
  slug: datarobot-registereddeployments-api
- baseURL: https://app.datarobot.com/api/v2
  baseurl_source: declared
  description: The Uv API from DataRobot — 1 operation(s) for uv.
  name: DataRobot Uv API
  slug: datarobot-uv-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to discover agents registered within the platform and manage agent cards.
  name: DataRobot Agent Cards API
  slug: datarobot-agent-cards-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Endpoints for managing agentic memory spaces, sessions, and events.
  name: DataRobot Agentic Memory API
  slug: datarobot-agentic-memory-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage agents.
  name: DataRobot Agents API
  slug: datarobot-agents-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage AI robustness tests.
  name: DataRobot AI Robustness Tests API
  slug: datarobot-ai-robustness-tests-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use analytics endpoints to retrieve and audit and event logs.
  name: DataRobot Analytics API
  slug: datarobot-analytics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage application templates.
  name: DataRobot Application Templates API
  slug: datarobot-application-templates-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page describes the endpoints for enacting workflow requirements to ensure quality and comply with regulatory obligations. When you create a new or change an existing deployment, if the approval w
  name: DataRobot Approval Workflows API
  slug: datarobot-approval-workflows-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage artifact definitions and container specifications.
  name: DataRobot Artifacts API
  slug: datarobot-artifacts-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to generate predictions for a project.
  name: DataRobot Batch Predictions API
  slug: datarobot-batch-predictions-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines DataRobot's endpoints for blueprints, a graphical representation of the many steps involved in transforming input predictors and targets into a model.
  name: DataRobot Blueprints API
  slug: datarobot-blueprints-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: DataRobot automates many critical compliance tasks associated with developing a model and, by doing so, decreases the time-to-deployment in highly regulated industries. You can generate, for each mode
  name: DataRobot Compliance Documentation API
  slug: datarobot-compliance-documentation-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage user credentials.
  name: DataRobot Credentials API
  slug: datarobot-credentials-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom applications.
  name: DataRobot Custom Applications API
  slug: datarobot-custom-applications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to manage custom jobs. Use custom jobs to implement automation (for example, custom tests) for your models and deployments. Each job serves as an automated workload, '
  name: DataRobot Custom Jobs API
  slug: datarobot-custom-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Assemble, test and deploy your own custom model with a custom environment.
  name: DataRobot Custom Models API
  slug: datarobot-custom-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom scoring metrics.
  name: DataRobot Custom Scoring Metrics API
  slug: datarobot-custom-scoring-metrics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines how to integrate with a variety of enterprise databases, using a 'self-service' JDBC platform.
  name: DataRobot Data Connectivity API
  slug: datarobot-data-connectivity-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage data exports and tracing.
  name: DataRobot Data Exports And Tracing API
  slug: datarobot-data-exports-and-tracing-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Read below to learn about DataRobot''s endpoints for managing data, including topics such as the Data Registry, datasets, feature lists, and blueprints. Reference the Glossary and UI documentation for '
  name: DataRobot Data Registry API
  slug: datarobot-data-registry-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines the operations and endpoints for data wrangling (preparation).
  name: DataRobot Data Wrangling API
  slug: datarobot-data-wrangling-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage DataRobot models.
  name: DataRobot Datarobot Models API
  slug: datarobot-datarobot-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The endpoints below outline how to create and manage data source definitions.
  name: DataRobot Dataset Definition API
  slug: datarobot-dataset-definition-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment configuration. Configure capabilities of your current deployment based on the data provided, for example, training data, prediction data, or actu
  name: DataRobot Deployment Configuration API
  slug: datarobot-deployment-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployments.
  name: DataRobot Deployment Management API
  slug: datarobot-deployment-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment model replacement.
  name: DataRobot Deployment Model Replacement API
  slug: datarobot-deployment-model-replacement-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment runtime parameters for deployed custom models.
  name: DataRobot Deployment Runtime Parameters API
  slug: datarobot-deployment-runtime-parameters-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage entitlements.
  name: DataRobot Entitlements API
  slug: datarobot-entitlements-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure tags for your entities (e.g., use cases).
  name: DataRobot Entity Tags API
  slug: datarobot-entity-tags-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage features.
  name: DataRobot Features API
  slug: datarobot-features-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage guardrails. Model guardrails are a set of rules or machine learning models that ensure the output of a language model is safe, accurate, and ethical.
  name: DataRobot Guardrails API
  slug: datarobot-guardrails-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The Health API from DataRobot, for health.
  name: DataRobot Health API
  slug: datarobot-health-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage cluster licenses.
  name: DataRobot Infrastructure API
  slug: datarobot-infrastructure-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to generate and interpret insights for specific models.
  name: DataRobot Insights API
  slug: datarobot-insights-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines the endpoints that create and manage DataRobot model evaluation jobs.
  name: DataRobot Jobs API
  slug: datarobot-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage LLM generation.
  name: DataRobot LLM Generation API
  slug: datarobot-llm-generation-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage meta memory spaces, which represent Memory Spaces for role-based access control (RBAC) purposes.
  name: DataRobot Meta Memory Space API
  slug: datarobot-meta-memory-space-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage challenger models.
  name: DataRobot Mitigation Challenger Models API
  slug: datarobot-mitigation-challenger-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage humility.
  name: DataRobot Mitigation Humility API
  slug: datarobot-mitigation-humility-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage retraining. To maintain model performance after deployment without extensive manual work, DataRobot provides an automatic retraining capability for deployme
  name: DataRobot Mitigation Retraining API
  slug: datarobot-mitigation-retraining-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to for model management.
  name: DataRobot Model Management API
  slug: datarobot-model-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to create and manage DataRobot models.
  name: DataRobot Models API
  slug: datarobot-models-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage monitoring jobs. To integrate more closely with external data sources, monitoring job definitions allow DataRobot to monitor deployments running and storing
  name: DataRobot Monitoring Jobs API
  slug: datarobot-monitoring-jobs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Read below to learn about DataRobot's endpoints for no-code applications. Reference the AI App Builder documentation for more information.
  name: DataRobot No Code Applications API
  slug: datarobot-no-code-applications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Endpoints for notebooks which offer an in-browser editor to create and execute code for data science analysis and modeling.
  name: DataRobot Notebooks API
  slug: datarobot-notebooks-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page outlines how to manage notifications received by users.
  name: DataRobot Notifications API
  slug: datarobot-notifications-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: OAuth Providers Service API enables management of external OAuth providers allowing DataRobot users to connect their workflows with external provider resources.
  name: DataRobot OAuth Providers API
  slug: datarobot-oauth-providers-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage accuracy. Accuracy allows you to analyze the performance of model deployments over time using standard statistical measures and exportable visualizations. U
  name: DataRobot Observability Accuracy API
  slug: datarobot-observability-accuracy-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage batch monitoring. You can view monitoring statistics organized by batch, instead of by time, with batch-enabled deployments. To do this, you can create batc
  name: DataRobot Observability Batch Monitoring API
  slug: datarobot-observability-batch-monitoring-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to manage Bias and Fairness. Bias and Fairness testing provides methods to calculate fairness for a binary classification model and attempt to identify any biases in '
  name: DataRobot Observability Bias Fairness API
  slug: datarobot-observability-bias-fairness-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage deployment configuration. Configure capabilities of your current deployment based on the data provided, for example, training data, prediction data, or actu
  name: DataRobot Observability Configuration API
  slug: datarobot-observability-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage custom metrics. Use the data you collect from data exploration (or data calculated through other custom metrics) to compute and monitor custom business or p
  name: DataRobot Observability Custom Metrics API
  slug: datarobot-observability-custom-metrics-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage data exploration. Use the data you collect from data exploration tab (or data calculated through other custom metrics) to compute and monitor custom busines
  name: DataRobot Observability Data Exploration API
  slug: datarobot-observability-data-exploration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage drift. When deploying a model, there is a chance that the dataset used for training and validation differs from the prediction data. DataRobot monitors both
  name: DataRobot Observability Drift API
  slug: datarobot-observability-drift-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage service health. Service health tracks metrics about a deployment's ability to respond to prediction requests quickly and reliably. This helps identify bottl
  name: DataRobot Observability Service Health API
  slug: datarobot-observability-service-health-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Administrative control plane for permanent deletion jobs.
  name: DataRobot Permadelete API
  slug: datarobot-permadelete-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-dispatches API from DataRobot, for pipeline-dispatches.
  name: DataRobot Pipeline Dispatches API
  slug: datarobot-pipeline-dispatches-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-execution-images API from DataRobot, for pipeline-execution-images.
  name: DataRobot Pipeline Execution Images API
  slug: datarobot-pipeline-execution-images-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-inputs API from DataRobot, for pipeline-inputs.
  name: DataRobot Pipeline Inputs API
  slug: datarobot-pipeline-inputs-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-schedules API from DataRobot, for pipeline-schedules.
  name: DataRobot Pipeline Schedules API
  slug: datarobot-pipeline-schedules-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-schedules-internal API from DataRobot, for pipeline-schedules-internal.
  name: DataRobot Pipeline Schedules Internal API
  slug: datarobot-pipeline-schedules-internal-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The pipeline-task-execution-internal API from DataRobot, for pipeline-task-execution-internal.
  name: DataRobot Pipeline Task Execution Internal API
  slug: datarobot-pipeline-task-execution-internal-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The Pipelines API from DataRobot, for pipelines.
  name: DataRobot Pipelines API
  slug: datarobot-pipelines-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage predictions information.
  name: DataRobot Predictions Info API
  slug: datarobot-predictions-info-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage prompts.
  name: DataRobot Prompting API
  slug: datarobot-prompting-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage resource quotas. Quotas provide limits on resource consumption for deployments, models, and other DataRobot resources to ensure fair usage and prevent resou
  name: DataRobot Quotas API
  slug: datarobot-quotas-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage seat licenses using the endpoints described below.
  name: DataRobot Seat Licenses API
  slug: datarobot-seat-licenses-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: 'Use the endpoints described below to configure and manage Secure Configuration objects. This abstraction allows system and organization administrations to securely store and manage credentials. Users '
  name: DataRobot Secure Config API
  slug: datarobot-secure-config-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure single sign-on for your organization.
  name: DataRobot SSO Configuration API
  slug: datarobot-sso-configuration-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage tracking agent. When you enable the monitoring agent feature, you have access to the agent installation and MLOps components, all packaged within a single t
  name: DataRobot Tracking Agent API
  slug: datarobot-tracking-agent-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The endpoints below outline how to create and manage Workbench Use Cases. They are not associated with the Value Tracker, which was formerly called Use Cases.
  name: DataRobot Use Cases API
  slug: datarobot-use-cases-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: This page describes the endpoints for handling users, groups, and organizations.
  name: DataRobot User Management API
  slug: datarobot-user-management-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to configure and manage encrypted credentials.
  name: DataRobot Utilities API
  slug: datarobot-utilities-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Use the endpoints described below to manage Value Trackers, as well as add comments and host discussions.
  name: DataRobot Value Tracker API
  slug: datarobot-value-tracker-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: The following endpoints outline how to manage vector databases.
  name: DataRobot Vector Databases API
  slug: datarobot-vector-databases-api
- baseURL: https://app.datarobot.com/
  baseurl_source: declared
  description: Manage AI workload deployments and their lifecycle.
  name: DataRobot Workloads API
  slug: datarobot-workloads-api
artifact_total: 281
common:
- group: agent
  href: https://artifacts.apis.io/datarobot/agentic-access/datarobot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datarobot-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datarobot/conventions/datarobot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/datarobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/datarobot/errors/datarobot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datarobot-problem-types.yml
- group: build
  href: https://artifacts.apis.io/datarobot/integrations/datarobot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datarobot-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datarobot.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/datarobot/rules/datarobot-rules.yml
  title: ''
  type: Spectral
  url: rules/datarobot-rules.yml
- group: design
  href: https://artifacts.apis.io/datarobot/json-ld/datarobot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datarobot-context.jsonld
- group: design
  href: https://artifacts.apis.io/datarobot/vocabulary/datarobot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datarobot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datarobot/data-model/datarobot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datarobot-data-model.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datarobot-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/mcp/datarobot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/datarobot-mcp.yml
- group: other
  href: https://artifacts.apis.io/datarobot/hosts/datarobot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datarobot-hosts.yml
- group: other
  href: https://artifacts.apis.io/datarobot/vendors/datarobot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datarobot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.datarobot.com/newsroom/
- group: company
  title: ''
  type: Website
  url: https://datarobot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.datarobot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datarobot.com/en/docs/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datarobot.com/en/docs/api/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datarobot.com/en/docs/api/dev-learning/api-quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://community.datarobot.com
- group: company
  title: ''
  type: Blog
  url: https://www.datarobot.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datarobot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datarobot.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datarobot.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datarobot.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datarobot.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.datarobot.com
- group: operate
  href: https://artifacts.apis.io/datarobot/changelog/datarobot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datarobot-changelog.yml
- group: build
  href: https://artifacts.apis.io/datarobot/packages/datarobot-packages.yml
  title: ''
  type: Packages
  url: packages/datarobot-packages.yml
- group: build
  href: https://artifacts.apis.io/datarobot/packages/datarobot-packages.yml
  title: ''
  type: SDKs
  url: packages/datarobot-packages.yml
- group: build
  href: https://artifacts.apis.io/datarobot/cli/datarobot-cli.yml
  title: ''
  type: CLI
  url: cli/datarobot-cli.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/mcp/datarobot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datarobot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datarobot/llms/datarobot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datarobot-llms.txt
- group: agent
  href: https://artifacts.apis.io/datarobot/well-known/datarobot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datarobot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/authentication/datarobot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datarobot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/scopes/datarobot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datarobot-scopes.yml
- group: design
  href: https://artifacts.apis.io/datarobot/conventions/datarobot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datarobot-conventions.yml
- group: design
  href: https://artifacts.apis.io/datarobot/lifecycle/datarobot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datarobot-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.datarobot.com/en/docs/api/reference/changelogs/index.html
- group: design
  href: https://artifacts.apis.io/datarobot/conformance/datarobot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datarobot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-trust-center.yml
  title: ''
  type: TrustCenterArtifact
  url: security/datarobot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datarobot/security/datarobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datarobot-domain-security.yml
- group: other
  href: https://artifacts.apis.io/datarobot/ai-catalog/datarobot-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/datarobot-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/datarobot/terms/datarobot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datarobot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datarobot/privacy/datarobot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datarobot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datarobot/compliance/datarobot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datarobot-compliance.yml
- group: other
  href: https://artifacts.apis.io/datarobot/eligibility/datarobot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datarobot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datarobot/ai-preferences/datarobot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datarobot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datarobot/data-license/datarobot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datarobot-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Docs page lists an OpenAPI specification link but the file returns 404, providing no machine‑readable contract.
  evidence:
  - status: 404
    url: https://docs.datarobot.com/en/docs/api/public-api/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: DataRobot is an enterprise AI platform for building, deploying, governing, and monitoring predictive and generative AI models and agentic workflows. It exposes a public REST API (v2), first-party Python and R clients, a `dr` command-line tool, and an MCP surface (Global MCP plus deployable standalone servers) that lets agentic coding environments call DataRobot tools and resources. Developers authenticate with personal API keys (bearer tokens) against regional endpoints (US/EU/JP), while OAuth 2.0 / OIDC via app.datarobot.com backs agent and integration auth. The platform covers AutoML, MLOps deployment and monitoring, model governance and compliance documentation, and code-first GenAI/agent development. Surfaced as a portfolio company of Norwest Venture Partners, Sapphire Ventures, and Techstars, and enriched by the API Evangelist pipeline.
image: https://www.datarobot.com/wp-content/uploads/2021/09/DataRobot-Logo.png
json_schemas:
- name: ActivityEventDescriptionsListResponse
  property_count: 5
  slug: datarobot-activity-event-descriptions-list-response
- name: AgentCardListResponse
  property_count: 5
  slug: datarobot-agent-card-list-response
- name: AgentChatCompletionRequest
  property_count: 4
  slug: datarobot-agent-chat-completion-request
- name: AgentChatCompletionResponse
  property_count: 3
  slug: datarobot-agent-chat-completion-response
- name: ApplicationTemplateCloneResponse
  property_count: 2
  slug: datarobot-application-template-clone-response
- name: ApplicationTemplateCreate
  property_count: 7
  slug: datarobot-application-template-create
- name: ApplicationTemplateListResponse
  property_count: 5
  slug: datarobot-application-template-list-response
- name: ApplicationTemplateMediaUpload
  property_count: 1
  slug: datarobot-application-template-media-upload
- name: ApplicationTemplateRepositoryUrlResponse
  property_count: 1
  slug: datarobot-application-template-repository-url-response
- name: ApplicationTemplateUpdate
  property_count: 6
  slug: datarobot-application-template-update
- name: ApplyEntitlementSetLeaseRequest
  property_count: 4
  slug: datarobot-apply-entitlement-set-lease-request
- name: ApprovalPolicyMatchResponse
  property_count: 5
  slug: datarobot-approval-policy-match-response
- name: ArtifactFormatted
  property_count: 13
  slug: datarobot-artifact-formatted
- name: ArtifactRepositoryFormatted
  property_count: 10
  slug: datarobot-artifact-repository-formatted
- name: ArtifactRepositoryListResponse
  property_count: 5
  slug: datarobot-artifact-repository-list-response
- name: AuditLogsRetrieveOneResponse
  property_count: 9
  slug: datarobot-audit-logs-retrieve-one-response
- name: AuditLogsRetrieveResponse
  property_count: 5
  slug: datarobot-audit-logs-retrieve-response
- name: AutomatedDocCreate
  property_count: 6
  slug: datarobot-automated-doc-create
- name: AutomatedDocListResponse
  property_count: 5
  slug: datarobot-automated-doc-list-response
- name: BatchPredictionJobCreate
  property_count: 31
  slug: datarobot-batch-prediction-job-create
- name: BatchPredictionJobDefinitionsCreate
  property_count: 34
  slug: datarobot-batch-prediction-job-definitions-create
- name: BatchPredictionJobDefinitionsUpdate
  property_count: 34
  slug: datarobot-batch-prediction-job-definitions-update
- name: BlenderRetrieveResponse
  property_count: 49
  slug: datarobot-blender-retrieve-response
- name: BlueprintResponse
  property_count: 12
  slug: datarobot-blueprint-response
- name: CalendarRecord
  property_count: 12
  slug: datarobot-calendar-record
- name: CatalogExtendedDetailsResponse
  property_count: 25
  slug: datarobot-catalog-extended-details-response
- name: ChangeRequestCreate
  property_count: 0
  slug: datarobot-change-request-create
- name: ChangeRequestResponse
  property_count: 19
  slug: datarobot-change-request-response
- name: ChangeRequestUpdate
  property_count: 3
  slug: datarobot-change-request-update
- name: ChunkDefinitionCreate
  property_count: 0
  slug: datarobot-chunk-definition-create
- name: ChunkDefinitionPaginatedResponse
  property_count: 5
  slug: datarobot-chunk-definition-paginated-response
- name: ChunkDefinitionResponse
  property_count: 10
  slug: datarobot-chunk-definition-response
- name: ClusterLicenseRetrieveResponseLicense
  property_count: 13
  slug: datarobot-cluster-license-retrieve-response-license
- name: ClusterLicenseRetrieveResponse
  property_count: 2
  slug: datarobot-cluster-license-retrieve-response
- name: ClusterLicenseUpdate
  property_count: 1
  slug: datarobot-cluster-license-update
- name: ComplianceDocTemplateCreate
  property_count: 4
  slug: datarobot-compliance-doc-template-create
- name: ComplianceDocTemplateUpdate
  property_count: 5
  slug: datarobot-compliance-doc-template-update
- name: ComputeShapInsightsRequest
  property_count: 7
  slug: datarobot-compute-shap-insights-request
- name: CreateCredentialsResponse
  property_count: 7
  slug: datarobot-create-credentials-response
- name: CreateCustomJobFromTemplateGallery
  property_count: 10
  slug: datarobot-create-custom-job-from-template-gallery
- name: CreateCustomJob
  property_count: 10
  slug: datarobot-create-custom-job
- name: CreateDriverRequest
  property_count: 8
  slug: datarobot-create-driver-request
- name: CreateMemorySpaceRequest
  property_count: 5
  slug: datarobot-create-memory-space-request
- name: CreatePredictionFromDataset
  property_count: 12
  slug: datarobot-create-prediction-from-dataset
- name: CreateSessionRequest
  property_count: 5
  slug: datarobot-create-session-request
- name: CreateSidecarModelMetricValidationRequest
  property_count: 12
  slug: datarobot-create-sidecar-model-metric-validation-request
- name: CredentialsBody
  property_count: 0
  slug: datarobot-credentials-body
- name: CredentialsListAssociationsResponse
  property_count: 5
  slug: datarobot-credentials-list-associations-response
- name: CredentialsUpdate
  property_count: 33
  slug: datarobot-credentials-update
- name: CustomApplication
  property_count: 24
  slug: datarobot-custom-application
- name: CustomApplicationSourceVersionCreate
  property_count: 8
  slug: datarobot-custom-application-source-version-create
- name: CustomApplicationSourceVersionUpdate
  property_count: 7
  slug: datarobot-custom-application-source-version-update
- name: CustomJobResponse
  property_count: 13
  slug: datarobot-custom-job-response
- name: CustomJobRunListResponse
  property_count: 5
  slug: datarobot-custom-job-run-list-response
- name: CustomJobRunResponse
  property_count: 12
  slug: datarobot-custom-job-run-response
- name: CustomModelCreate
  property_count: 23
  slug: datarobot-custom-model-create
- name: CustomModelLLMValidationResponse
  property_count: 17
  slug: datarobot-custom-model-llmvalidation-response
- name: CustomModelResponse
  property_count: 37
  slug: datarobot-custom-model-response
- name: CustomModelTestsResponse
  property_count: 20
  slug: datarobot-custom-model-tests-response
- name: CustomModelVersionCreateFromLatest
  property_count: 18
  slug: datarobot-custom-model-version-create-from-latest
- name: CustomModelVersionCreate
  property_count: 17
  slug: datarobot-custom-model-version-create
- name: CustomModelVersionResponse
  property_count: 23
  slug: datarobot-custom-model-version-response
- name: CustomScoringMetricCreate
  property_count: 4
  slug: datarobot-custom-scoring-metric-create
- name: CustomScoringMetricListResponse
  property_count: 5
  slug: datarobot-custom-scoring-metric-list-response
- name: CustomScoringMetricResponse
  property_count: 15
  slug: datarobot-custom-scoring-metric-response
- name: CustomScoringMetricVersionFilesResponse
  property_count: 4
  slug: datarobot-custom-scoring-metric-version-files-response
- name: CustomScoringMetricVersionListResponse
  property_count: 4
  slug: datarobot-custom-scoring-metric-version-list-response
- name: CustomScoringMetricVersionResponse
  property_count: 12
  slug: datarobot-custom-scoring-metric-version-response
- name: CustomTaskVersionCreateFromLatest
  property_count: 9
  slug: datarobot-custom-task-version-create-from-latest
- name: CustomTaskVersionCreate
  property_count: 8
  slug: datarobot-custom-task-version-create
- name: CustomTaskVersionResponse
  property_count: 18
  slug: datarobot-custom-task-version-response
- name: CustomTemplateCreatePayload
  property_count: 10
  slug: datarobot-custom-template-create-payload
- name: CustomTemplateEntity
  property_count: 11
  slug: datarobot-custom-template-entity
- name: CustomTemplateUpdatePayload
  property_count: 10
  slug: datarobot-custom-template-update-payload
- name: DataSliceRetrieveSubsetSizeResponse
  property_count: 7
  slug: datarobot-data-slice-retrieve-subset-size-response
- name: DataSourceRetrieveResponse
  property_count: 8
  slug: datarobot-data-source-retrieve-response
- name: DataStoreCredentialsWithCredentialsTypeSupport
  property_count: 5
  slug: datarobot-data-store-credentials-with-credentials-type-support
- name: DatasetDefPaginatedResponse
  property_count: 5
  slug: datarobot-dataset-def-paginated-response
- name: DatasetDefResponse
  property_count: 6
  slug: datarobot-dataset-def-response
- name: DatasetDefVersionPaginatedResponse
  property_count: 5
  slug: datarobot-dataset-def-version-paginated-response
- name: DatasetDescribePermissionsResponse
  property_count: 23
  slug: datarobot-dataset-describe-permissions-response
- name: Datasource
  property_count: 10
  slug: datarobot-datasource
- name: DatetimeModelDetailsResponse
  property_count: 56
  slug: datarobot-datetime-model-details-response
- name: DatetimeTrendPlotsCreate
  property_count: 6
  slug: datarobot-datetime-trend-plots-create
- name: DeleteSearchApiResponse
  property_count: 2
  slug: datarobot-delete-search-api-response
- name: DeploymentCreateFromLearningModel
  property_count: 8
  slug: datarobot-deployment-create-from-learning-model
- name: DeploymentCreateFromModelPackage
  property_count: 10
  slug: datarobot-deployment-create-from-model-package
- name: DeploymentRetrieveResponse
  property_count: 26
  slug: datarobot-deployment-retrieve-response
- name: DeploymentSettingsResponse
  property_count: 13
  slug: datarobot-deployment-settings-response
- name: DeploymentSettingsUpdate
  property_count: 13
  slug: datarobot-deployment-settings-update
- name: DriverConfigurationRetrieveResponse
  property_count: 13
  slug: datarobot-driver-configuration-retrieve-response
- name: DriverResponse
  property_count: 10
  slug: datarobot-driver-response
- name: EditSidecarModelMetricValidationRequest
  property_count: 11
  slug: datarobot-edit-sidecar-model-metric-validation-request
- name: EntitlementSetLeaseResponse
  property_count: 0
  slug: datarobot-entitlement-set-lease-response
- name: EntitlementSetLeasesRequest
  property_count: 5
  slug: datarobot-entitlement-set-leases-request
- name: EntitlementSetLeasesResponse
  property_count: 5
  slug: datarobot-entitlement-set-leases-response
- name: EntityTagCreate
  property_count: 2
  slug: datarobot-entity-tag-create
- name: EntityTagListResponse
  property_count: 5
  slug: datarobot-entity-tag-list-response
- name: EntityTagResponse
  property_count: 3
  slug: datarobot-entity-tag-response
- name: EntityTagUpdate
  property_count: 1
  slug: datarobot-entity-tag-update
- name: EvaluateEntitlementsRequest
  property_count: 1
  slug: datarobot-evaluate-entitlements-request
- name: EvaluateEntitlementsResponse
  property_count: 1
  slug: datarobot-evaluate-entitlements-response
- name: EvaluationDatasetConfigurationResponse
  property_count: 19
  slug: datarobot-evaluation-dataset-configuration-response
- name: EventResponse
  property_count: 9
  slug: datarobot-event-response
- name: FeatureTransform
  property_count: 5
  slug: datarobot-feature-transform
- name: FeaturelistResponse
  property_count: 8
  slug: datarobot-featurelist-response
- name: FullDatasetDetailsResponse
  property_count: 33
  slug: datarobot-full-dataset-details-response
- name: GenerateTransformationPlan
  property_count: 12
  slug: datarobot-generate-transformation-plan
- name: GenericRecipeFromDataset
  property_count: 0
  slug: datarobot-generic-recipe-from-dataset
- name: GetRegistereddeploymentsResponse
  property_count: 2
  slug: datarobot-get-registereddeployments-response
- name: GuardConfigurationCreate
  property_count: 27
  slug: datarobot-guard-configuration-create
- name: GuardConfigurationRetrieveResponse
  property_count: 36
  slug: datarobot-guard-configuration-retrieve-response
- name: GuardConfigurationUpdate
  property_count: 23
  slug: datarobot-guard-configuration-update
- name: GuardTemplateRetrieveResponse
  property_count: 33
  slug: datarobot-guard-template-retrieve-response
- name: HealthSettings
  property_count: 7
  slug: datarobot-health-settings
- name: ImageBuildFormattedList
  property_count: 5
  slug: datarobot-image-build-formatted-list
- name: ImageBuildFormatted
  property_count: 12
  slug: datarobot-image-build-formatted
- name: InputArtifact
  property_count: 6
  slug: datarobot-input-artifact
- name: LanguageModelDefinitionResponse
  property_count: 21
  slug: datarobot-language-model-definition-response
- name: ListCredentialsAssociationsResponse
  property_count: 5
  slug: datarobot-list-credentials-associations-response
- name: ListSearchStudyResponse
  property_count: 5
  slug: datarobot-list-search-study-response
- name: LLMBlueprintResponse
  property_count: 28
  slug: datarobot-llmblueprint-response
- name: LLMTestConfigurationResponse
  property_count: 13
  slug: datarobot-llmtest-configuration-response
- name: LLMTestResultResponse
  property_count: 18
  slug: datarobot-llmtest-result-response
- name: MemorySearch
  property_count: 9
  slug: datarobot-memory-search
- name: MemorySpaceResponse
  property_count: 11
  slug: datarobot-memory-space-response
- name: ModelCapabilitiesRetrieveResponse
  property_count: 33
  slug: datarobot-model-capabilities-retrieve-response
- name: ModelDetailsResponse
  property_count: 47
  slug: datarobot-model-details-response
- name: ModelReplacementSubmission
  property_count: 4
  slug: datarobot-model-replacement-submission
- name: ModelReplacementValidationRequest
  property_count: 2
  slug: datarobot-model-replacement-validation-request
- name: ModelReplacementValidationResponse
  property_count: 3
  slug: datarobot-model-replacement-validation-response
- name: ModelRocCurveResponse
  property_count: 6
  slug: datarobot-model-roc-curve-response
- name: ModelingFeatureResponse
  property_count: 25
  slug: datarobot-modeling-feature-response
- name: OtelMetricConfigCreatePayload
  property_count: 6
  slug: datarobot-otel-metric-config-create-payload
- name: OtelMetricConfigObject
  property_count: 7
  slug: datarobot-otel-metric-config-object
- name: OtelMetricConfigUpdatePayload
  property_count: 6
  slug: datarobot-otel-metric-config-update-payload
- name: OtelMetricValuesOverTimeSegmentByMultipleAttrsRequest
  property_count: 8
  slug: datarobot-otel-metric-values-over-time-segment-by-multiple-attrs-request
- name: OverallModerationConfigurationResponse
  property_count: 7
  slug: datarobot-overall-moderation-configuration-response
- name: OverallModerationConfigurationUpdate
  property_count: 5
  slug: datarobot-overall-moderation-configuration-update
- name: PatchApiV2MemoryMemoryspaceidSessionsSessionidRequest
  property_count: 1
  slug: datarobot-patch-api-v2-memory-memoryspaceid-sessions-sessionid-request
- name: PermutationFeatureImpactResponse
  property_count: 8
  slug: datarobot-permutation-feature-impact-response
- name: PostApiV2ProjectsRequest
  property_count: 1
  slug: datarobot-post-api-v2-projects-request
- name: PostApiV2ProjectsResponse
  property_count: 1
  slug: datarobot-post-api-v2-projects-response
- name: PostOauth2TokenRequest
  property_count: 3
  slug: datarobot-post-oauth2-token-request
- name: PostOauth2TokenResponse
  property_count: 4
  slug: datarobot-post-oauth2-token-response
- name: PPSImageMetadataResponse
  property_count: 9
  slug: datarobot-ppsimage-metadata-response
- name: PredictionDatasetRetrieveResponse
  property_count: 20
  slug: datarobot-prediction-dataset-retrieve-response
- name: PredictionFromCatalogDataset
  property_count: 14
  slug: datarobot-prediction-from-catalog-dataset
- name: PredictionUsageRetrieveResponse
  property_count: 5
  slug: datarobot-prediction-usage-retrieve-response
- name: PrimeModelDetailsRetrieveResponse
  property_count: 50
  slug: datarobot-prime-model-details-retrieve-response
- name: ProjectFeatureResponse
  property_count: 30
  slug: datarobot-project-feature-response
- name: ProjectSecondaryDatasetConfigResponse
  property_count: 12
  slug: datarobot-project-secondary-dataset-config-response
- name: RatingTableModelDetailsResponse
  property_count: 48
  slug: datarobot-rating-table-model-details-response
- name: RecipeFromDataSourceCreate
  property_count: 7
  slug: datarobot-recipe-from-data-source-create
- name: RecipePreviewResponse
  property_count: 10
  slug: datarobot-recipe-preview-response
- name: RecipeResponse
  property_count: 18
  slug: datarobot-recipe-response
- name: RecipeSettingsResponse
  property_count: 7
  slug: datarobot-recipe-settings-response
- name: ResourceRequestBundleListResponse
  property_count: 5
  slug: datarobot-resource-request-bundle-list-response
- name: ResourceRequestBundleResponse
  property_count: 15
  slug: datarobot-resource-request-bundle-response
- name: ResourceUsageResponse
  property_count: 4
  slug: datarobot-resource-usage-response
- name: RetrainDatetimeModel
  property_count: 12
  slug: datarobot-retrain-datetime-model
- name: RetrieveCredentialAssociationResponse
  property_count: 10
  slug: datarobot-retrieve-credential-association-response
- name: ReviewResponse
  property_count: 8
  slug: datarobot-review-response
- name: RunAgenticSearchRequest
  property_count: 9
  slug: datarobot-run-agentic-search-request
- name: RuntimeParameterListResponse
  property_count: 5
  slug: datarobot-runtime-parameter-list-response
- name: RuntimeParameterUpdate
  property_count: 1
  slug: datarobot-runtime-parameter-update
- name: SearchStudyResponse
  property_count: 27
  slug: datarobot-search-study-response
- name: SecondaryDatasetConfigResponse
  property_count: 11
  slug: datarobot-secondary-dataset-config-response
- name: SecondaryDatasetConfigUpdate
  property_count: 2
  slug: datarobot-secondary-dataset-config-update
- name: SecondaryDatasetsConfigListResponse
  property_count: 4
  slug: datarobot-secondary-datasets-config-list-response
- name: SessionResponse
  property_count: 8
  slug: datarobot-session-response
- name: SidecarModelMetricValidationResponse
  property_count: 22
  slug: datarobot-sidecar-model-metric-validation-response
- name: StatusListResponse
  property_count: 4
  slug: datarobot-status-list-response
- name: StatusRetrieveResponse
  property_count: 8
  slug: datarobot-status-retrieve-response
- name: SuggestedReviewersResponse
  property_count: 5
  slug: datarobot-suggested-reviewers-response
- name: TemplateResponse
  property_count: 12
  slug: datarobot-template-response
- name: TracingListResponse
  property_count: 6
  slug: datarobot-tracing-list-response
- name: TracingRetrieveResponse
  property_count: 11
  slug: datarobot-tracing-retrieve-response
- name: UpdateCustomJob
  property_count: 11
  slug: datarobot-update-custom-job
- name: UpdateDriverRequest
  property_count: 8
  slug: datarobot-update-driver-request
- name: UsageDataExport
  property_count: 9
  slug: datarobot-usage-data-export
- name: UserBlueprintsDetailedItem
  property_count: 25
  slug: datarobot-user-blueprints-detailed-item
- name: UserBlueprintsRetrieveResponse
  property_count: 25
  slug: datarobot-user-blueprints-retrieve-response
- name: VersionRetrieveResponse
  property_count: 3
  slug: datarobot-version-retrieve-response
jsonld:
- class_count: 7
  name: Datarobot Context
  property_count: 13
  slug: datarobot-context
layout: provider
modified: '2026-10-06'
name: DataRobot
nav: Providers
network: true
overview: 'DataRobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including DataRobot API, Datarobot Oss API, Homebrew API, and 84 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, MLOps, and Data Science.


  The DataRobot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataRobot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 43 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: DataRobot API Rules
  rule_count: 64
  severity_counts:
    error: 37
    hint: 0
    info: 6
    warn: 21
  slug: datarobot-rules
scopes:
- name: DataRobot Scopes
  scope_count: 3
  slug: datarobot-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 69.2
    discoverability: 70.0
    operational_transparency: 40.5
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 87
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/datarobot/datarobot-2026-07-25T211352.png
security:
- kind: authentication
  name: DataRobot Authentication
  slug: datarobot-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: DataRobot Domain Security
  slug: datarobot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DataRobot Trust Center
  slug: datarobot-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: datarobot-create-and-start-autopilot
  slug: datarobot-create-and-start-autopilot
- name: datarobot-create-notification-channel-and-policy
  slug: datarobot-create-notification-channel-and-policy
- name: datarobot-deployment-create-and-retrieve
  slug: datarobot-deployment-create-and-retrieve
slug: datarobot
tags:
- Company
- Artificial Intelligence
- Machine Learning
- MLOps
- Data Science
- AI Agents
- Predictive Analytics
- Generative AI
website: https://datarobot.com
---
