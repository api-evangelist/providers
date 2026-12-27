---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Splunk Agentic Access
  operation_count: 26
  slug: splunk-agentic-access
  summary_line: 26 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API monitoring checks to see if API-connected resources are available, working properly and responding to calls.
  name: Splunk
  slug: splunk
- description: The Splunk Cloud Platform REST API provides a subset of the Splunk Enterprise REST API endpoints for managing and interacting with your Splunk Cloud Platform deployment. Access requires port 8089 to b
  name: Splunk Cloud Platform REST API
  slug: splunk-cloud-platform-rest-api
- description: The Admin Config Service (ACS) is a cloud-native API that provides programmatic self-service administration capabilities for Splunk Cloud Platform. Administrators can use the ACS API to manage indexes
  name: Splunk Cloud Admin Config Service (ACS) API
  slug: splunk-cloud-admin-config-service-api
- description: The Splunk Observability Cloud API provides REST endpoints for sending and managing metrics, traces, and events. It supports infrastructure monitoring, application performance monitoring (APM), real u
  name: Splunk Observability Cloud API
  slug: splunk-observability-cloud-api
- description: 'The Splunk SOAR REST API enables programmatic creation, updating, and management of security automation objects including containers, assets, playbooks, indicators, lists, and audit records. REST API '
  name: Splunk SOAR REST API
  slug: splunk-soar-rest-api
- description: The Splunk Enterprise Security API provides REST endpoints for accessing and modifying findings, investigations, risk scores, assets, and identities in Splunk Enterprise Security. It includes an OpenA
  name: Splunk Enterprise Security API
  slug: splunk-enterprise-security-api
- description: The Splunk IT Service Intelligence (ITSI) REST API allows bulk creation and updating of ITOA interface objects such as entities, services, and KPI base searches. ITSI is a monitoring and analytics sol
  name: Splunk IT Service Intelligence (ITSI) REST API
  slug: splunk-itsi-rest-api
- description: The Splunk HTTP Event Collector (HEC) is a high-performance REST API data input that accepts JSON or raw text data sent over HTTP or HTTPS. It uses token-based authentication and provides endpoints fo
  name: Splunk HTTP Event Collector (HEC) API
  slug: splunk-http-event-collector-api
- description: The Splunk Intelligence Management (formerly ThreatStream) API provides REST v2.0 endpoints for managing threat intelligence data including indicators, observables, and intelligence sources. It suppor
  name: Splunk Intelligence Management API
  slug: splunk-intelligence-management-api
- description: The Splunk SOAR Playbook Automation API provides Python APIs for developing playbooks and automation within Splunk SOAR. It includes container, playbook, data access, vault, network, and session autom
  name: Splunk SOAR Playbook Automation API
  slug: splunk-soar-playbook-automation-api
- description: The Splunk AppInspect API validates Splunk apps and add-ons against Splunk best practices and requirements for publishing to Splunkbase or installing on Splunk Cloud Platform. It provides automated ap
  name: Splunk AppInspect API
  slug: splunk-appinspect-api
- baseURL_template: https://{host}:{port}
  baseurl_source: spec_template
  description: Endpoints for configuring and managing data inputs including monitors, TCP/UDP inputs, scripted inputs, and HTTP Event Collector (HEC) tokens. Data inputs define how Splunk ingests data.
  name: Splunk Data Inputs API
  phrasing_intents:
  - id: listMonitorInputs
    intent: List file and directory monitor inputs
    question: Which files and directories am I monitoring for log data?
  - id: createMonitorInput
    intent: Monitor a file or directory for new data
    question: How do I get Splunk to watch a new log file as it grows?
  - id: getMonitorInput
    intent: Get a monitor input's configuration
    question: What index and sourcetype is a particular monitor input sending to?
  - id: updateMonitorInput
    intent: Update a monitor input
    question: How do I change the index a monitor input sends to?
  - id: deleteMonitorInput
    intent: Stop monitoring a file or directory
    question: How do I stop Splunk from watching a log file I no longer ship?
  - id: listTcpCookedInputs
    intent: List cooked TCP inputs
    question: Which TCP inputs receive data from Splunk forwarders?
  - id: listTcpRawInputs
    intent: List raw TCP inputs
    question: Which raw TCP inputs receive unframed data over a port?
  - id: listUdpInputs
    intent: List UDP inputs
    question: Which UDP ports are receiving data on this Splunk instance?
  phrasing_ops: 13
  slug: splunk-data-inputs-api
