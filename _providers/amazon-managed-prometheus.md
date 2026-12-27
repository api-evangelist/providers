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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Amazon Managed Service for Prometheus Agentic Access
  operation_count: 44
  slug: amazon-managed-prometheus-agentic-access
  summary_line: 44 operations · 28 acting
api_count: 8
apis:
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Managed Service for Prometheus — 2 operation(s) for tags.
  name: Amazon Managed Service for Prometheus Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Prometheus resource
    question: Which tags are attached to my Prometheus workspace?
  - id: TagResource
    intent: Tag a Prometheus resource
    question: How do I add tags to a Prometheus workspace?
  - id: UntagResource
    intent: Remove tags from a Prometheus resource
    question: How do I remove a tag from a Prometheus workspace?
  phrasing_ops: 3
  slug: amazon-managed-prometheus-tags-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Workspaces API from Amazon Managed Service for Prometheus — 7 operation(s) for workspaces.
  name: Amazon Managed Service for Prometheus Workspaces API
  phrasing_intents:
  - id: CreateWorkspace
    intent: Create a Prometheus workspace
    question: How do I create a new workspace for Prometheus metrics?
  - id: ListWorkspaces
    intent: List Prometheus workspaces
    question: Which Amazon Managed Service for Prometheus workspaces exist in my account?
  - id: DescribeWorkspace
    intent: Describe a Prometheus workspace
    question: What are the details of one Prometheus workspace?
  - id: DeleteWorkspace
    intent: Delete a Prometheus workspace
    question: How do I delete a Prometheus workspace?
  - id: UpdateWorkspaceAlias
    intent: Rename a Prometheus workspace
    question: Can I change the alias of an existing Prometheus workspace?
  - id: CreateAlertManagerDefinition
    intent: Create a workspace's Alert Manager config
    question: How do I set up Alert Manager rules for a workspace that has none?
  - id: DescribeAlertManagerDefinition
    intent: Get a workspace's Alert Manager config
    question: What Alert Manager configuration does my Prometheus workspace use?
  - id: PutAlertManagerDefinition
    intent: Replace a workspace's Alert Manager config
    question: How do I update the Alert Manager configuration of an existing workspace?
  phrasing_ops: 18
  slug: amazon-managed-prometheus-workspaces-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Anomalydetectors API from Amazon Managed Service for Prometheus — 2 operation(s) for managed prometheus anomalydetectors.
  name: Amazon Managed Service for Prometheus Managed Prometheus Anomalydetectors API
  phrasing_intents:
  - id: CreateAnomalyDetector
    intent: Create an anomaly detector
    question: How do I set up anomaly detection for my metrics?
  - id: ListAnomalyDetectors
    intent: List anomaly detectors in a workspace
    question: Which anomaly detectors are set up in my workspace?
  - id: PutAnomalyDetector
    intent: Create or update an anomaly detector
    question: Does updating an anomaly detector retrain it from scratch?
  - id: DescribeAnomalyDetector
    intent: Describe an anomaly detector
    question: What is the status and configuration of an anomaly detector?
  - id: DeleteAnomalyDetector
    intent: Delete an anomaly detector
    question: How do I remove an anomaly detector I no longer need?
  phrasing_ops: 5
  slug: amazon-managed-prometheus-anomalydetectors-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Logging API from Amazon Managed Service for Prometheus — 1 operation(s) for managed prometheus logging.
  name: Amazon Managed Service for Prometheus Managed Prometheus Logging API
  phrasing_intents:
  - id: CreateLoggingConfiguration
    intent: Enable rules and alerting logging for a workspace
    question: How do I start logging my workspace's rules and alerting events?
  - id: DescribeLoggingConfiguration
    intent: Get a workspace's rules and alerting log configuration
    question: Which CloudWatch log group is my workspace's rules and alerting logs going to?
  - id: UpdateLoggingConfiguration
    intent: Change a workspace's rules and alerting log configuration
    question: How do I point my workspace's alerting logs at a different log group?
  - id: DeleteLoggingConfiguration
    intent: Disable rules and alerting logging for a workspace
    question: How do I stop my workspace from logging rules and alerting events?
  - id: CreateQueryLoggingConfiguration
    intent: Enable query logging for a workspace
    question: How do I start logging queries that exceed a certain QSP threshold?
  - id: DescribeQueryLoggingConfiguration
    intent: Get a workspace's query logging configuration
    question: Which CloudWatch log group is my workspace's query logging going to?
  - id: UpdateQueryLoggingConfiguration
    intent: Change a workspace's query logging configuration
    question: How do I change where my workspace's query logs are sent?
  - id: DeleteQueryLoggingConfiguration
    intent: Disable query logging for a workspace
    question: How do I stop my workspace from logging queries?
  phrasing_ops: 8
  slug: amazon-managed-prometheus-logging-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Logging Configuration API from Amazon Managed Service for Prometheus — 1 operation(s) for managed prometheus logging configuration.
  name: Amazon Managed Service for Prometheus Managed Prometheus Logging Configuration API
  phrasing_intents:
  - id: UpdateScraperLoggingConfiguration
    intent: Change a Prometheus scraper's logging config
    question: How do I send my Prometheus scraper's logs to a different CloudWatch log group?
  - id: DescribeScraperLoggingConfiguration
    intent: Get a Prometheus scraper's logging config
    question: Which CloudWatch log group is my Prometheus scraper sending logs to?
  - id: DeleteScraperLoggingConfiguration
    intent: Remove a Prometheus scraper's logging config
    question: How do I stop a Prometheus scraper from sending logs anywhere?
  phrasing_ops: 3
  slug: amazon-managed-prometheus-logging-configuration-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Operations API from Amazon Managed Service for Prometheus — 2 operation(s) for managed prometheus operations.
  name: Amazon Managed Service for Prometheus Managed Prometheus Operations API
  phrasing_intents:
  - id: GetDefaultScraperConfiguration
    intent: Get the default Prometheus scraper config
    question: What default Prometheus scraper settings does Amazon Managed Prometheus use?
  - id: DescribeWorkspaceConfiguration
    intent: Describe a Prometheus workspace's configuration
    question: What label set limits and retention period does my Prometheus workspace have?
  - id: UpdateWorkspaceConfiguration
    intent: Update a Prometheus workspace's limits and retention
    question: How do I change how many days Prometheus metrics are retained?
  phrasing_ops: 3
  slug: amazon-managed-prometheus-operations-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Policy API from Amazon Managed Service for Prometheus — 1 operation(s) for managed prometheus policy.
  name: Amazon Managed Service for Prometheus Managed Prometheus Policy API
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Set a workspace's resource-based policy
    question: How do I share a Prometheus workspace with another AWS account?
  - id: DescribeResourcePolicy
    intent: Get a workspace's resource-based policy
    question: What permissions are granted to other accounts on my Prometheus workspace?
  - id: DeleteResourcePolicy
    intent: Remove a workspace's resource-based policy
    question: How do I revoke all external access to a Prometheus workspace?
  phrasing_ops: 3
  slug: amazon-managed-prometheus-policy-api
