---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - finops
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 374
  human_in_the_loop: 12
  name: Kibana Agentic Access
  operation_count: 612
  slug: kibana-agentic-access
  summary_line: 612 operations · 374 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Actions API from Kibana — 1 operation(s) for actions.
  name: Kibana Actions API
  slug: kibana-actions-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Agent Builder is a set of AI-powered capabilities for developing and interacting with agents that work with your Elasticsearch data. Most users will probably want to integrate with Agent Builder using
  name: Kibana agent builder API
  slug: kibana-agent-builder-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Alerting enables you to define rules, which detect complex conditions within your data. When a condition is met, the rule tracks it as an alert and runs the actions that are defined in the rule. Actio
  name: Kibana Alerting API
  slug: kibana-alerting-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Adjust APM agent configuration without need to redeploy your application.
  name: Kibana APM agent configuration API
  slug: kibana-apm-agent-configuration-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Configure APM agent keys to authorize requests from APM agents to the APM Server.
  name: Kibana APM agent keys API
  slug: kibana-apm-agent-keys-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Annotate visualizations in the APM app with significant events. Annotations enable you to easily see how events are impacting the performance of your applications.
  name: Kibana APM annotations API
  slug: kibana-apm-annotations-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Create APM fleet server schema.
  name: Kibana APM server schema API
  slug: kibana-apm-server-schema-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Configure APM source maps. A source map allows minified files to be mapped back to original source code--allowing you to maintain the speed advantage of minified code, without losing the ability to qu
  name: Kibana APM sourcemaps API
  slug: kibana-apm-sourcemaps-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: 'Cases are used to open and track issues. You can add assignees and tags to your cases, set their severity and status, and add alerts, comments, and visualizations. You can also send cases to external '
  name: Kibana Cases API
  slug: kibana-cases-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Connectors provide a central place to store connection information for services and integrations with Elastic or third party systems. Alerting rules can use connectors to run actions when rule conditi
  name: Kibana Connectors API
  slug: kibana-connectors-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Data stream APIs enable you to manage data streams, which are collections of indices that share the same index template and are managed as a single unit for time-series data.
  name: Kibana Data streams API
  slug: kibana-data-streams-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Data view APIs enable you to manage data views, formerly known as Kibana index patterns.
  name: Kibana data views API
  slug: kibana-data-views-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Elastic Agent actions APIs enable you to manage actions performed on Elastic Agents, including agent reassignment, diagnostics collection, enrollment management, upgrades, and bulk operations for agen
  name: Kibana Elastic Agent actions API
  slug: kibana-elastic-agent-actions-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Elastic Agent binary download sources APIs enable you to manage download sources for Elastic Agent binaries, including creating, updating, and deleting custom download sources for agent binaries.
  name: Kibana Elastic Agent binary download sources API
  slug: kibana-elastic-agent-binary-download-sources-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Elastic Agent policies APIs enable you to manage agent policies, including creating, updating, and deleting policies, as well as to retrieve agent policy outputs, manifests, and auto-upgrade status in
  name: Kibana Elastic Agent policies API
  slug: kibana-elastic-agent-policies-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Enables you to retrieve status information about Elastic Agents, including health summaries and operational status.
  name: Kibana Elastic Agent status API
  slug: kibana-elastic-agent-status-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Elastic Agents APIs enable you to manage Elastic Agents, including retrieving agent information, managing agent lifecycle, handling file uploads, and initiating agent setup.
  name: Kibana Elastic Agents API
  slug: kibana-elastic-agents-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Elastic Package Manager (EPM) APIs enable you to manage packages and integrations, including installing, updating, and uninstalling packages, managing custom integrations, and handling package assets.
  name: Kibana Elastic Package Manager (EPM) API
  slug: kibana-elastic-package-manager-epm-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Fleet agentless policies API from Kibana — 2 operation(s) for fleet agentless policies.
  name: Kibana Fleet agentless policies API
  slug: kibana-fleet-agentless-policies-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Fleet API from Kibana — 1 operation(s) for fleet.
  name: Kibana Fleet API
  slug: kibana-fleet-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet cloud connectors APIs enable you to manage Fleet cloud connectors, including creating, updating, and deleting cloud connector configurations for Fleet integrations.
  name: Kibana Fleet cloud connectors API
  slug: kibana-fleet-cloud-connectors-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet enrollment API keys APIs enable you to manage enrollment API keys for Fleet, including creating, retrieving, and revoking API keys used for agent enrollment.
  name: Kibana Fleet enrollment API keys API
  slug: kibana-fleet-enrollment-api-keys-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet internals APIs enable you to manage Fleet internal operations, including checking permissions, monitoring Fleet Server health, managing settings, and initiating Fleet setup.
  name: Kibana Fleet internals API
  slug: kibana-fleet-internals-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet outputs APIs enable you to manage Fleet outputs, including creating, updating, and deleting output configurations, generating Logstash API keys, and monitoring output health.
  name: Kibana Fleet outputs API
  slug: kibana-fleet-outputs-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet package policies APIs enable you to manage Fleet package policies, including creating, updating, and deleting policies, performing bulk operations, and managing policy upgrades.
  name: Kibana Fleet package policies API
  slug: kibana-fleet-package-policies-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet proxies APIs enable you to manage Fleet proxies, including creating, updating, and deleting proxy configurations for Fleet agent communication.
  name: Kibana Fleet proxies API
  slug: kibana-fleet-proxies-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: 'Use the Fleet remote synced integrations API to check the status of the automatic integrations synchronization on a remote cluster: * Use the `/api/fleet/remote_synced_integrations/{outputId}/remote_s'
  name: Kibana Fleet remote synced integrations API
  slug: kibana-fleet-remote-synced-integrations-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet Server hosts APIs enable you to manage Fleet Server hosts, including creating, updating, and deleting Fleet Server host configurations.
  name: Kibana Fleet Server hosts API
  slug: kibana-fleet-server-hosts-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Enables you to create tokens for Fleet service authentication and authorization.
  name: Kibana Fleet service tokens API
  slug: kibana-fleet-service-tokens-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Fleet uninstall tokens APIs enable you to manage Fleet uninstall tokens, including retrieving metadata and decrypted tokens for agent uninstallation.
  name: Kibana Fleet uninstall tokens API
  slug: kibana-fleet-uninstall-tokens-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Programmatically integrate with Logstash configuration management. > warn > Do not directly access the `.logstash` index. The structure of the `.logstash` index is subject to change, which could cause
  name: Kibana Logstash API
  slug: kibana-logstash-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: You can schedule single or recurring maintenance windows to temporarily reduce rule notifications. For example, a maintenance window prevents false alarms during planned outages.
  name: Kibana Maintenance Window API
  slug: kibana-maintenance-window-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Enables you to rotate message signing key pairs for secure Fleet communication.
  name: Kibana Message Signing Service API
  slug: kibana-message-signing-service-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Enables you to synchronize machine learning saved objects.
  name: Kibana Ml API
  slug: kibana-ml-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Interact with the Observability AI Assistant resources.
  name: Kibana Observability AI Assistant API
  slug: kibana-observability-ai-assistant-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Manage the roles that grant Elasticsearch and Kibana privileges.
  name: Kibana Roles API
  slug: kibana-roles-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Export sets of saved objects that you want to import into Kibana, resolve import errors, and rotate an encryption key for encrypted saved objects with the saved objects APIs. To manage a specific type
  name: Kibana saved objects API
  slug: kibana-saved-objects-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Manage and interact with Security Assistant resources.
  name: Kibana Security AI Assistant API
  slug: kibana-security-ai-assistant-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Security API from Kibana — 1 operation(s) for security.
  name: Kibana Security API
  slug: kibana-security-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Use the Attack discovery APIs to generate and manage Attack discoveries. Attack Discovery leverages large language models (LLMs) to analyze alerts in your environment and identify threats. Each "disco
  name: Kibana Security Attack discovery API
  slug: kibana-security-attack-discovery-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Use the detections APIs to create and manage detection rules. Detection rules search events and external alerts sent to Elastic Security and generate detection alerts from any hits. Alerts are display
  name: Kibana Security Detections API
  slug: kibana-security-detections-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Endpoint Exceptions API allows you to manage detection rule endpoint exceptions to prevent a rule from generating an alert from incoming events even when the rule's other criteria are met.
  name: Kibana Security Endpoint Exceptions API
  slug: kibana-security-endpoint-exceptions-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Interact with and manage endpoints running the Elastic Defend integration.
  name: Kibana Security Endpoint Management API
  slug: kibana-security-endpoint-management-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Use the Security entity analytics APIs to manage entity analytics and risk scoring, including asset criticality, privileged user monitoring, and entity engines.
  name: Kibana Security Entity Analytics API
  slug: kibana-security-entity-analytics-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Security entity store API from Kibana — 13 operation(s) for security entity store.
  name: Kibana Security entity store API
  slug: kibana-security-entity-store-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Exceptions are associated with detection and endpoint rules, and are used to prevent a rule from generating an alert from incoming events, even when the rule's other criteria are met. They can help re
  name: Kibana Security Exceptions API
  slug: kibana-security-exceptions-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: 'Lists can be used with detection rule exceptions to define values that prevent a rule from generating alerts. Lists are made up of: * **List containers**: A container for values of the same Elasticsea'
  name: Kibana Security Lists API
  slug: kibana-security-lists-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Run live queries, manage packs and saved queries.
  name: Kibana Security Osquery API
  slug: kibana-security-osquery-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: You can create Timelines and Timeline templates via the API, as well as import new Timelines from an ndjson file.
  name: Kibana Security Timeline API
  slug: kibana-security-timeline-api-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Manage Kibana short URLs.
  name: Kibana short url API
  slug: kibana-short-url-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: SLO APIs enable you to define, manage and track service-level objectives
  name: Kibana Slo API
  slug: kibana-slo-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: The Spaces API from Kibana — 7 operation(s) for spaces.
  name: Kibana Spaces API
  slug: kibana-spaces-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: 'Streams provide a unified data management layer for ingestion, routing, and processing. There are three stream types: * **Wired** streams are managed by Kibana. They route documents to child streams b'
  name: Kibana Streams API
  slug: kibana-streams-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Synthetics APIs enable you to check the status of your services and applications.
  name: Kibana Synthetics API
  slug: kibana-synthetics-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Get information about the system status, resource usage, features, and installed plugins.
  name: Kibana System API
  slug: kibana-system-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Task manager APIs enable you to check the health of the Kibana task manager, which is used by features such as alerting, actions, and reporting to run mission critical work as persistent background ta
  name: Kibana task manager API
  slug: kibana-task-manager-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: 'The Kibana Upgrade Assistant API helps you prepare for the next major Elasticsearch release. > warn > This is a Kibana REST API (not an Elasticsearch API) and requests must target your Kibana URL: > *'
  name: Kibana Upgrade API
  slug: kibana-upgrade-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Uptime APIs enable you to view and update uptime monitoring settings.
  name: Kibana Uptime API
  slug: kibana-uptime-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Enables you to invalidate user sessions for security and session management purposes.
  name: Kibana user session API
  slug: kibana-user-session-api