- baseURL_template: https://{host}:{port}
  baseurl_source: spec_template
  description: Endpoints for managing Splunk indexes, which store and organize ingested data. Indexes can be created, modified, listed, and configured for retention and storage policies.
  name: Splunk Index API
  phrasing_intents:
  - id: listIndexes
    intent: List data indexes
    question: Which indexes exist on my Splunk instance?
  - id: createIndex
    intent: Create a new index
    question: How do I create a new index for my data?
  - id: getIndex
    intent: Get an index's details
    question: What are the storage paths and retention settings of a specific index?
  - id: updateIndex
    intent: Update an index's configuration
    question: Can I change how long data stays in an index after it's created?
  - id: deleteIndex
    intent: Delete an index
    question: How do I delete an index I no longer need?
  phrasing_ops: 5
  slug: splunk-index-api
- baseURL_template: https://{host}:{port}
  baseurl_source: spec_template
  description: Endpoints for creating, managing, and retrieving search jobs and their results. Splunk search processing language (SPL) queries are submitted as search jobs that run asynchronously.
  name: Splunk Search API
  phrasing_intents:
  - id: listSearchJobs
    intent: List my running search jobs
    question: Which searches am I running right now?
  - id: createSearchJob
    intent: Run a search and get its job ID
    question: How do I kick off a search and get its search ID back?
  - id: getSearchJob
    intent: Get details of a search job
    question: What progress has my search made and how much memory is it using?
  - id: deleteSearchJob
    intent: Cancel and delete a search job
    question: How do I cancel a search that is taking too long?
  - id: controlSearchJob
    intent: Pause, cancel or touch a search job
    question: Can I pause a long-running search for now?
  - id: getSearchResults
    intent: Get the results of a completed search
    question: Where do I fetch the results of a search that has finished?
  - id: getSearchEvents
    intent: Get the raw events of a search
    question: Can I see the raw events a search returned before any transforming commands?
  - id: exportSearchResults
    intent: Stream search results as they arrive
    question: How do I stream search results back as they become available instead of waiting?
  phrasing_ops: 8
  slug: splunk-search-api
arazzos:
- description: Dispatch a long search, finalize it early, read partial results, then delete the job.
  name: Splunk Finalize, Read, and Clean Up a Search Job
  slug: splunk-control-and-cleanup-search-workflow
- description: Provision a HEC token with acknowledgment, send a JSON event, and confirm it was indexed.
  name: Splunk HEC Ingest an Event and Confirm Indexing
  slug: splunk-hec-ingest-and-acknowledge-workflow
- description: Create an event index, verify it, then create a file monitor input that feeds it.
  name: Splunk Provision an Index and Attach a Monitor Input
  slug: splunk-provision-index-and-monitor-workflow
- description: Send raw text to HEC, then run an SPL search and poll it to confirm the data landed.
  name: Splunk Ingest Raw Data then Search for It
  slug: splunk-raw-ingest-and-search-workflow
- description: Dispatch an SPL search, poll the job until it finishes, then read the results.
  name: Splunk Run a Search Job and Retrieve Results
  slug: splunk-run-search-job-workflow
- description: Run an SPL search, wait for it to finish, then pull the untransformed events.
  name: Splunk Search and Retrieve Raw Events
  slug: splunk-search-events-workflow
artifact_total: 181
collections:
- collection_type: postman
  name: Splunk Enterprise REST API
  slug: postman-splunk-enterprise-rest-api
- collection_type: open
  name: Splunk Enterprise REST Data Inputs API
  slug: open-splunk-data-inputs-api
- collection_type: open
  name: Splunk Enterprise REST API
  slug: open-splunk-enterprise-rest-api
- collection_type: open
  name: Splunk Enterprise REST Data Inputs Index API
  slug: open-splunk-index-api
- collection_type: open
  name: Splunk Enterprise REST Data Inputs Search API
  slug: open-splunk-search-api
common:
- group: build
  href: https://artifacts.apis.io/splunk/cli/splunk-cli.yml
  title: ''
  type: CLI
  url: cli/splunk-cli.yml
- group: design
  href: https://artifacts.apis.io/splunk/conventions/splunk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splunk-conventions.yml
- group: design
  href: https://artifacts.apis.io/splunk/errors/splunk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/splunk-error-codes.yml