- baseURL: https://aps.{region}.amazonaws.com
  baseurl_source: declared
  description: The Managed Prometheus Scrapers API from Amazon Managed Service for Prometheus — 2 operation(s) for managed prometheus scrapers.
  name: Amazon Managed Service for Prometheus Managed Prometheus Scrapers API
  phrasing_intents:
  - id: CreateScraper
    intent: Create a scraper to collect Prometheus metrics
    question: How do I collect metrics from an EKS cluster into a workspace?
  - id: ListScrapers
    intent: List scrapers in my account
    question: Which scrapers are collecting metrics in my account?
  - id: DescribeScraper
    intent: Describe a scraper
    question: What source and destination does a scraper use?
  - id: UpdateScraper
    intent: Update a scraper's configuration
    question: Can I change the scrape frequency of an existing scraper?
  - id: DeleteScraper
    intent: Delete a scraper
    question: How do I stop a scraper from collecting metrics?
  phrasing_ops: 5
  slug: amazon-managed-prometheus-scrapers-api
artifact_total: 312
collections:
- collection_type: postman
  name: Amazon Prometheus Service Tags API
  slug: postman-amazon-managed-prometheus-tags-api
- collection_type: postman
  name: Amazon Prometheus Service Tags Workspaces API
  slug: postman-amazon-managed-prometheus-workspaces-api
- collection_type: open
  name: Amazon Prometheus Service Tags API
  slug: open-amazon-managed-prometheus-tags-api
- collection_type: open
  name: Amazon Prometheus Service Tags Workspaces API
  slug: open-amazon-managed-prometheus-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/rules/amazon-managed-prometheus-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-prometheus-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/rules/amazon-managed-prometheus-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-prometheus-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/rules/amazon-managed-prometheus-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-managed-prometheus-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/vocabulary/amazon-managed-prometheus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-prometheus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/data-model/amazon-managed-prometheus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-managed-prometheus-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-prometheus/cli/amazon-managed-prometheus-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-managed-prometheus-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-prometheus/changelog/amazon-managed-prometheus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-managed-prometheus-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/conventions/amazon-managed-prometheus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-managed-prometheus-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/conventions/amazon-managed-prometheus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-managed-prometheus-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/errors/amazon-managed-prometheus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-managed-prometheus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/conformance/amazon-managed-prometheus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-managed-prometheus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-prometheus/llms/amazon-managed-prometheus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-managed-prometheus-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-managed-prometheus/mcp/amazon-managed-prometheus-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-managed-prometheus-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-managed-prometheus/mcp/amazon-managed-prometheus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-managed-prometheus-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-prometheus/well-known/amazon-managed-prometheus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-managed-prometheus-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-managed-prometheus/well-known/amazon-managed-prometheus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-managed-prometheus-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-prometheus/hosts/amazon-managed-prometheus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-managed-prometheus-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-prometheus/vendors/amazon-managed-prometheus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-managed-prometheus-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-prometheus/packages/amazon-managed-prometheus-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-managed-prometheus-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-managed-prometheus/packages/amazon-managed-prometheus-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-managed-prometheus-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-prometheus/plans/amazon-managed-prometheus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-managed-prometheus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-managed-prometheus/rate-limits/amazon-managed-prometheus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-managed-prometheus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-prometheus/finops/amazon-managed-prometheus-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-managed-prometheus-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-prometheus/capabilities/amazon-managed-prometheus-capability-edges.yml
  title: Amazon Managed Service for Prometheus Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-managed-prometheus-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/prometheus/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-managed-service-for-prometheus/overview
- group: agent
  href: https://artifacts.apis.io/amazon-managed-prometheus/agentic-access/amazon-managed-prometheus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-managed-prometheus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-prometheus/security/amazon-managed-prometheus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-managed-prometheus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-prometheus/security/amazon-managed-prometheus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-managed-prometheus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-prometheus/security/amazon-managed-prometheus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-managed-prometheus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-managed-prometheus/authentication/amazon-managed-prometheus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-managed-prometheus-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/prometheus/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/prometheus/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mt/tag/amazon-managed-service-for-prometheus/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/prometheus/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/rules/amazon-managed-prometheus-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-managed-prometheus-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-managed-prometheus/vocabulary/amazon-managed-prometheus-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-managed-prometheus-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-managed-prometheus/terms/amazon-managed-prometheus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-managed-prometheus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-managed-prometheus/compliance/amazon-managed-prometheus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-managed-prometheus-compliance.yml
created: '2026-03-16'
description: Amazon Managed Service for Prometheus is a serverless, Prometheus-compatible monitoring service for container metrics. It automatically scales as your monitoring needs increase, works with open-source tools, and integrates with Amazon EKS and other container environments. The service provides fully managed workspaces, alert manager definitions, and rule group namespaces for Prometheus-compatible monitoring at scale.
examples:
- key_count: 0
  name: Amazon Managed Service for Prometheus Access Denied Exception Example
  slug: amazon-managed-prometheus-access-denied-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Alert Manager Definition Data Example
  slug: amazon-managed-prometheus-alert-manager-definition-data-example