- baseURL: https://localhost:5601/api
  baseurl_source: declared
  description: Workflows enable you to automate multi-step processes directly in Kibana. Define sequences of steps in YAML to transform data insights into automated actions and outcomes, without needing external aut
  name: Kibana Workflows API
  slug: kibana-workflows-api
artifact_total: 128
collections:
- collection_type: open
  name: Kibana APIs Actions API
  slug: open-kibana-actions-api
- collection_type: open
  name: Kibana APIs Actions agent builder API
  slug: open-kibana-agent-builder-api
- collection_type: open
  name: Kibana APIs Actions alerting API
  slug: open-kibana-alerting-api
- collection_type: open
  name: Kibana APIs Actions APM agent configuration API
  slug: open-kibana-apm-agent-configuration-api
- collection_type: open
  name: Kibana APIs Actions APM agent keys API
  slug: open-kibana-apm-agent-keys-api
- collection_type: open
  name: Kibana APIs Actions APM annotations API
  slug: open-kibana-apm-annotations-api
- collection_type: open
  name: Kibana APIs Actions APM server schema API
  slug: open-kibana-apm-server-schema-api
- collection_type: open
  name: Kibana APIs Actions APM sourcemaps API
  slug: open-kibana-apm-sourcemaps-api
- collection_type: open
  name: Kibana APIs Actions cases API
  slug: open-kibana-cases-api