- group: other
  href: https://artifacts.apis.io/splunk/overlays/splunk-data-inputs-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splunk-data-inputs-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/splunk/mcp/splunk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/splunk-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/splunk/packages/splunk-packages.yml
  title: ''
  type: Packages
  url: packages/splunk-packages.yml
- group: build
  href: https://artifacts.apis.io/splunk/integrations/splunk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/splunk-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/splunk/finops/splunk-finops.yml
  title: ''
  type: FinOps
  url: finops/splunk-finops.yml
- group: operate
  href: https://artifacts.apis.io/splunk/rate-limits/splunk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splunk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/splunk/plans/splunk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splunk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/splunk/rules/splunk-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/splunk-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/splunk/rules/splunk-rules.yml
  title: ''
  type: Spectral
  url: rules/splunk-rules.yml
- group: design
  href: https://artifacts.apis.io/splunk/rules/splunk-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/splunk-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/splunk/json-ld/splunk-enterprise-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/splunk-enterprise-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/splunk/vocabulary/splunk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/splunk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/splunk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/splunk/data-model/splunk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splunk-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://customertrust.splunk.com/
- group: design
  href: https://artifacts.apis.io/splunk/errors/splunk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splunk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splunk/conformance/splunk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splunk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/splunk/llms/splunk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splunk-llms.txt
- group: other
  href: https://artifacts.apis.io/splunk/a2a/splunk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/splunk-a2a.yml
- group: auth
  href: https://artifacts.apis.io/splunk/well-known/splunk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splunk-security.txt
- group: auth
  href: https://artifacts.apis.io/splunk/well-known/splunk-advisory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splunk-advisory-security.txt
- group: agent
  href: https://artifacts.apis.io/splunk/well-known/splunk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splunk-well-known.yml
- group: other
  href: https://artifacts.apis.io/splunk/hosts/splunk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/splunk-hosts.yml
- group: other
  href: https://artifacts.apis.io/splunk/vendors/splunk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/splunk-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: http://idp.login.splunk.com/signin/register?redirecturl=https://docs.splunk.com/Documentation?action=pdfbook&product=SARIAddOn&title=Documentation%253ASARIAddOn%253AInstall%253AGetStarted%253A1.0.0&topic=1&version=1.1.2
- group: company
  title: ''
  type: Newsroom
  url: https://www.splunk.com/en_us/newsroom/media-kit.html
- group: docs
  title: ''
  type: APIReference
  url: https://agent-observability-docs.splunk.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.splunk.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/signalfx/splunk-otel-collector/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/signalfx/splunk-otel-collector/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/signalfx/splunk-otel-collector/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/signalfx/splunk-otel-collector/blob/main/CONTRIBUTING.md
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/signalfx/splunk-otel-collector/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/splunk/agentic-access/splunk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/splunk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/splunk/security/splunk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/splunk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/splunk/security/splunk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/splunk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splunk/security/splunk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splunk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/splunk/authentication/splunk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splunk-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/splunk/overview
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-control-and-cleanup-search-workflow.yml
  title: Splunk Finalize, Read, and Clean Up a Search Job
  type: Arazzo
  url: arazzo/splunk-control-and-cleanup-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-hec-ingest-and-acknowledge-workflow.yml
  title: Splunk HEC Ingest an Event and Confirm Indexing
  type: Arazzo
  url: arazzo/splunk-hec-ingest-and-acknowledge-workflow.yml
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-provision-index-and-monitor-workflow.yml
  title: Splunk Provision an Index and Attach a Monitor Input
  type: Arazzo
  url: arazzo/splunk-provision-index-and-monitor-workflow.yml
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-raw-ingest-and-search-workflow.yml
  title: Splunk Ingest Raw Data then Search for It
  type: Arazzo
  url: arazzo/splunk-raw-ingest-and-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-run-search-job-workflow.yml
  title: Splunk Run a Search Job and Retrieve Results
  type: Arazzo
  url: arazzo/splunk-run-search-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/splunk/arazzo/splunk-search-events-workflow.yml
  title: Splunk Search and Retrieve Raw Events
  type: Arazzo
  url: arazzo/splunk-search-events-workflow.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.splunk.com/
- group: company
  title: ''
  type: Blog
  url: https://www.splunk.com/en_us/blog
- group: operate
  title: ''
  type: Support
  url: https://www.splunk.com/en_us/support-and-services.html
- group: docs
  title: Community
  type: Documentation
  url: https://community.splunk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splunk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.splunk.com/Documentation