- key_count: 4
  name: Amazon Managed Service for Prometheus Alert Manager Definition Description Example
  slug: amazon-managed-prometheus-alert-manager-definition-description-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Alert Manager Definition Status Code Example
  slug: amazon-managed-prometheus-alert-manager-definition-status-code-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Alert Manager Definition Status Example
  slug: amazon-managed-prometheus-alert-manager-definition-status-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Conflict Exception Example
  slug: amazon-managed-prometheus-conflict-exception-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Create Alert Manager Definition Request Example
  slug: amazon-managed-prometheus-create-alert-manager-definition-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Create Alert Manager Definition Response Example
  slug: amazon-managed-prometheus-create-alert-manager-definition-response-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Create Logging Configuration Request Example
  slug: amazon-managed-prometheus-create-logging-configuration-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Create Logging Configuration Response Example
  slug: amazon-managed-prometheus-create-logging-configuration-response-example
- key_count: 4
  name: Amazon Managed Service for Prometheus Create Rule Groups Namespace Request Example
  slug: amazon-managed-prometheus-create-rule-groups-namespace-request-example
- key_count: 4
  name: Amazon Managed Service for Prometheus Create Rule Groups Namespace Response Example
  slug: amazon-managed-prometheus-create-rule-groups-namespace-response-example
- key_count: 3
  name: Amazon Managed Service for Prometheus Create Workspace Request Example
  slug: amazon-managed-prometheus-create-workspace-request-example
- key_count: 4
  name: Amazon Managed Service for Prometheus Create Workspace Response Example
  slug: amazon-managed-prometheus-create-workspace-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Delete Alert Manager Definition Request Example
  slug: amazon-managed-prometheus-delete-alert-manager-definition-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Delete Logging Configuration Request Example
  slug: amazon-managed-prometheus-delete-logging-configuration-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Delete Rule Groups Namespace Request Example
  slug: amazon-managed-prometheus-delete-rule-groups-namespace-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Delete Workspace Request Example
  slug: amazon-managed-prometheus-delete-workspace-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Describe Alert Manager Definition Request Example
  slug: amazon-managed-prometheus-describe-alert-manager-definition-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Describe Alert Manager Definition Response Example
  slug: amazon-managed-prometheus-describe-alert-manager-definition-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Describe Logging Configuration Request Example
  slug: amazon-managed-prometheus-describe-logging-configuration-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Describe Logging Configuration Response Example
  slug: amazon-managed-prometheus-describe-logging-configuration-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Describe Rule Groups Namespace Request Example
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Describe Rule Groups Namespace Response Example
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Describe Workspace Request Example
  slug: amazon-managed-prometheus-describe-workspace-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Describe Workspace Response Example
  slug: amazon-managed-prometheus-describe-workspace-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Idempotency Token Example
  slug: amazon-managed-prometheus-idempotency-token-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Internal Server Exception Example
  slug: amazon-managed-prometheus-internal-server-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Request Example
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Request Max Results Integer Example
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request-max-results-integer-example
- key_count: 2
  name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Response Example
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus List Tags For Resource Request Example
  slug: amazon-managed-prometheus-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus List Tags For Resource Response Example
  slug: amazon-managed-prometheus-list-tags-for-resource-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus List Workspaces Request Example
  slug: amazon-managed-prometheus-list-workspaces-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus List Workspaces Request Max Results Integer Example
  slug: amazon-managed-prometheus-list-workspaces-request-max-results-integer-example
- key_count: 2
  name: Amazon Managed Service for Prometheus List Workspaces Response Example
  slug: amazon-managed-prometheus-list-workspaces-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Log Group Arn Example
  slug: amazon-managed-prometheus-log-group-arn-example
- key_count: 5
  name: Amazon Managed Service for Prometheus Logging Configuration Metadata Example
  slug: amazon-managed-prometheus-logging-configuration-metadata-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Logging Configuration Status Code Example
  slug: amazon-managed-prometheus-logging-configuration-status-code-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Logging Configuration Status Example
  slug: amazon-managed-prometheus-logging-configuration-status-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Pagination Token Example
  slug: amazon-managed-prometheus-pagination-token-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Put Alert Manager Definition Request Example
  slug: amazon-managed-prometheus-put-alert-manager-definition-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Put Alert Manager Definition Response Example
  slug: amazon-managed-prometheus-put-alert-manager-definition-response-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Put Rule Groups Namespace Request Example
  slug: amazon-managed-prometheus-put-rule-groups-namespace-request-example
- key_count: 4
  name: Amazon Managed Service for Prometheus Put Rule Groups Namespace Response Example
  slug: amazon-managed-prometheus-put-rule-groups-namespace-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Resource Not Found Exception Example
  slug: amazon-managed-prometheus-resource-not-found-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Arn Example
  slug: amazon-managed-prometheus-rule-groups-namespace-arn-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Data Example
  slug: amazon-managed-prometheus-rule-groups-namespace-data-example
- key_count: 7
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Description Example
  slug: amazon-managed-prometheus-rule-groups-namespace-description-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Name Example
  slug: amazon-managed-prometheus-rule-groups-namespace-name-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Status Code Example
  slug: amazon-managed-prometheus-rule-groups-namespace-status-code-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Status Example
  slug: amazon-managed-prometheus-rule-groups-namespace-status-example