- collection_type: open
  name: Kibana APIs Actions connectors API
  slug: open-kibana-connectors-api
- collection_type: open
  name: Kibana APIs Actions Data streams API
  slug: open-kibana-data-streams-api
- collection_type: open
  name: Kibana APIs Actions data views API
  slug: open-kibana-data-views-api
- collection_type: open
  name: Kibana APIs Actions Elastic Agent actions API
  slug: open-kibana-elastic-agent-actions-api
- collection_type: open
  name: Kibana APIs Actions Elastic Agent binary download sources API
  slug: open-kibana-elastic-agent-binary-download-sources-api
- collection_type: open
  name: Kibana APIs Actions Elastic Agent policies API
  slug: open-kibana-elastic-agent-policies-api
- collection_type: open
  name: Kibana APIs Actions Elastic Agent status API
  slug: open-kibana-elastic-agent-status-api
- collection_type: open
  name: Kibana APIs Actions Elastic Agents API
  slug: open-kibana-elastic-agents-api
- collection_type: open
  name: Kibana APIs Actions Elastic Package Manager (EPM) API
  slug: open-kibana-elastic-package-manager-epm-api
- collection_type: open
  name: Kibana APIs Actions Fleet agentless policies API
  slug: open-kibana-fleet-agentless-policies-api