- group: docs
  title: Help Center
  type: Documentation
  url: https://help.splunk.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.splunk.com/enterprise/docs
- group: docs
  title: Developer Tools
  type: Documentation
  url: https://dev.splunk.com/enterprise/docs/devtools/
- group: docs
  title: Downloads
  type: Documentation
  url: https://dev.splunk.com/enterprise/downloads
- group: other
  title: ''
  type: Marketplace
  url: https://splunkbase.splunk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.splunk.com/en_us/products/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://www.splunk.com/en_us/download/splunk-cloud.html
- group: start
  title: Developer License
  type: Signup
  url: https://dev.splunk.com/enterprise/dev_license/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splunk.com/en_us/legal/terms/terms-of-use.html
- group: commercial
  title: General Terms
  type: TermsOfService
  url: https://www.splunk.com/en_us/legal/splunk-general-terms.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.splunk.com/en/splunk-enterprise/release-notes-and-updates
- group: auth
  title: ''
  type: Authentication
  url: https://docs.splunk.com/Documentation/Splunk/latest/RESTUM/RESTusing
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/splunk/splunk-sdk-python
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/splunk/splunk-sdk-java
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/splunk/splunk-sdk-javascript
- group: build
  title: C# SDK
  type: SDKs
  url: https://github.com/splunk/splunk-sdk-csharp-pcl
- group: build
  title: C# SDK Documentation
  type: SDKs
  url: https://dev.splunk.com/enterprise/docs/devtools/csharp
- group: operate
  title: What's New
  type: ChangeLog
  url: https://dev.splunk.com/enterprise/docs/whatsnew/
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://dev.splunk.com/enterprise/docs/relnotes
- group: docs
  title: Custom REST Endpoints
  type: Documentation
  url: https://dev.splunk.com/enterprise/docs/devtools/customrestendpoints
- group: auth
  title: Auth Tokens
  type: Authentication
  url: https://docs.splunk.com/Documentation/Splunk/latest/Security/UseAuthTokens
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splunk.com/en_us/legal/privacy-policy.html
- group: auth
  title: ''
  type: Security
  url: https://www.splunk.com/en_us/about-splunk/splunk-data-security-and-privacy.html
- group: build
  title: OpenTelemetry Collector
  type: GitHubRepository
  url: https://github.com/signalfx/splunk-otel-collector
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/splunk
- group: other
  title: ''
  type: X
  url: https://twitter.com/splunk
- group: design
  href: https://artifacts.apis.io/splunk/rules/splunk-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/splunk-spectral-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/splunk/splunk-mcp-server2
- group: other
  title: SignalFx
  type: Subsidiary
  url: https://apis.io/providers/signalfx/
- group: other
  title: Splunk Observability Cloud
  type: Subsidiary
  url: https://apis.io/providers/splunk-observability/
- group: other
  title: Splunk SOAR
  type: Subsidiary
  url: https://apis.io/providers/splunk-soar/
- group: other
  title: Splunk On-Call (VictorOps)
  type: Subsidiary
  url: https://apis.io/providers/victorops/
- group: other
  href: https://artifacts.apis.io/splunk/capabilities/splunk-capability-edges.yml
  title: Splunk Business Capability Map
  type: CapabilityMap
  url: capabilities/splunk-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/splunk/terms/splunk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splunk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splunk/compliance/splunk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/splunk-compliance.yml
- group: other
  href: https://artifacts.apis.io/splunk/eligibility/splunk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splunk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/splunk/ai-preferences/splunk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/splunk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/splunk/data-license/splunk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splunk-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/splunk/splunk-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/splunk/token-meter
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agent-observability-docs.splunk.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agent-observability-docs.splunk.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI or other machine-readable contract was found despite probing common spec URLs on api.splunk.com and docs hosts.
  evidence:
  - status: 404
    url: https://api.splunk.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: Splunk is a data platform that enables organizations to search, monitor, analyze, and visualize massive streams of machine-generated data across security, observability, and AI use cases. It offers solutions for security information and event management (SIEM), infrastructure monitoring, application performance monitoring, and AI-driven analytics, helping enterprises turn data into actionable insights and operational intelligence.
examples:
- key_count: 6
  name: Splunk Checkackstatus Example
  slug: splunk-checkackstatus-example
- key_count: 6
  name: Splunk Controlsearchjob Example
  slug: splunk-controlsearchjob-example
