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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 303
  human_in_the_loop: 18
  name: Sekoia Agentic Access
  operation_count: 638
  slug: sekoia2-agentic-access
  summary_line: 638 operations · 303 acting · 18 human-in-the-loop
api_count: 24
apis:
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: List actions available to create playbooks and get information about specific ones. This namespace also contains some admin level endpoints to manage available actions (which requires the `SYMPHONY_AD
  name: Sekoia Actions API
  slug: sekoia2-actions-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The Alerts API from Sekoia, for alerts.
  name: Sekoia Alerts API
  slug: sekoia2-alerts-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The API Keys API from Sekoia, for api keys.
  name: Sekoia API Keys API
  slug: sekoia2-api-keys-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Assets API from Sekoia, for assets.
  name: Sekoia Assets API
  slug: sekoia2-assets-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Atoms API from Sekoia, for atoms.
  name: Sekoia Atoms API
  slug: sekoia2-atoms-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Automation statistics API from Sekoia, for automation statistics.
  name: Sekoia Automation statistics API
  slug: sekoia2-automation-statistics-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Automations API from Sekoia, for automations.
  name: Sekoia Automations API
  slug: sekoia2-automations-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The Avatars API from Sekoia, for avatars.
  name: Sekoia Avatars API
  slug: sekoia2-avatars-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to manipulate STIX bundles
  name: Sekoia Bundles API
  slug: sekoia2-bundles-api
- baseURL: https://api.sekoia.io/v1/sic
  baseurl_source: declared
  description: The Cases API from Sekoia, for cases.
  name: Sekoia Cases API
  slug: sekoia2-cases-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to consume a feed
  name: Sekoia Collections API
  slug: sekoia2-collections-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Community of the platform
  name: Sekoia Communities API
  slug: sekoia2-communities-api
- baseURL: https://api.sekoia.io/v1/sic
  baseurl_source: declared
  description: The Communities Settings API from Sekoia, for communities settings.
  name: Sekoia Communities Settings API
  slug: sekoia2-communities-settings-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The Configuration API from Sekoia, for configuration.
  name: Sekoia Configuration API
  slug: sekoia2-configuration-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Connectors management endpoint
  name: Sekoia Connectors API
  slug: sekoia2-connectors-api
- baseURL: https://api.sekoia.io/v1/sic
  baseurl_source: declared
  description: Manage custom fields
  name: Sekoia Custom Fields API
  slug: sekoia2-custom-fields-api
- baseURL: https://api.sekoia.io/v1/dashboard
  baseurl_source: declared
  description: Dashboards endpoint
  name: Sekoia Dashboards API
  slug: sekoia2-dashboards-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Edl Gateway API from Sekoia, for edl gateway.
  name: Sekoia Edl Gateway API
  slug: sekoia2-edl-gateway-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Export data by creating jobs
  name: Sekoia Exports API
  slug: sekoia2-exports-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Exposure priorities API from Sekoia, for exposure priorities.
  name: Sekoia Exposure priorities API
  slug: sekoia2-exposure-priorities-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Files API from Sekoia, for files.
  name: Sekoia Files API
  slug: sekoia2-files-api
- baseURL: https://api.sekoia.io/v1/ingest
  baseurl_source: declared
  description: Intakes Formats endpoint This namespace allows to manage intake formats. An intake format denotes the format implemented by the intake to analyze events. It brings a parser, datasources, a taxonomy, s
  name: Sekoia Formats API
  slug: sekoia2-formats-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage gated features for a community
  name: Sekoia gated features API
  slug: sekoia2-gated-features-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Images related endpoints
  name: Sekoia Images API
  slug: sekoia2-images-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: intakes management endpoint
  name: Sekoia Intakes API
  slug: sekoia2-intakes-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The Intelligence API from Sekoia, for intelligence.
  name: Sekoia Intelligence API
  slug: sekoia2-intelligence-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Intelligence statistics API from Sekoia, for intelligence statistics.
  name: Sekoia Intelligence statistics API
  slug: sekoia2-intelligence-statistics-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage requests to join communities
  name: Sekoia Invitations API
  slug: sekoia2-invitations-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to manage IOC collections
  name: Sekoia IOC Collections API
  slug: sekoia2-ioc-collections-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: List the available kill chains
  name: Sekoia Kill Chains API
  slug: sekoia2-kill-chains-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to manipulate custom labels
  name: Sekoia Labels API
  slug: sekoia2-labels-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage the licenses of a communities
  name: Sekoia Licenses API
  slug: sekoia2-licenses-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Current user information
  name: Sekoia Me API
  slug: sekoia2-me-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Multi factor authentication endpoints
  name: Sekoia Mfa API
  slug: sekoia2-mfa-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: MISP feed endpoint
  name: Sekoia MISP API
  slug: sekoia2-misp-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Modules management endpoint
  name: Sekoia Modules API
  slug: sekoia2-modules-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Access Node Runs
  name: Sekoia Node Runs API
  slug: sekoia2-node-runs-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Notes API from Sekoia, for notes.
  name: Sekoia Notes API
  slug: sekoia2-notes-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Object relationships API from Sekoia, for object relationships.
  name: Sekoia Object relationships API
  slug: sekoia2-object-relationships-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: STIX objects endpoint
  name: Sekoia Objects API
  slug: sekoia2-objects-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints about relationships between observables
  name: Sekoia Observable relationships API
  slug: sekoia2-observable-relationships-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to manage observables
  name: Sekoia Observables API
  slug: sekoia2-observables-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Observables relationships API from Sekoia, for observables relationships.
  name: Sekoia Observables relationships API
  slug: sekoia2-observables-relationships-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to manage outgoing feeds
  name: Sekoia Outgoing Feeds API
  slug: sekoia2-outgoing-feeds-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage the permissions for the chosen community
  name: Sekoia Permissions API
  slug: sekoia2-permissions-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: List all available Sekoia.io plans
  name: Sekoia Plans API
  slug: sekoia2-plans-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Manage Playbooks (list, create, activate, etc.)
  name: Sekoia Playbooks API
  slug: sekoia2-playbooks-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Retrieve information about executions of Playbook (a.k.a. “Playbook Runs”).
  name: Sekoia Playbooks Runs API
  slug: sekoia2-playbooks-runs-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: STIX relationships endpoint
  name: Sekoia Relationships API
  slug: sekoia2-relationships-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints about reports
  name: Sekoia Reports API
  slug: sekoia2-reports-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage the roles for a communities
  name: Sekoia Roles API
  slug: sekoia2-roles-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Multi-tenant rules catalog management endpoint
  name: Sekoia Rules Catalog Multi Tenant API
  slug: sekoia2-rules-catalog-multi-tenant-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Runs API from Sekoia, for runs.
  name: Sekoia Runs API
  slug: sekoia2-runs-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Search API from Sekoia, for search.
  name: Sekoia Search API
  slug: sekoia2-search-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoint to list sources
  name: Sekoia Sources API
  slug: sekoia2-sources-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Manage SSH keys used for integrations
  name: Sekoia SSH Keys API
  slug: sekoia2-ssh-keys-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The STIX API from Sekoia, for stix.
  name: Sekoia STIX API
  slug: sekoia2-stix-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Sub-communities management endpoints.
  name: Sekoia Sub Communities API
  slug: sekoia2-sub-communities-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: The Tags API from Sekoia, for tags.
  name: Sekoia Tags API
  slug: sekoia2-tags-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Tasks API from Sekoia, for tasks.
  name: Sekoia Tasks API
  slug: sekoia2-tasks-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage teams within communities
  name: Sekoia Teams API
  slug: sekoia2-teams-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Public access to term documents
  name: Sekoia Terms API
  slug: sekoia2-terms-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: Triggers management endpoint
  name: Sekoia Triggers API
  slug: sekoia2-triggers-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Manage the user authentication, logout and avatar switch.
  name: Sekoia User Authentication API
  slug: sekoia2-user-authentication-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: Users of SEKOIA.IO
  name: Sekoia Users API
  slug: sekoia2-users-api
- baseURL: https://api.sekoia.io/v2/inthreat
  baseurl_source: declared
  description: Endpoints to list vulnerabilities
  name: Sekoia Vulnerabilities API
  slug: sekoia2-vulnerabilities-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Webhooks API from Sekoia, for webhooks.
  name: Sekoia Webhooks API
  slug: sekoia2-webhooks-api
- baseURL: https://api.sekoia.io/v1/ingest
  baseurl_source: declared
  description: Intakes Formats Datasources endpoint
  name: Sekoia Data Sources API
  slug: sekoia2-data-sources-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Detection API from Sekoia, for detection.
  name: Sekoia Detection API
  slug: sekoia2-detection-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Events API from Sekoia, for events.
  name: Sekoia Events API
  slug: sekoia2-events-api
- baseURL: https://api.sekoia.io/v1
  baseurl_source: declared
  description: The Indicators API from Sekoia, for indicators.
  name: Sekoia Indicators API
  slug: sekoia2-indicators-api
- baseURL: https://api.sekoia.io
  baseurl_source: declared
  description: The Investigation API from Sekoia, for investigation.
  name: Sekoia Investigation API
  slug: sekoia2-investigation-api
- baseURL: https://api.sekoia.io/v1/symphony
  baseurl_source: declared
  description: The Reporting API from Sekoia, for reporting.
  name: Sekoia Reporting API
  slug: sekoia2-reporting-api
artifact_total: 110
common:
- group: agent
  href: https://artifacts.apis.io/sekoia2/agentic-access/sekoia2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sekoia2-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sekoia2/rate-limits/sekoia2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sekoia2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sekoia2/plans/sekoia2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sekoia2-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/rules/sekoia2-rules.yml
  title: ''
  type: Spectral
  url: rules/sekoia2-rules.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/json-ld/sekoia2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sekoia2-context.jsonld
- group: design
  href: https://artifacts.apis.io/sekoia2/vocabulary/sekoia2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sekoia2-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sekoia2/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/data-model/sekoia2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sekoia2-data-model.yml
- group: build
  href: https://artifacts.apis.io/sekoia2/cli/sekoia2-cli.yml
  title: ''
  type: CLI
  url: cli/sekoia2-cli.yml
- group: operate
  href: https://artifacts.apis.io/sekoia2/changelog/sekoia2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sekoia2-changelog.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/conventions/sekoia2-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sekoia2-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sekoia.com/
- group: design
  href: https://artifacts.apis.io/sekoia2/lifecycle/sekoia2-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sekoia2-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/errors/sekoia2-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sekoia2-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sekoia2/conformance/sekoia2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sekoia2-conformance.yml
- group: other
  href: https://artifacts.apis.io/sekoia2/overlays/sekoia2-v1-notebooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sekoia2-v1-notebooks-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sekoia2/llms/sekoia2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sekoia2-llms.txt
- group: build
  href: https://artifacts.apis.io/sekoia2/mcp/sekoia2-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sekoia2-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sekoia2/mcp/sekoia2-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sekoia2-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sekoia2/well-known/sekoia2-share-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sekoia2-share-security.txt
- group: agent
  href: https://artifacts.apis.io/sekoia2/well-known/sekoia2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sekoia2-well-known.yml
- group: other
  href: https://artifacts.apis.io/sekoia2/hosts/sekoia2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sekoia2-hosts.yml
- group: build
  href: https://artifacts.apis.io/sekoia2/integrations/sekoia2-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sekoia2-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sekoia2/vendors/sekoia2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sekoia2-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://training.sekoia.com/account/login/?
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.sekoia.com/changelog
- group: auth
  href: https://artifacts.apis.io/sekoia2/authentication/sekoia2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sekoia2-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sekoia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sekoia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sekoia.com/developer/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sekoia.com/developer/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://docs.sekoia.com/getting_started/support_and_resources/
- group: company
  title: ''
  type: Blog
  url: https://www.sekoia.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SEKOIA-IO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sekoia.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sekoia.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.sekoia.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.sekoia.com/newsroom
- group: build
  title: ''
  type: Integrations
  url: https://www.sekoia.com/integrations
- group: auth
  href: https://artifacts.apis.io/sekoia2/security/sekoia2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sekoia2-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sekoia2/security/sekoia2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sekoia2-domain-security.yml
created: '2026-12-21'
description: Sekoia (legal entity Sekoia.io SAS, registered in Rennes, France; also known as Sekoia.io) is a European cybersecurity company offering an autonomous, agentic cyber defense platform (SOC platform / XDR / SIEM replacement) with modules for threat detection and response (Defend), cyber threat intelligence (Intelligence), digital risk, and SOC automation via playbooks. Its REST API, documented at docs.sekoia.com, exposes alerts, cases, detection rules, event search, assets and intelligence across regional hosts, alongside an integrations framework, log ingestion methods and a documented MCP server for AI assistants.
image: https://cdn.prod.website-files.com/69aaa27bc8027f082ae84b86/6a37beab98b71ccf1a988883_Sekoia_Symbol_Black-1.png
json_schemas:
- name: AggregationQuery
  property_count: 8
  slug: sekoia2-aggregation-query
- name: Aggregation
  property_count: 4
  slug: sekoia2-aggregation
- name: AggregationTopKQuery
  property_count: 7
  slug: sekoia2-aggregation-top-kquery
- name: AiUsageHistogramRequest
  property_count: 5
  slug: sekoia2-ai-usage-histogram-request
- name: AssetDTO
  property_count: 38
  slug: sekoia2-asset-dto
- name: AssetUpdateDTO
  property_count: 13
  slug: sekoia2-asset-update-dto
- name: AssetVulnerabilitiesSearchDTO
  property_count: 12
  slug: sekoia2-asset-vulnerabilities-search-dto
- name: AssetVulnerabilityDTO
  property_count: 41
  slug: sekoia2-asset-vulnerability-dto
- name: AssetWithHygieneDTO
  property_count: 39
  slug: sekoia2-asset-with-hygiene-dto
- name: AssetsIntakeRequest
  property_count: 6
  slug: sekoia2-assets-intake-request
- name: BulkCriticalityParameters
  property_count: 9
  slug: sekoia2-bulk-criticality-parameters
- name: EventDropParameters
  property_count: 8
  slug: sekoia2-event-drop-parameters
- name: EventDropPreviewRequest
  property_count: 9
  slug: sekoia2-event-drop-preview-request
- name: EventsByStatusHistogramRequest
  property_count: 5
  slug: sekoia2-events-by-status-histogram-request
- name: IntakeLagCounterResponse
  property_count: 18
  slug: sekoia2-intake-lag-counter-response
- name: IntakeStatisticsHistogramRequest
  property_count: 5
  slug: sekoia2-intake-statistics-histogram-request
- name: IntakeStatsRequest
  property_count: 4
  slug: sekoia2-intake-stats-request
- name: QueryRunSchema
  property_count: 19
  slug: sekoia2-query-run-schema
- name: QueryRunWithResultsSchema
  property_count: 20
  slug: sekoia2-query-run-with-results-schema
- name: QuerySchema
  property_count: 16
  slug: sekoia2-query-schema
- name: TaskSchema
  property_count: 15
  slug: sekoia2-task-schema
- name: TopKResult
  property_count: 2
  slug: sekoia2-top-kresult
jsonld:
- class_count: 120
  name: Sekoia2 Context
  property_count: 198
  slug: sekoia2-context
layout: provider
mcp_servers:
- description: 'Remote MCP server hosted by Sekoia giving AI assistants read-only access to a community''s Sekoia data (alerts, cases, events, detection rules, SOL queries and threat intelligence), authenticated with '
  name: Sekoia MCP Server
  slug: sekoia-mcp-server
modified: '2026-12-24'
name: Sekoia
nav: Providers
network: true
overview: 'Sekoia publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including Actions API, Alerts API, API Keys API, and 70 more. Tagged areas include Company, Cybersecurity, SIEM, XDR, and Threat Intelligence.


  The Sekoia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sekoia''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: Sekoia Plans Pricing
  plan_count: 4
  slug: sekoia2-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 11
  name: Sekoia Rate Limits
  slug: sekoia2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Sekoia API Rules
  rule_count: 50
  severity_counts:
    error: 25
    hint: 0
    info: 6
    warn: 19
  slug: sekoia2-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 97.3
      derived: 0
      marker_coverage: 8.2
      total: 73
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Sekoia Authentication
  slug: sekoia2-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sekoia Domain Security
  slug: sekoia2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sekoia Trust Center
  slug: sekoia2-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 6
skills:
- name: cti-lookup
  slug: sekoia2-cti-lookup
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-cti-lookup.md
- name: investigate-alert
  slug: sekoia2-investigate-alert
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-investigate-alert.md
- name: sekoia2-run-action
  slug: sekoia2-run-action
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-run-action.md
- name: run-sol-query
  slug: sekoia2-run-sol-query
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-run-sol-query.md
- name: search-events
  slug: sekoia2-search-events
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-search-events.md
- name: summarize-case
  slug: sekoia2-summarize-case
  url: https://artifacts.apis.io/sekoia2/skills/sekoia2-summarize-case.md
slug: sekoia2
tags:
- Company
- Cybersecurity
- SIEM
- XDR
- Threat Intelligence
- SOC
- Security Automation
- Incident Response
- MCP
website: https://www.sekoia.com/
---