- key_count: 6
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Summary Example
  slug: amazon-managed-prometheus-rule-groups-namespace-summary-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Rule Groups Namespace Summary List Example
  slug: amazon-managed-prometheus-rule-groups-namespace-summary-list-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Service Quota Exceeded Exception Example
  slug: amazon-managed-prometheus-service-quota-exceeded-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus String Example
  slug: amazon-managed-prometheus-string-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Tag Key Example
  slug: amazon-managed-prometheus-tag-key-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Tag Keys Example
  slug: amazon-managed-prometheus-tag-keys-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Tag Map Example
  slug: amazon-managed-prometheus-tag-map-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Tag Resource Request Example
  slug: amazon-managed-prometheus-tag-resource-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Tag Resource Response Example
  slug: amazon-managed-prometheus-tag-resource-response-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Tag Value Example
  slug: amazon-managed-prometheus-tag-value-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Throttling Exception Example
  slug: amazon-managed-prometheus-throttling-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Timestamp Example
  slug: amazon-managed-prometheus-timestamp-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Untag Resource Request Example
  slug: amazon-managed-prometheus-untag-resource-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Untag Resource Response Example
  slug: amazon-managed-prometheus-untag-resource-response-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Update Logging Configuration Request Example
  slug: amazon-managed-prometheus-update-logging-configuration-request-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Update Logging Configuration Response Example
  slug: amazon-managed-prometheus-update-logging-configuration-response-example
- key_count: 2
  name: Amazon Managed Service for Prometheus Update Workspace Alias Request Example
  slug: amazon-managed-prometheus-update-workspace-alias-request-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Uri Example
  slug: amazon-managed-prometheus-uri-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Validation Exception Example
  slug: amazon-managed-prometheus-validation-exception-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Workspace Alias Example
  slug: amazon-managed-prometheus-workspace-alias-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Workspace Arn Example
  slug: amazon-managed-prometheus-workspace-arn-example
- key_count: 7
  name: Amazon Managed Service for Prometheus Workspace Description Example
  slug: amazon-managed-prometheus-workspace-description-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Workspace Id Example
  slug: amazon-managed-prometheus-workspace-id-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Workspace Status Code Example
  slug: amazon-managed-prometheus-workspace-status-code-example
- key_count: 1
  name: Amazon Managed Service for Prometheus Workspace Status Example
  slug: amazon-managed-prometheus-workspace-status-example
- key_count: 6
  name: Amazon Managed Service for Prometheus Workspace Summary Example
  slug: amazon-managed-prometheus-workspace-summary-example
- key_count: 0
  name: Amazon Managed Service for Prometheus Workspace Summary List Example
  slug: amazon-managed-prometheus-workspace-summary-list-example
features:
- description: Run Prometheus-compatible monitoring without managing servers, scaling, or high availability.
  name: Serverless Prometheus
- description: Configure Prometheus AlertManager rules for routing, grouping, and suppressing alerts.
  name: Alert Manager Definitions
- description: Define and manage Prometheus recording and alerting rules organized in namespaces.
  name: Rule Groups Namespaces
- description: Create managed scrapers to automatically collect metrics from Amazon EKS clusters.
  name: Managed Scrapers
- description: Configure logging for Prometheus workspaces to capture operational events.
  name: Logging Configuration
- description: Use standard Prometheus remote write and query APIs with existing tooling and clients.
  name: Prometheus-Compatible APIs
finops:
- has_sources: true
  method: derived
  name: Amazon Managed Service for Prometheus Finops
  primary_unit: billion query samples processed
  service_category: ''
  slug: amazon-managed-prometheus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-managed-prometheus.png
integrations:
- description: Collect metrics from EKS clusters using managed scrapers and Prometheus remote write.
  name: Amazon EKS
- description: Visualize Prometheus metrics in Grafana dashboards using AMP as a data source.
  name: Amazon Managed Grafana
- description: Use ADOT collectors to send metrics to AMP workspaces via remote write.
  name: AWS Distro for OpenTelemetry
- description: Forward Prometheus alerts and metrics to CloudWatch for cross-service monitoring.
  name: Amazon CloudWatch
- description: Use native Prometheus Alertmanager configuration for alert routing and notification.
  name: Prometheus Alertmanager
json_schemas:
- name: AccessDeniedException
  property_count: 0
  slug: amazon-managed-prometheus-access-denied-exception
- name: AlertManagerDefinitionData
  property_count: 0
  slug: amazon-managed-prometheus-alert-manager-definition-data
- name: AlertManagerDefinitionDescription
  property_count: 4
  slug: amazon-managed-prometheus-alert-manager-definition-description
- name: AlertManagerDefinitionStatusCode
  property_count: 0
  slug: amazon-managed-prometheus-alert-manager-definition-status-code
- name: AlertManagerDefinitionStatus
  property_count: 2
  slug: amazon-managed-prometheus-alert-manager-definition-status
- name: ConflictException
  property_count: 0
  slug: amazon-managed-prometheus-conflict-exception
- name: CreateAlertManagerDefinitionRequest
  property_count: 2
  slug: amazon-managed-prometheus-create-alert-manager-definition-request
- name: CreateAlertManagerDefinitionResponse
  property_count: 1
  slug: amazon-managed-prometheus-create-alert-manager-definition-response
- name: CreateAnomalyDetectorRequest
  property_count: 8
  slug: amazon-managed-prometheus-create-anomaly-detector-request
- name: CreateAnomalyDetectorResponse
  property_count: 4
  slug: amazon-managed-prometheus-create-anomaly-detector-response
- name: CreateLoggingConfigurationRequest
  property_count: 2
  slug: amazon-managed-prometheus-create-logging-configuration-request
- name: CreateLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-create-logging-configuration-response
- name: CreateQueryLoggingConfigurationRequest
  property_count: 3
  slug: amazon-managed-prometheus-create-query-logging-configuration-request
- name: CreateQueryLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-create-query-logging-configuration-response
- name: CreateRuleGroupsNamespaceRequest
  property_count: 4
  slug: amazon-managed-prometheus-create-rule-groups-namespace-request
- name: CreateRuleGroupsNamespaceResponse
  property_count: 4
  slug: amazon-managed-prometheus-create-rule-groups-namespace-response
- name: CreateScraperRequest
  property_count: 8
  slug: amazon-managed-prometheus-create-scraper-request