- key_count: 6
  name: Splunk Createhttpinputtoken Example
  slug: splunk-createhttpinputtoken-example
- key_count: 6
  name: Splunk Createindex Example
  slug: splunk-createindex-example
- key_count: 6
  name: Splunk Createmonitorinput Example
  slug: splunk-createmonitorinput-example
- key_count: 6
  name: Splunk Createsearchjob Example
  slug: splunk-createsearchjob-example
- key_count: 1
  name: Splunk Enterprise Rest Error Response Example
  slug: splunk-enterprise-rest-error-response-example
- key_count: 7
  name: Splunk Enterprise Rest Hec Event Example
  slug: splunk-enterprise-rest-hec-event-example
- key_count: 4
  name: Splunk Enterprise Rest Hec Response Example
  slug: splunk-enterprise-rest-hec-response-example
- key_count: 8
  name: Splunk Enterprise Rest Hec Token Create Request Example
  slug: splunk-enterprise-rest-hec-token-create-request-example
- key_count: 2
  name: Splunk Enterprise Rest Hec Token Example
  slug: splunk-enterprise-rest-hec-token-example
- key_count: 3
  name: Splunk Enterprise Rest Hec Token List Example
  slug: splunk-enterprise-rest-hec-token-list-example
- key_count: 10
  name: Splunk Enterprise Rest Index Create Request Example
  slug: splunk-enterprise-rest-index-create-request-example
- key_count: 2
  name: Splunk Enterprise Rest Index Example
  slug: splunk-enterprise-rest-index-example
- key_count: 3
  name: Splunk Enterprise Rest Index List Example
  slug: splunk-enterprise-rest-index-list-example
- key_count: 7
  name: Splunk Enterprise Rest Index Update Request Example
  slug: splunk-enterprise-rest-index-update-request-example
- key_count: 10
  name: Splunk Enterprise Rest Monitor Input Create Request Example
  slug: splunk-enterprise-rest-monitor-input-create-request-example
- key_count: 2
  name: Splunk Enterprise Rest Monitor Input Example
  slug: splunk-enterprise-rest-monitor-input-example
- key_count: 3
  name: Splunk Enterprise Rest Monitor Input List Example
  slug: splunk-enterprise-rest-monitor-input-list-example
- key_count: 5
  name: Splunk Enterprise Rest Monitor Input Update Request Example
  slug: splunk-enterprise-rest-monitor-input-update-request-example
- key_count: 3
  name: Splunk Enterprise Rest Paging Example
  slug: splunk-enterprise-rest-paging-example
- key_count: 19
  name: Splunk Enterprise Rest Search Job Create Request Example
  slug: splunk-enterprise-rest-search-job-create-request-example
- key_count: 2
  name: Splunk Enterprise Rest Search Job Example
  slug: splunk-enterprise-rest-search-job-example
- key_count: 4
  name: Splunk Enterprise Rest Search Job List Example
  slug: splunk-enterprise-rest-search-job-list-example
- key_count: 6
  name: Splunk Enterprise Rest Search Results Example
  slug: splunk-enterprise-rest-search-results-example
- key_count: 2
  name: Splunk Enterprise Rest Tcp Input Example
  slug: splunk-enterprise-rest-tcp-input-example
- key_count: 3
  name: Splunk Enterprise Rest Tcp Input List Example
  slug: splunk-enterprise-rest-tcp-input-list-example
- key_count: 2
  name: Splunk Enterprise Rest Udp Input Example
  slug: splunk-enterprise-rest-udp-input-example
- key_count: 3
  name: Splunk Enterprise Rest Udp Input List Example
  slug: splunk-enterprise-rest-udp-input-list-example
- key_count: 6
  name: Splunk Exportsearchresults Example
  slug: splunk-exportsearchresults-example
- key_count: 6
  name: Splunk Getindex Example
  slug: splunk-getindex-example
- key_count: 6
  name: Splunk Getmonitorinput Example
  slug: splunk-getmonitorinput-example
- key_count: 6
  name: Splunk Getsearchevents Example
  slug: splunk-getsearchevents-example
- key_count: 6
  name: Splunk Getsearchjob Example
  slug: splunk-getsearchjob-example
- key_count: 6
  name: Splunk Getsearchresults Example
  slug: splunk-getsearchresults-example
- key_count: 6
  name: Splunk Listhttpinputtokens Example
  slug: splunk-listhttpinputtokens-example
- key_count: 6
  name: Splunk Listindexes Example
  slug: splunk-listindexes-example