- collection_type: open
  name: Kibana APIs Actions Fleet API
  slug: open-kibana-fleet-api
- collection_type: open
  name: Kibana APIs Actions Fleet cloud connectors API
  slug: open-kibana-fleet-cloud-connectors-api
- collection_type: open
  name: Kibana APIs Actions Fleet enrollment API keys API
  slug: open-kibana-fleet-enrollment-api-keys-api
- collection_type: open
  name: Kibana APIs Actions Fleet internals API
  slug: open-kibana-fleet-internals-api
- collection_type: open
  name: Kibana APIs Actions Fleet outputs API
  slug: open-kibana-fleet-outputs-api
- collection_type: open
  name: Kibana APIs Actions Fleet package policies API
  slug: open-kibana-fleet-package-policies-api
- collection_type: open
  name: Kibana APIs Actions Fleet proxies API
  slug: open-kibana-fleet-proxies-api
- collection_type: open
  name: Kibana APIs Actions Fleet remote synced integrations API
  slug: open-kibana-fleet-remote-synced-integrations-api
- collection_type: open
  name: Kibana APIs Actions Fleet Server hosts API
  slug: open-kibana-fleet-server-hosts-api
- collection_type: open
  name: Kibana APIs Actions Fleet service tokens API
  slug: open-kibana-fleet-service-tokens-api
- collection_type: open
  name: Kibana APIs Actions Fleet uninstall tokens API
  slug: open-kibana-fleet-uninstall-tokens-api
- collection_type: open
  name: Kibana APIs Actions logstash API
  slug: open-kibana-logstash-api
- collection_type: open
  name: Kibana APIs Actions maintenance-window API
  slug: open-kibana-maintenance-window-api
- collection_type: open
  name: Kibana APIs Actions Message Signing Service API
  slug: open-kibana-message-signing-service-api
- collection_type: open
  name: Kibana APIs Actions ml API
  slug: open-kibana-ml-api
- collection_type: open
  name: Kibana APIs Actions observability_ai_assistant API
  slug: open-kibana-observability-ai-assistant-api
- collection_type: open
  name: Kibana APIs Actions roles API
  slug: open-kibana-roles-api
- collection_type: open
  name: Kibana APIs Actions saved objects API
  slug: open-kibana-saved-objects-api
- collection_type: open
  name: Kibana APIs Actions Security AI Assistant API API
  slug: open-kibana-security-ai-assistant-api-api
- collection_type: open
  name: Kibana APIs Actions Security API
  slug: open-kibana-security-api
- collection_type: open
  name: Kibana APIs Actions Security Attack discovery API API
  slug: open-kibana-security-attack-discovery-api-api
- collection_type: open
  name: Kibana APIs Actions Security Detections API API
  slug: open-kibana-security-detections-api-api
- collection_type: open
  name: Kibana APIs Actions Security Endpoint Exceptions API API
  slug: open-kibana-security-endpoint-exceptions-api-api
- collection_type: open
  name: Kibana APIs Actions Security Endpoint Management API API
  slug: open-kibana-security-endpoint-management-api-api
- collection_type: open
  name: Kibana APIs Actions Security Entity Analytics API API
  slug: open-kibana-security-entity-analytics-api-api
- collection_type: open
  name: Kibana APIs Actions Security entity store API
  slug: open-kibana-security-entity-store-api
- collection_type: open
  name: Kibana APIs Actions Security Exceptions API API
  slug: open-kibana-security-exceptions-api-api
- collection_type: open
  name: Kibana APIs Actions Security Lists API API
  slug: open-kibana-security-lists-api-api
- collection_type: open
  name: Kibana APIs Actions Security Osquery API API
  slug: open-kibana-security-osquery-api-api
- collection_type: open
  name: Kibana APIs Actions Security Timeline API API
  slug: open-kibana-security-timeline-api-api
- collection_type: open
  name: Kibana APIs Actions short url API
  slug: open-kibana-short-url-api