- name: CreateScraperResponse
  property_count: 4
  slug: amazon-managed-prometheus-create-scraper-response
- name: CreateWorkspaceRequest
  property_count: 3
  slug: amazon-managed-prometheus-create-workspace-request
- name: CreateWorkspaceResponse
  property_count: 4
  slug: amazon-managed-prometheus-create-workspace-response
- name: DeleteAlertManagerDefinitionRequest
  property_count: 0
  slug: amazon-managed-prometheus-delete-alert-manager-definition-request
- name: DeleteAnomalyDetectorRequest
  property_count: 3
  slug: amazon-managed-prometheus-delete-anomaly-detector-request
- name: DeleteLoggingConfigurationRequest
  property_count: 0
  slug: amazon-managed-prometheus-delete-logging-configuration-request
- name: DeleteQueryLoggingConfigurationRequest
  property_count: 2
  slug: amazon-managed-prometheus-delete-query-logging-configuration-request
- name: DeleteResourcePolicyRequest
  property_count: 3
  slug: amazon-managed-prometheus-delete-resource-policy-request
- name: DeleteRuleGroupsNamespaceRequest
  property_count: 0
  slug: amazon-managed-prometheus-delete-rule-groups-namespace-request
- name: DeleteScraperLoggingConfigurationRequest
  property_count: 2
  slug: amazon-managed-prometheus-delete-scraper-logging-configuration-request
- name: DeleteWorkspaceRequest
  property_count: 0
  slug: amazon-managed-prometheus-delete-workspace-request
- name: DescribeAlertManagerDefinitionRequest
  property_count: 0
  slug: amazon-managed-prometheus-describe-alert-manager-definition-request
- name: DescribeAlertManagerDefinitionResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-alert-manager-definition-response
- name: DescribeLoggingConfigurationRequest
  property_count: 0
  slug: amazon-managed-prometheus-describe-logging-configuration-request
- name: DescribeLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-logging-configuration-response
- name: DescribeQueryLoggingConfigurationRequest
  property_count: 1
  slug: amazon-managed-prometheus-describe-query-logging-configuration-request
- name: DescribeQueryLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-query-logging-configuration-response
- name: DescribeResourcePolicyRequest
  property_count: 1
  slug: amazon-managed-prometheus-describe-resource-policy-request
- name: DescribeResourcePolicyResponse
  property_count: 3
  slug: amazon-managed-prometheus-describe-resource-policy-response
- name: DescribeRuleGroupsNamespaceRequest
  property_count: 0
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-request
- name: DescribeRuleGroupsNamespaceResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-response
- name: DescribeScraperLoggingConfigurationRequest
  property_count: 1
  slug: amazon-managed-prometheus-describe-scraper-logging-configuration-request
- name: DescribeScraperLoggingConfigurationResponse
  property_count: 5
  slug: amazon-managed-prometheus-describe-scraper-logging-configuration-response
- name: DescribeWorkspaceConfigurationRequest
  property_count: 1
  slug: amazon-managed-prometheus-describe-workspace-configuration-request
- name: DescribeWorkspaceConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-workspace-configuration-response
- name: DescribeWorkspaceRequest
  property_count: 0
  slug: amazon-managed-prometheus-describe-workspace-request
- name: DescribeWorkspaceResponse
  property_count: 1
  slug: amazon-managed-prometheus-describe-workspace-response
- name: GetDefaultScraperConfigurationRequest
  property_count: 0
  slug: amazon-managed-prometheus-get-default-scraper-configuration-request
- name: GetDefaultScraperConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-get-default-scraper-configuration-response
- name: IdempotencyToken
  property_count: 0
  slug: amazon-managed-prometheus-idempotency-token
- name: InternalServerException
  property_count: 0
  slug: amazon-managed-prometheus-internal-server-exception
- name: ListAnomalyDetectorsRequest
  property_count: 4
  slug: amazon-managed-prometheus-list-anomaly-detectors-request
- name: ListRuleGroupsNamespacesRequestMaxResultsInteger
  property_count: 0
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request-max-results-integer
- name: ListRuleGroupsNamespacesRequest
  property_count: 0
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request
- name: ListRuleGroupsNamespacesResponse
  property_count: 2
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-response
- name: ListScrapersRequest
  property_count: 3
  slug: amazon-managed-prometheus-list-scrapers-request
- name: ListScrapersResponse
  property_count: 2
  slug: amazon-managed-prometheus-list-scrapers-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-managed-prometheus-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-managed-prometheus-list-tags-for-resource-response
- name: ListWorkspacesRequestMaxResultsInteger
  property_count: 0
  slug: amazon-managed-prometheus-list-workspaces-request-max-results-integer
- name: ListWorkspacesRequest
  property_count: 0
  slug: amazon-managed-prometheus-list-workspaces-request
- name: ListWorkspacesResponse
  property_count: 2
  slug: amazon-managed-prometheus-list-workspaces-response
- name: LogGroupArn
  property_count: 0
  slug: amazon-managed-prometheus-log-group-arn
- name: LoggingConfigurationMetadata
  property_count: 5
  slug: amazon-managed-prometheus-logging-configuration-metadata
- name: LoggingConfigurationStatusCode
  property_count: 0
  slug: amazon-managed-prometheus-logging-configuration-status-code
- name: LoggingConfigurationStatus
  property_count: 2
  slug: amazon-managed-prometheus-logging-configuration-status
- name: PaginationToken
  property_count: 0
  slug: amazon-managed-prometheus-pagination-token
- name: PutAlertManagerDefinitionRequest
  property_count: 2
  slug: amazon-managed-prometheus-put-alert-manager-definition-request
- name: PutAlertManagerDefinitionResponse
  property_count: 1
  slug: amazon-managed-prometheus-put-alert-manager-definition-response
- name: PutAnomalyDetectorRequest
  property_count: 7
  slug: amazon-managed-prometheus-put-anomaly-detector-request