- key_count: 6
  name: Splunk Listmonitorinputs Example
  slug: splunk-listmonitorinputs-example
- key_count: 6
  name: Splunk Listsearchjobs Example
  slug: splunk-listsearchjobs-example
- key_count: 6
  name: Splunk Listtcpcookedinputs Example
  slug: splunk-listtcpcookedinputs-example
- key_count: 6
  name: Splunk Listtcprawinputs Example
  slug: splunk-listtcprawinputs-example
- key_count: 6
  name: Splunk Listudpinputs Example
  slug: splunk-listudpinputs-example
- key_count: 6
  name: Splunk Sendevent Example
  slug: splunk-sendevent-example
- key_count: 6
  name: Splunk Sendrawevent Example
  slug: splunk-sendrawevent-example
- key_count: 6
  name: Splunk Updateindex Example
  slug: splunk-updateindex-example
- key_count: 6
  name: Splunk Updatemonitorinput Example
  slug: splunk-updatemonitorinput-example
features:
- 'Splunk (now Cisco): hundreds of services across Observability + SIEM'
- 'Detailed pricing: see https://www.splunk.com/en_us/products/pricing.html'
- 'Service: Splunk Enterprise / Cloud (data ingest)'
- 'Service: Splunk Observability Cloud (APM, Logs, RUM, Synthetics)'
- 'Service: Splunk SOAR'
- 'Service: Splunk Enterprise Security (SIEM)'
- 'Service: Splunk ITSI'
- 'Service: Splunk SOC Platform'
finops:
- has_sources: true
  method: derived
  name: Splunk Finops
  primary_unit: host
  service_category: ''
  slug: splunk-finops
  template: false
image: https://www.splunk.com/content/dam/splunk2/images/icons/favicons/favicon.ico
integrations:
- description: Ingest and analyze AWS CloudTrail, CloudWatch, VPC Flow Logs, and other AWS service data.
  name: AWS
- description: Collect and analyze Azure activity logs, metrics, and diagnostic data.
  name: Azure
- description: Ingest Google Cloud audit logs, metrics, and Pub/Sub messages for cloud monitoring.
  name: Google Cloud
- description: Monitor Kubernetes clusters with metrics, logs, and events from containers and orchestration.
  name: Kubernetes
- description: Integrate Splunk alerts and incidents with ServiceNow ITSM for ticketing and workflow automation.
  name: ServiceNow
- description: Trigger PagerDuty incidents from Splunk alerts for on-call notification and escalation.
  name: PagerDuty
- description: Collect and analyze Cisco network device logs, firewall events, and security telemetry.
  name: Cisco
- description: Ingest CrowdStrike Falcon endpoint detection data for correlated threat analysis.
  name: CrowdStrike
json_schemas:
- name: ErrorResponse
  property_count: 1
  slug: splunk-enterprise-rest-error-response
- name: HecEvent
  property_count: 7
  slug: splunk-enterprise-rest-hec-event
- name: HecResponse
  property_count: 4
  slug: splunk-enterprise-rest-hec-response
- name: HecTokenCreateRequest
  property_count: 8
  slug: splunk-enterprise-rest-hec-token-create-request
- name: HecTokenList
  property_count: 3
  slug: splunk-enterprise-rest-hec-token-list
- name: HecToken
  property_count: 2
  slug: splunk-enterprise-rest-hec-token
- name: IndexCreateRequest
  property_count: 10
  slug: splunk-enterprise-rest-index-create-request
- name: IndexList
  property_count: 3
  slug: splunk-enterprise-rest-index-list
- name: Index
  property_count: 2
  slug: splunk-enterprise-rest-index
- name: IndexUpdateRequest
  property_count: 7
  slug: splunk-enterprise-rest-index-update-request
- name: MonitorInputCreateRequest
  property_count: 10
  slug: splunk-enterprise-rest-monitor-input-create-request
- name: MonitorInputList
  property_count: 3
  slug: splunk-enterprise-rest-monitor-input-list
- name: MonitorInput
  property_count: 2
  slug: splunk-enterprise-rest-monitor-input
- name: MonitorInputUpdateRequest
  property_count: 5
  slug: splunk-enterprise-rest-monitor-input-update-request
- name: Paging
  property_count: 3
  slug: splunk-enterprise-rest-paging
- name: SearchJobCreateRequest
  property_count: 19
  slug: splunk-enterprise-rest-search-job-create-request