- collection_type: open
  name: Kibana APIs Actions slo API
  slug: open-kibana-slo-api
- collection_type: open
  name: Kibana APIs Actions Spaces API
  slug: open-kibana-spaces-api
- collection_type: open
  name: Kibana APIs Actions streams API
  slug: open-kibana-streams-api
- collection_type: open
  name: Kibana APIs Actions synthetics API
  slug: open-kibana-synthetics-api
- collection_type: open
  name: Kibana APIs Actions system API
  slug: open-kibana-system-api
- collection_type: open
  name: Kibana APIs Actions task manager API
  slug: open-kibana-task-manager-api
- collection_type: open
  name: Kibana APIs Actions upgrade API
  slug: open-kibana-upgrade-api
- collection_type: open
  name: Kibana APIs Actions uptime API
  slug: open-kibana-uptime-api
- collection_type: open
  name: Kibana APIs Actions user session API
  slug: open-kibana-user-session-api
- collection_type: open
  name: Kibana APIs Actions workflows API
  slug: open-kibana-workflows-api
common:
- group: operate
  href: https://artifacts.apis.io/kibana/rate-limits/kibana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kibana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kibana/finops/kibana-finops.yml
  title: ''
  type: FinOps
  url: finops/kibana-finops.yml
- group: commercial
  href: https://artifacts.apis.io/kibana/plans/kibana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kibana-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kibana/capabilities/kibana-capability-edges.yml
  title: Kibana Business Capability Map
  type: CapabilityMap
  url: capabilities/kibana-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kibana/agentic-access/kibana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kibana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kibana/security/kibana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kibana-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kibana/security/kibana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kibana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kibana/authentication/kibana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kibana-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.elastic.co/kibana
- group: docs
  title: ''
  type: Documentation
  url: https://www.elastic.co/guide/en/kibana/current/index.html
- group: docs
  title: ''
  type: APIDocumentation
  url: https://www.elastic.co/guide/en/kibana/current/api.html
- group: other
  title: ''
  type: Downloads
  url: https://www.elastic.co/downloads/kibana
- group: build
  title: ''
  type: GitHub
  url: https://github.com/elastic/kibana
- group: company
  title: ''
  type: Blog
  url: https://www.elastic.co/blog/category/kibana
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elastic.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.elastic.co/support
- group: operate
  title: ''
  type: Forums
  url: https://discuss.elastic.co/c/kibana
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elastic.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elastic.co/legal/privacy-statement
- group: build
  title: ''
  type: Integrations
  url: https://www.elastic.co/integrations
- group: other
  href: https://artifacts.apis.io/kibana/privacy/kibana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kibana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kibana/compliance/kibana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kibana-compliance.yml
created: '2024-01-15'
description: Kibana is an open-source data visualization and exploration tool used for log and time-series analytics, application monitoring, and operational intelligence. Kibana provides histograms, line graphs, pie charts, heat maps, geospatial visualizations, dashboards, alerting, and management of saved objects across spaces, exposing a comprehensive REST API for programmatic configuration and automation.
finops:
- has_sources: false
  method: generated
  name: Kibana Finops
  primary_unit: request
  service_category: API
  slug: kibana-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kibana.png
layout: provider
modified: '2026-09-16'
name: Kibana
nav: Providers
network: true
overview: 'Kibana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Actions API, agent builder API, Alerting API, and 57 more. Tagged areas include Alerting, Analytics, Dashboards, Elastic Stack, and Logging.


  The Kibana catalog on APIs.io includes 1 Spectral governance ruleset.


  Kibana''s developer surface includes authentication, documentation, GitHub presence, engineering blog, pricing, support, and 16 more developer resources.'
plans:
- name: Kibana Plans Pricing
  plan_count: 0
  slug: kibana-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Kibana Rate Limits
  slug: kibana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kibana API Rules
  rule_count: 58
  severity_counts:
    error: 33
    hint: 0
    info: 7
    warn: 18
  slug: kibana-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 33.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 52.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 60
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/kibana/kibana-2026-06-20T184031.png
security:
- kind: authentication
  name: Kibana Authentication
  slug: kibana-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kibana Domain Security
  slug: kibana-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Kibana Trust Center
  slug: kibana-trust-center
  summary_line: GDPR
slug: kibana
tags:
- Alerting
- Analytics
- Dashboards
- Elastic Stack
- Logging
- Monitoring
- Observability
- Visualization
- Data Visualization
website: https://www.elastic.co/kibana
---