- name: PutAnomalyDetectorResponse
  property_count: 4
  slug: amazon-managed-prometheus-put-anomaly-detector-response
- name: PutResourcePolicyRequest
  property_count: 4
  slug: amazon-managed-prometheus-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 2
  slug: amazon-managed-prometheus-put-resource-policy-response
- name: PutRuleGroupsNamespaceRequest
  property_count: 2
  slug: amazon-managed-prometheus-put-rule-groups-namespace-request
- name: PutRuleGroupsNamespaceResponse
  property_count: 4
  slug: amazon-managed-prometheus-put-rule-groups-namespace-response
- name: ResourceNotFoundException
  property_count: 0
  slug: amazon-managed-prometheus-resource-not-found-exception
- name: RuleGroupsNamespaceArn
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-arn
- name: RuleGroupsNamespaceData
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-data
- name: RuleGroupsNamespaceDescription
  property_count: 7
  slug: amazon-managed-prometheus-rule-groups-namespace-description
- name: RuleGroupsNamespaceName
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-name
- name: RuleGroupsNamespaceStatusCode
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-status-code
- name: RuleGroupsNamespaceStatus
  property_count: 2
  slug: amazon-managed-prometheus-rule-groups-namespace-status
- name: RuleGroupsNamespaceSummaryList
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-summary-list
- name: RuleGroupsNamespaceSummary
  property_count: 6
  slug: amazon-managed-prometheus-rule-groups-namespace-summary
- name: ServiceQuotaExceededException
  property_count: 0
  slug: amazon-managed-prometheus-service-quota-exceeded-exception
- name: String
  property_count: 0
  slug: amazon-managed-prometheus-string
- name: TagKey
  property_count: 0
  slug: amazon-managed-prometheus-tag-key
- name: TagKeys
  property_count: 0
  slug: amazon-managed-prometheus-tag-keys
- name: TagMap
  property_count: 0
  slug: amazon-managed-prometheus-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: amazon-managed-prometheus-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-managed-prometheus-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-managed-prometheus-tag-value
- name: ThrottlingException
  property_count: 0
  slug: amazon-managed-prometheus-throttling-exception
- name: Timestamp
  property_count: 0
  slug: amazon-managed-prometheus-timestamp
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-managed-prometheus-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-managed-prometheus-untag-resource-response
- name: UpdateLoggingConfigurationRequest
  property_count: 2
  slug: amazon-managed-prometheus-update-logging-configuration-request
- name: UpdateLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-update-logging-configuration-response
- name: UpdateQueryLoggingConfigurationRequest
  property_count: 3
  slug: amazon-managed-prometheus-update-query-logging-configuration-request
- name: UpdateScraperLoggingConfigurationRequest
  property_count: 3
  slug: amazon-managed-prometheus-update-scraper-logging-configuration-request
- name: UpdateScraperLoggingConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-update-scraper-logging-configuration-response
- name: UpdateScraperRequest
  property_count: 7
  slug: amazon-managed-prometheus-update-scraper-request
- name: UpdateScraperResponse
  property_count: 4
  slug: amazon-managed-prometheus-update-scraper-response
- name: UpdateWorkspaceAliasRequest
  property_count: 2
  slug: amazon-managed-prometheus-update-workspace-alias-request
- name: UpdateWorkspaceConfigurationRequest
  property_count: 6
  slug: amazon-managed-prometheus-update-workspace-configuration-request
- name: UpdateWorkspaceConfigurationResponse
  property_count: 1
  slug: amazon-managed-prometheus-update-workspace-configuration-response
- name: Uri
  property_count: 0
  slug: amazon-managed-prometheus-uri
- name: ValidationException
  property_count: 0
  slug: amazon-managed-prometheus-validation-exception
- name: WorkspaceAlias
  property_count: 0
  slug: amazon-managed-prometheus-workspace-alias
- name: WorkspaceArn
  property_count: 0
  slug: amazon-managed-prometheus-workspace-arn
- name: WorkspaceDescription
  property_count: 7
  slug: amazon-managed-prometheus-workspace-description
- name: WorkspaceId
  property_count: 0
  slug: amazon-managed-prometheus-workspace-id
- name: WorkspaceStatusCode
  property_count: 0
  slug: amazon-managed-prometheus-workspace-status-code
- name: WorkspaceStatus
  property_count: 1
  slug: amazon-managed-prometheus-workspace-status
- name: WorkspaceSummaryList
  property_count: 0
  slug: amazon-managed-prometheus-workspace-summary-list
- name: WorkspaceSummary
  property_count: 6
  slug: amazon-managed-prometheus-workspace-summary
json_structures:
- name: Amazon Managed Service for Prometheus Access Denied Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-access-denied-exception-structure
- name: Amazon Managed Service for Prometheus Alert Manager Definition Data Structure
  property_count: 0
  slug: amazon-managed-prometheus-alert-manager-definition-data-structure
- name: Amazon Managed Service for Prometheus Alert Manager Definition Description Structure
  property_count: 4
  slug: amazon-managed-prometheus-alert-manager-definition-description-structure
- name: Amazon Managed Service for Prometheus Alert Manager Definition Status Code Structure
  property_count: 0
  slug: amazon-managed-prometheus-alert-manager-definition-status-code-structure
- name: Amazon Managed Service for Prometheus Alert Manager Definition Status Structure
  property_count: 2
  slug: amazon-managed-prometheus-alert-manager-definition-status-structure
- name: Amazon Managed Service for Prometheus Conflict Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-conflict-exception-structure
- name: Amazon Managed Service for Prometheus Create Alert Manager Definition Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-create-alert-manager-definition-request-structure
- name: Amazon Managed Service for Prometheus Create Alert Manager Definition Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-create-alert-manager-definition-response-structure
- name: Amazon Managed Service for Prometheus Create Logging Configuration Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-create-logging-configuration-request-structure
- name: Amazon Managed Service for Prometheus Create Logging Configuration Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-create-logging-configuration-response-structure
- name: Amazon Managed Service for Prometheus Create Rule Groups Namespace Request Structure
  property_count: 4
  slug: amazon-managed-prometheus-create-rule-groups-namespace-request-structure