- name: SearchJobList
  property_count: 4
  slug: splunk-enterprise-rest-search-job-list
- name: SearchJob
  property_count: 2
  slug: splunk-enterprise-rest-search-job
- name: SearchResults
  property_count: 6
  slug: splunk-enterprise-rest-search-results
- name: TcpInputList
  property_count: 3
  slug: splunk-enterprise-rest-tcp-input-list
- name: TcpInput
  property_count: 2
  slug: splunk-enterprise-rest-tcp-input
- name: UdpInputList
  property_count: 3
  slug: splunk-enterprise-rest-udp-input-list
- name: UdpInput
  property_count: 2
  slug: splunk-enterprise-rest-udp-input
- name: ErrorResponse
  property_count: 1
  slug: splunk-errorresponse
- name: Splunk Event
  property_count: 19
  slug: splunk-event
- name: HecEvent
  property_count: 7
  slug: splunk-hecevent
- name: HecResponse
  property_count: 4
  slug: splunk-hecresponse
- name: HecToken
  property_count: 2
  slug: splunk-hectoken
- name: HecTokenCreateRequest
  property_count: 8
  slug: splunk-hectokencreaterequest
- name: HecTokenList
  property_count: 4
  slug: splunk-hectokenlist
- name: Index
  property_count: 2
  slug: splunk-index
- name: IndexCreateRequest
  property_count: 10
  slug: splunk-indexcreaterequest
- name: IndexList
  property_count: 4
  slug: splunk-indexlist
- name: IndexUpdateRequest
  property_count: 7
  slug: splunk-indexupdaterequest
- name: MonitorInput
  property_count: 2
  slug: splunk-monitorinput
- name: MonitorInputCreateRequest
  property_count: 10
  slug: splunk-monitorinputcreaterequest
- name: MonitorInputList
  property_count: 4
  slug: splunk-monitorinputlist
- name: MonitorInputUpdateRequest
  property_count: 5
  slug: splunk-monitorinputupdaterequest
- name: Paging
  property_count: 3
  slug: splunk-paging
- name: Splunk Search Job
  property_count: 9
  slug: splunk-search-job
- name: SearchJob
  property_count: 2
  slug: splunk-searchjob
- name: SearchJobCreateRequest
  property_count: 19
  slug: splunk-searchjobcreaterequest
- name: SearchJobList
  property_count: 5
  slug: splunk-searchjoblist
- name: SearchResults
  property_count: 6
  slug: splunk-searchresults
- name: TcpInput
  property_count: 2
  slug: splunk-tcpinput
- name: TcpInputList
  property_count: 4
  slug: splunk-tcpinputlist
- name: UdpInput
  property_count: 2
  slug: splunk-udpinput
- name: UdpInputList
  property_count: 4
  slug: splunk-udpinputlist
json_structures:
- name: Splunk Enterprise Rest Error Response Structure
  property_count: 1
  slug: splunk-enterprise-rest-error-response-structure
- name: Splunk Enterprise Rest Hec Event Structure
  property_count: 7
  slug: splunk-enterprise-rest-hec-event-structure
- name: Splunk Enterprise Rest Hec Response Structure
  property_count: 4
  slug: splunk-enterprise-rest-hec-response-structure
- name: Splunk Enterprise Rest Hec Token Create Request Structure
  property_count: 8
  slug: splunk-enterprise-rest-hec-token-create-request-structure
- name: Splunk Enterprise Rest Hec Token List Structure
  property_count: 3
  slug: splunk-enterprise-rest-hec-token-list-structure
- name: Splunk Enterprise Rest Hec Token Structure
  property_count: 2
  slug: splunk-enterprise-rest-hec-token-structure
- name: Splunk Enterprise Rest Index Create Request Structure
  property_count: 10
  slug: splunk-enterprise-rest-index-create-request-structure
- name: Splunk Enterprise Rest Index List Structure
  property_count: 3
  slug: splunk-enterprise-rest-index-list-structure
- name: Splunk Enterprise Rest Index Structure
  property_count: 2
  slug: splunk-enterprise-rest-index-structure
- name: Splunk Enterprise Rest Index Update Request Structure
  property_count: 7
  slug: splunk-enterprise-rest-index-update-request-structure
- name: Splunk Enterprise Rest Monitor Input Create Request Structure
  property_count: 10
  slug: splunk-enterprise-rest-monitor-input-create-request-structure