- name: Amazon Managed Service for Prometheus Create Rule Groups Namespace Response Structure
  property_count: 4
  slug: amazon-managed-prometheus-create-rule-groups-namespace-response-structure
- name: Amazon Managed Service for Prometheus Create Workspace Request Structure
  property_count: 3
  slug: amazon-managed-prometheus-create-workspace-request-structure
- name: Amazon Managed Service for Prometheus Create Workspace Response Structure
  property_count: 4
  slug: amazon-managed-prometheus-create-workspace-response-structure
- name: Amazon Managed Service for Prometheus Delete Alert Manager Definition Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-delete-alert-manager-definition-request-structure
- name: Amazon Managed Service for Prometheus Delete Logging Configuration Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-delete-logging-configuration-request-structure
- name: Amazon Managed Service for Prometheus Delete Rule Groups Namespace Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-delete-rule-groups-namespace-request-structure
- name: Amazon Managed Service for Prometheus Delete Workspace Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-delete-workspace-request-structure
- name: Amazon Managed Service for Prometheus Describe Alert Manager Definition Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-describe-alert-manager-definition-request-structure
- name: Amazon Managed Service for Prometheus Describe Alert Manager Definition Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-describe-alert-manager-definition-response-structure
- name: Amazon Managed Service for Prometheus Describe Logging Configuration Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-describe-logging-configuration-request-structure
- name: Amazon Managed Service for Prometheus Describe Logging Configuration Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-describe-logging-configuration-response-structure
- name: Amazon Managed Service for Prometheus Describe Rule Groups Namespace Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-request-structure
- name: Amazon Managed Service for Prometheus Describe Rule Groups Namespace Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-describe-rule-groups-namespace-response-structure
- name: Amazon Managed Service for Prometheus Describe Workspace Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-describe-workspace-request-structure
- name: Amazon Managed Service for Prometheus Describe Workspace Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-describe-workspace-response-structure
- name: Amazon Managed Service for Prometheus Idempotency Token Structure
  property_count: 0
  slug: amazon-managed-prometheus-idempotency-token-structure
- name: Amazon Managed Service for Prometheus Internal Server Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-internal-server-exception-structure
- name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Request Max Results Integer Structure
  property_count: 0
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request-max-results-integer-structure
- name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-request-structure
- name: Amazon Managed Service for Prometheus List Rule Groups Namespaces Response Structure
  property_count: 2
  slug: amazon-managed-prometheus-list-rule-groups-namespaces-response-structure
- name: Amazon Managed Service for Prometheus List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-list-tags-for-resource-request-structure
- name: Amazon Managed Service for Prometheus List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-list-tags-for-resource-response-structure
- name: Amazon Managed Service for Prometheus List Workspaces Request Max Results Integer Structure
  property_count: 0
  slug: amazon-managed-prometheus-list-workspaces-request-max-results-integer-structure
- name: Amazon Managed Service for Prometheus List Workspaces Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-list-workspaces-request-structure
- name: Amazon Managed Service for Prometheus List Workspaces Response Structure
  property_count: 2
  slug: amazon-managed-prometheus-list-workspaces-response-structure
- name: Amazon Managed Service for Prometheus Log Group Arn Structure
  property_count: 0
  slug: amazon-managed-prometheus-log-group-arn-structure
- name: Amazon Managed Service for Prometheus Logging Configuration Metadata Structure
  property_count: 5
  slug: amazon-managed-prometheus-logging-configuration-metadata-structure
- name: Amazon Managed Service for Prometheus Logging Configuration Status Code Structure
  property_count: 0
  slug: amazon-managed-prometheus-logging-configuration-status-code-structure
- name: Amazon Managed Service for Prometheus Logging Configuration Status Structure
  property_count: 2
  slug: amazon-managed-prometheus-logging-configuration-status-structure
- name: Amazon Managed Service for Prometheus Pagination Token Structure
  property_count: 0
  slug: amazon-managed-prometheus-pagination-token-structure
- name: Amazon Managed Service for Prometheus Put Alert Manager Definition Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-put-alert-manager-definition-request-structure
- name: Amazon Managed Service for Prometheus Put Alert Manager Definition Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-put-alert-manager-definition-response-structure
- name: Amazon Managed Service for Prometheus Put Rule Groups Namespace Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-put-rule-groups-namespace-request-structure
- name: Amazon Managed Service for Prometheus Put Rule Groups Namespace Response Structure
  property_count: 4
  slug: amazon-managed-prometheus-put-rule-groups-namespace-response-structure
- name: Amazon Managed Service for Prometheus Resource Not Found Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-resource-not-found-exception-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Arn Structure
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-arn-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Data Structure
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-data-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Description Structure
  property_count: 7
  slug: amazon-managed-prometheus-rule-groups-namespace-description-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Name Structure
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-name-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Status Code Structure
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-status-code-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Status Structure
  property_count: 2
  slug: amazon-managed-prometheus-rule-groups-namespace-status-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Summary List Structure
  property_count: 0
  slug: amazon-managed-prometheus-rule-groups-namespace-summary-list-structure
- name: Amazon Managed Service for Prometheus Rule Groups Namespace Summary Structure
  property_count: 6
  slug: amazon-managed-prometheus-rule-groups-namespace-summary-structure
- name: Amazon Managed Service for Prometheus Service Quota Exceeded Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-service-quota-exceeded-exception-structure
- name: Amazon Managed Service for Prometheus String Structure
  property_count: 0
  slug: amazon-managed-prometheus-string-structure
- name: Amazon Managed Service for Prometheus Tag Key Structure
  property_count: 0
  slug: amazon-managed-prometheus-tag-key-structure
- name: Amazon Managed Service for Prometheus Tag Keys Structure
  property_count: 0
  slug: amazon-managed-prometheus-tag-keys-structure