- name: Splunk Enterprise Rest Monitor Input List Structure
  property_count: 3
  slug: splunk-enterprise-rest-monitor-input-list-structure
- name: Splunk Enterprise Rest Monitor Input Structure
  property_count: 2
  slug: splunk-enterprise-rest-monitor-input-structure
- name: Splunk Enterprise Rest Monitor Input Update Request Structure
  property_count: 5
  slug: splunk-enterprise-rest-monitor-input-update-request-structure
- name: Splunk Enterprise Rest Paging Structure
  property_count: 3
  slug: splunk-enterprise-rest-paging-structure
- name: Splunk Enterprise Rest Search Job Create Request Structure
  property_count: 19
  slug: splunk-enterprise-rest-search-job-create-request-structure
- name: Splunk Enterprise Rest Search Job List Structure
  property_count: 4
  slug: splunk-enterprise-rest-search-job-list-structure
- name: Splunk Enterprise Rest Search Job Structure
  property_count: 2
  slug: splunk-enterprise-rest-search-job-structure
- name: Splunk Enterprise Rest Search Results Structure
  property_count: 6
  slug: splunk-enterprise-rest-search-results-structure
- name: Splunk Enterprise Rest Tcp Input List Structure
  property_count: 3
  slug: splunk-enterprise-rest-tcp-input-list-structure
- name: Splunk Enterprise Rest Tcp Input Structure
  property_count: 2
  slug: splunk-enterprise-rest-tcp-input-structure
- name: Splunk Enterprise Rest Udp Input List Structure
  property_count: 3
  slug: splunk-enterprise-rest-udp-input-list-structure
- name: Splunk Enterprise Rest Udp Input Structure
  property_count: 2
  slug: splunk-enterprise-rest-udp-input-structure
- name: Splunk Structure
  property_count: 0
  slug: splunk-structure
jsonld:
- class_count: 0
  name: Splunk Context
  property_count: 15
  slug: splunk-context
- class_count: 0
  name: Splunk Enterprise Rest Context
  property_count: 0
  slug: splunk-enterprise-rest-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-08-19'
name: Splunk
nav: Providers
network: true
overview: 'Splunk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Data Inputs API, Index API, Search API, and 11 more. Tagged areas include Analytics, Data Analysis, Logging, Machine Data, and Monitoring.


  The Splunk catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Splunk''s developer surface includes CLI, signup flow, API reference, authentication, engineering blog, support, documentation, and 90 more developer resources.'
plans:
- name: Splunk Plans Pricing
  plan_count: 18
  slug: splunk-plans-pricing
- name: Splunk Price Estimates
  plan_count: 0
  slug: splunk-price-estimates
random_paper: 29
rate_limits:
- limit_count: 2
  name: Splunk Rate Limits
  slug: splunk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Splunk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: splunk-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Splunk API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 5
  slug: splunk-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Splunk API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: splunk-spectral-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: base
      contribution: -2.7
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.1
  coverage:
    artifact_dirs: 51
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 75.1
    developer_ergonomics: 75.0
    discoverability: 71.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 40.0
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/splunk/splunk-2026-06-20T194332.png
security:
- kind: authentication
  name: Splunk Authentication
  slug: splunk-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Splunk Domain Security
  slug: splunk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Splunk Vulnerability Disclosure
  slug: splunk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Splunk Trust Center
  slug: splunk-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 1
skills:
- name: splunk-create-monitor-input
  slug: splunk-create-monitor-input
  url: https://artifacts.apis.io/splunk/skills/splunk-create-monitor-input.md
slug: splunk
tags:
- Analytics
- Data Analysis
- Logging
- Machine Data
- Monitoring
- Observability
- Platform
- Security
- SIEM
use_cases:
- description: Centralize security event data for real-time threat detection, investigation, and compliance reporting.
  name: Security Information and Event Management
- description: Monitor infrastructure health, application performance, and service availability across hybrid environments.
  name: IT Operations Monitoring
- description: Collect, index, and analyze log data from servers, applications, and network devices for troubleshooting.
  name: Log Management
- description: Automate security incident triage, enrichment, and response using SOAR playbooks and integrations.
  name: Incident Response Automation
- description: Trace application requests end-to-end to identify bottlenecks and optimize performance.
  name: Application Performance Monitoring
- description: Generate compliance reports and audit trails from indexed data to meet regulatory requirements.
  name: Compliance and Audit
website: https://www.splunk.com/
---