- name: Amazon Managed Service for Prometheus Tag Map Structure
  property_count: 0
  slug: amazon-managed-prometheus-tag-map-structure
- name: Amazon Managed Service for Prometheus Tag Resource Request Structure
  property_count: 1
  slug: amazon-managed-prometheus-tag-resource-request-structure
- name: Amazon Managed Service for Prometheus Tag Resource Response Structure
  property_count: 0
  slug: amazon-managed-prometheus-tag-resource-response-structure
- name: Amazon Managed Service for Prometheus Tag Value Structure
  property_count: 0
  slug: amazon-managed-prometheus-tag-value-structure
- name: Amazon Managed Service for Prometheus Throttling Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-throttling-exception-structure
- name: Amazon Managed Service for Prometheus Timestamp Structure
  property_count: 0
  slug: amazon-managed-prometheus-timestamp-structure
- name: Amazon Managed Service for Prometheus Untag Resource Request Structure
  property_count: 0
  slug: amazon-managed-prometheus-untag-resource-request-structure
- name: Amazon Managed Service for Prometheus Untag Resource Response Structure
  property_count: 0
  slug: amazon-managed-prometheus-untag-resource-response-structure
- name: Amazon Managed Service for Prometheus Update Logging Configuration Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-update-logging-configuration-request-structure
- name: Amazon Managed Service for Prometheus Update Logging Configuration Response Structure
  property_count: 1
  slug: amazon-managed-prometheus-update-logging-configuration-response-structure
- name: Amazon Managed Service for Prometheus Update Workspace Alias Request Structure
  property_count: 2
  slug: amazon-managed-prometheus-update-workspace-alias-request-structure
- name: Amazon Managed Service for Prometheus Uri Structure
  property_count: 0
  slug: amazon-managed-prometheus-uri-structure
- name: Amazon Managed Service for Prometheus Validation Exception Structure
  property_count: 0
  slug: amazon-managed-prometheus-validation-exception-structure
- name: Amazon Managed Service for Prometheus Workspace Alias Structure
  property_count: 0
  slug: amazon-managed-prometheus-workspace-alias-structure
- name: Amazon Managed Service for Prometheus Workspace Arn Structure
  property_count: 0
  slug: amazon-managed-prometheus-workspace-arn-structure
- name: Amazon Managed Service for Prometheus Workspace Description Structure
  property_count: 7
  slug: amazon-managed-prometheus-workspace-description-structure
- name: Amazon Managed Service for Prometheus Workspace Id Structure
  property_count: 0
  slug: amazon-managed-prometheus-workspace-id-structure
- name: Amazon Managed Service for Prometheus Workspace Status Code Structure
  property_count: 0
  slug: amazon-managed-prometheus-workspace-status-code-structure
- name: Amazon Managed Service for Prometheus Workspace Status Structure
  property_count: 1
  slug: amazon-managed-prometheus-workspace-status-structure
- name: Amazon Managed Service for Prometheus Workspace Summary List Structure
  property_count: 0
  slug: amazon-managed-prometheus-workspace-summary-list-structure
- name: Amazon Managed Service for Prometheus Workspace Summary Structure
  property_count: 6
  slug: amazon-managed-prometheus-workspace-summary-structure
jsonld:
- class_count: 48
  name: Amazon Managed Prometheus Context
  property_count: 21
  slug: amazon-managed-prometheus-context
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: Amazon Managed Service for Prometheus MCP server
  slug: amazon-managed-service-for-prometheus-mcp-server
modified: '2026-09-16'
name: Amazon Managed Service for Prometheus
nav: Providers
network: true
overview: 'Amazon Managed Service for Prometheus is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Tags API, Workspaces API, Managed Prometheus Anomalydetectors API, and 5 more. Tagged areas include Amazon Web Services, Containers, Monitoring, Observability, and Prometheus.


  The Amazon Managed Service for Prometheus catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Managed Service for Prometheus'' developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon Managed Service for Prometheus Plans Pricing
  plan_count: 5
  slug: amazon-managed-prometheus-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Amazon Managed Service for Prometheus Rate Limits
  slug: amazon-managed-prometheus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Managed Service for Prometheus — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-managed-prometheus-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Managed Service for Prometheus API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: amazon-managed-prometheus-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Managed Service for Prometheus API Rules
  rule_count: 22
  severity_counts:
    error: 7
    hint: 0
    info: 5
    warn: 10
  slug: amazon-managed-prometheus-spectral-rules
score:
  band: exemplar
  composite: 79.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 75.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.54
  coverage:
    artifact_dirs: 43
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 85.7
    developer_ergonomics: 73.3
    discoverability: 88.3
    operational_transparency: 71.4
  previous_composite: 79.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-managed-prometheus/amazon-managed-prometheus-2026-06-20T171735.png
security:
- kind: authentication
  name: Amazon Managed Service for Prometheus Authentication
  slug: amazon-managed-prometheus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Managed Service for Prometheus Domain Security
  slug: amazon-managed-prometheus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Managed Service for Prometheus Vulnerability Disclosure
  slug: amazon-managed-prometheus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Managed Service for Prometheus Trust Center
  slug: amazon-managed-prometheus-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-managed-prometheus
tags:
- Amazon Web Services
- Containers
- Monitoring
- Observability
- Prometheus
use_cases:
- description: Monitor EKS clusters and Kubernetes workloads with Prometheus metrics at any scale.
  name: Kubernetes Cluster Monitoring
- description: Collect and analyze container CPU, memory, and network metrics for performance optimization.
  name: Container Performance Metrics
- description: Monitor distributed microservices with Prometheus metrics and custom alert rules.
  name: Microservices Observability
- description: Track resource utilization trends over time for infrastructure capacity planning.
  name: Infrastructure Capacity Planning
- description: Define SLO-based alerting rules to monitor service level agreements in real time.
  name: SLA Monitoring
website: https://aws.amazon.com/prometheus/
---
