---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Sysdig Agentic Access
  operation_count: 43
  slug: sysdig-agentic-access
  summary_line: 43 operations · 20 acting
api_count: 2
apis:
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Audit trail of user and system activities
  name: Sysdig Activity Audit API
  phrasing_intents:
  - id: listSecureEvents
    intent: List runtime security policy violations
    question: Which runtime policy violations triggered security events in my cluster?
  - id: listActivityAudit
    intent: List user and system activity audit events
    question: Who changed policies or deleted resources in my account recently?
  phrasing_ops: 2
  slug: sysdig-activity-audit-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Manage monitoring alerts and alert notifications
  name: Sysdig Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List monitoring alerts
    question: Which monitoring alerts are configured for my team?
  - id: createAlert
    intent: Create a monitoring alert
    question: How do I create a new alert to watch for high CPU usage?
  - id: getAlert
    intent: Get a monitoring alert
    question: What conditions does a specific alert monitor?
  - id: updateAlert
    intent: Update a monitoring alert
    question: How do I change the conditions of an existing alert?
  - id: deleteAlert
    intent: Delete a monitoring alert
    question: How do I remove an alert I no longer need?
  phrasing_ops: 5
  slug: sysdig-alerts-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Compliance checks and reporting
  name: Sysdig Compliance API
  phrasing_intents:
  - id: listComplianceTasks
    intent: List compliance evaluation tasks
    question: Which compliance evaluation tasks have been run on my account?
  - id: getComplianceResults
    intent: Get results of a compliance task
    question: What did a specific compliance task find when it ran?
  phrasing_ops: 2
  slug: sysdig-compliance-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Create and manage monitoring dashboards
  name: Sysdig Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List monitoring dashboards
    question: Which dashboards exist in my Sysdig team?
  - id: createDashboard
    intent: Create a monitoring dashboard
    question: How do I create a new dashboard for my team?
  - id: getDashboard
    intent: Get a monitoring dashboard
    question: What does a specific dashboard contain?
  - id: updateDashboard
    intent: Update a monitoring dashboard
    question: How do I change an existing dashboard?
  - id: deleteDashboard
    intent: Delete a monitoring dashboard
    question: How do I remove a dashboard?
  phrasing_ops: 5
  slug: sysdig-dashboards-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Retrieve and create custom events
  name: Sysdig Events API
  phrasing_intents:
  - id: listEvents
    intent: List monitoring events
    question: What custom events and alerts have been recorded in Sysdig Monitor?
  - id: createEvent
    intent: Create a custom event
    question: How do I record a custom event in Sysdig Monitor?
  phrasing_ops: 2
  slug: sysdig-events-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Scan container images for vulnerabilities
  name: Sysdig Image Scanning API
  phrasing_intents:
  - id: scanImage
    intent: Scan a container image for vulnerabilities
    question: How do I trigger a vulnerability scan for a container image?
  - id: listScannedImages
    intent: List scanned container images
    question: Which container images have been scanned?
  phrasing_ops: 2
  slug: sysdig-image-scanning-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Query and retrieve metrics data
  name: Sysdig Metrics API
  phrasing_intents:
  - id: findMetrics
    intent: Search available metrics by name
    question: Which metrics are available to alert on?
  - id: getMetricDescriptors
    intent: Get descriptors for specified metrics
    question: What units and type are defined for a metric?
  phrasing_ops: 2
  slug: sysdig-metrics-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Configure notification channels for alerts
  name: Sysdig Notification Channels API
  phrasing_intents:
  - id: listNotificationChannels
    intent: List alert notification channels
    question: Which notification channels are set up for alert routing?
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I add a new channel for alert notifications?
  - id: getNotificationChannel
    intent: Get a notification channel
    question: What are the settings of one notification channel?
  - id: updateNotificationChannel
    intent: Update a notification channel
    question: How do I change the settings of an existing notification channel?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel I no longer use?
  phrasing_ops: 5
  slug: sysdig-notification-channels-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Manage runtime security policies
  name: Sysdig Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List runtime security policies
    question: What runtime security policies are configured in Sysdig Secure?
  - id: createPolicy
    intent: Create a runtime security policy
    question: How do I create a new runtime security policy?
  - id: getPolicy
    intent: Get a runtime security policy
    question: How do I view one runtime security policy?
  - id: updatePolicy
    intent: Update a runtime security policy
    question: How do I change an existing runtime security policy?
  - id: deletePolicy
    intent: Delete a runtime security policy
    question: How do I delete a runtime security policy?
  phrasing_ops: 5
  slug: sysdig-policies-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Manage Falco security rules
  name: Sysdig Rules API
  phrasing_intents:
  - id: listFalcoRules
    intent: List Falco security rules
    question: What custom Falco rules are defined in my Sysdig Secure account?
  - id: createFalcoRule
    intent: Create a custom Falco rule
    question: How do I add a new custom Falco rule to detect a specific runtime threat?
  - id: getFalcoRule
    intent: Get a Falco rule
    question: What does one specific Falco rule contain?
  - id: updateFalcoRule
    intent: Update a Falco rule
    question: How do I change an existing custom Falco rule?
  - id: deleteFalcoRule
    intent: Delete a Falco rule
    question: How do I remove a custom Falco rule?
  phrasing_ops: 5
  slug: sysdig-rules-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Software Bill of Materials management
  name: Sysdig SBOM API
  phrasing_intents:
  - id: getImageSBOM
    intent: Get an image's SBOM
    question: What does the SBOM for a container image look like?
  phrasing_ops: 1
  slug: sysdig-sbom-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Manage teams and team memberships
  name: Sysdig Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in the organization
    question: Which teams exist in my Sysdig organization?
  - id: createTeam
    intent: Create a new team
    question: How do I create a new team for a group of users?
  - id: getTeam
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Update an existing team
    question: How do I rename or change an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team we no longer use?
  phrasing_ops: 5
  slug: sysdig-teams-api
- baseURL: https://api.us1.sysdig.com
  baseurl_source: declared
  description: Manage vulnerability findings and scanning results
  name: Sysdig Vulnerabilities API
  phrasing_intents:
  - id: listVulnerabilityResults
    intent: List container image and host vulnerabilities
    question: Which container images and hosts have vulnerabilities?
  - id: getImageVulnerabilities
    intent: Get vulnerabilities for one container image
    question: What vulnerabilities does a specific container image have?
  phrasing_ops: 2
  slug: sysdig-vulnerabilities-api
arazzos:
- description: Create a custom Falco rule, then create a policy that references it.
  name: Sysdig Author Falco Rule and Attach to Policy
  slug: sysdig-author-falco-rule-and-attach-policy-workflow
- description: Discover a metric, confirm its descriptor, and create a dashboard for it.
  name: Sysdig Build Metric Dashboard
  slug: sysdig-build-metric-dashboard-workflow
- description: Read a source dashboard and create a copy of it under a new name.
  name: Sysdig Clone Dashboard
  slug: sysdig-clone-dashboard-workflow
- description: List compliance tasks, pick one, and pull its control results.
  name: Sysdig Compliance Task Results
  slug: sysdig-compliance-task-results-workflow
- description: Create a notification channel, then create an alert that routes to it.
  name: Sysdig Create Alert With Notification Channel
  slug: sysdig-create-alert-with-channel-workflow
- description: Create a runtime security policy then read it back to confirm it persisted.
  name: Sysdig Create Policy and Verify
  slug: sysdig-create-policy-and-verify-workflow
- description: List alerts, find one by name, and disable it via update.
  name: Sysdig Disable Alert
  slug: sysdig-disable-alert-workflow
- description: List secure runtime events, branch on a match, and pull the activity audit.
  name: Sysdig Investigate Secure Event
  slug: sysdig-investigate-secure-event-workflow
- description: Create a team, verify it, and scope a notification channel for it.
  name: Sysdig Provision Team
  slug: sysdig-provision-team-workflow
- description: Post a custom event to Monitor, then list events to confirm it landed.
  name: Sysdig Publish Event and Confirm
  slug: sysdig-publish-event-and-confirm-workflow
- description: Trigger an image scan, poll until analysis completes, then read findings.
  name: Sysdig Scan Image and Poll Results
  slug: sysdig-scan-image-and-poll-workflow
- description: List scanned images, pick the first, and pull its vulnerabilities and SBOM.
  name: Sysdig Scanned Image Inventory Review
  slug: sysdig-scanned-image-inventory-workflow
- description: List vulnerability results, drill into one image, and pull its SBOM.
  name: Sysdig Triage Image Vulnerabilities
  slug: sysdig-triage-image-vulnerabilities-workflow
artifact_total: 69
collections:
- collection_type: postman
  name: Sysdig Monitor Activity Audit API
  slug: postman-sysdig-activity-audit-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Alerts API
  slug: postman-sysdig-alerts-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Compliance API
  slug: postman-sysdig-compliance-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Dashboards API
  slug: postman-sysdig-dashboards-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Events API
  slug: postman-sysdig-events-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Image Scanning API
  slug: postman-sysdig-image-scanning-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Metrics API
  slug: postman-sysdig-metrics-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Notification Channels API
  slug: postman-sysdig-notification-channels-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Policies API
  slug: postman-sysdig-policies-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Rules API
  slug: postman-sysdig-rules-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit SBOM API
  slug: postman-sysdig-sbom-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Teams API
  slug: postman-sysdig-teams-api
- collection_type: postman
  name: Sysdig Monitor Activity Audit Vulnerabilities API
  slug: postman-sysdig-vulnerabilities-api
- collection_type: open
  name: Sysdig Monitor Activity Audit API
  slug: open-sysdig-activity-audit-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Alerts API
  slug: open-sysdig-alerts-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Compliance API
  slug: open-sysdig-compliance-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Dashboards API
  slug: open-sysdig-dashboards-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Events API
  slug: open-sysdig-events-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Image Scanning API
  slug: open-sysdig-image-scanning-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Metrics API
  slug: open-sysdig-metrics-api
- collection_type: open
  name: Sysdig Monitor API
  slug: open-sysdig-monitor
- collection_type: open
  name: Sysdig Monitor Activity Audit Notification Channels API
  slug: open-sysdig-notification-channels-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Policies API
  slug: open-sysdig-policies-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Rules API
  slug: open-sysdig-rules-api
- collection_type: open
  name: Sysdig Monitor Activity Audit SBOM API
  slug: open-sysdig-sbom-api
- collection_type: open
  name: Sysdig Secure API
  slug: open-sysdig-secure
- collection_type: open
  name: Sysdig Monitor Activity Audit Teams API
  slug: open-sysdig-teams-api
- collection_type: open
  name: Sysdig Monitor Activity Audit Vulnerabilities API
  slug: open-sysdig-vulnerabilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/sysdig/plans/sysdig-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sysdig-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sysdig/rate-limits/sysdig-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sysdig-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sysdig/finops/sysdig-finops.yml
  title: ''
  type: FinOps
  url: finops/sysdig-finops.yml
- group: other
  href: https://artifacts.apis.io/sysdig/capabilities/sysdig-capability-edges.yml
  title: Sysdig Business Capability Map
  type: CapabilityMap
  url: capabilities/sysdig-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sysdig/overview
- group: agent
  href: https://artifacts.apis.io/sysdig/agentic-access/sysdig-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sysdig-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sysdig/security/sysdig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sysdig-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sysdig/authentication/sysdig-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sysdig-authentication.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-author-falco-rule-and-attach-policy-workflow.yml
  title: Sysdig Author Falco Rule and Attach to Policy
  type: Arazzo
  url: arazzo/sysdig-author-falco-rule-and-attach-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-build-metric-dashboard-workflow.yml
  title: Sysdig Build Metric Dashboard
  type: Arazzo
  url: arazzo/sysdig-build-metric-dashboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-clone-dashboard-workflow.yml
  title: Sysdig Clone Dashboard
  type: Arazzo
  url: arazzo/sysdig-clone-dashboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-compliance-task-results-workflow.yml
  title: Sysdig Compliance Task Results
  type: Arazzo
  url: arazzo/sysdig-compliance-task-results-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-create-alert-with-channel-workflow.yml
  title: Sysdig Create Alert With Notification Channel
  type: Arazzo
  url: arazzo/sysdig-create-alert-with-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-create-policy-and-verify-workflow.yml
  title: Sysdig Create Policy and Verify
  type: Arazzo
  url: arazzo/sysdig-create-policy-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-disable-alert-workflow.yml
  title: Sysdig Disable Alert
  type: Arazzo
  url: arazzo/sysdig-disable-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-investigate-secure-event-workflow.yml
  title: Sysdig Investigate Secure Event
  type: Arazzo
  url: arazzo/sysdig-investigate-secure-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-provision-team-workflow.yml
  title: Sysdig Provision Team
  type: Arazzo
  url: arazzo/sysdig-provision-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-publish-event-and-confirm-workflow.yml
  title: Sysdig Publish Event and Confirm
  type: Arazzo
  url: arazzo/sysdig-publish-event-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-scan-image-and-poll-workflow.yml
  title: Sysdig Scan Image and Poll Results
  type: Arazzo
  url: arazzo/sysdig-scan-image-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-scanned-image-inventory-workflow.yml
  title: Sysdig Scanned Image Inventory Review
  type: Arazzo
  url: arazzo/sysdig-scanned-image-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/sysdig/arazzo/sysdig-triage-image-vulnerabilities-workflow.yml
  title: Sysdig Triage Image Vulnerabilities
  type: Arazzo
  url: arazzo/sysdig-triage-image-vulnerabilities-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sysdig
- group: company
  title: ''
  type: Website
  url: https://sysdig.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sysdig.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sysdig.com/en/developer-tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sysdig.com/en/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sysdiglabs
- group: company
  title: ''
  type: Blog
  url: https://sysdig.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://sysdig.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://sysdig.com/company/free-trial/
- group: other
  title: ''
  type: Terraform Provider
  url: https://registry.terraform.io/providers/sysdiglabs/sysdig/latest
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/sysdiglabs/sysdig-sdk-python
- group: build
  title: ''
  type: CLI
  url: https://sysdiglabs.github.io/sysdig-platform-cli/
- group: other
  title: ''
  type: Kubernetes Operator
  url: https://github.com/sysdiglabs/sysdig-operator
- group: other
  title: ''
  type: Helm Charts
  url: https://github.com/sysdiglabs/charts
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/sysdig/refs/heads/main/rules/sysdig-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/sysdig/refs/heads/main/vocabulary/sysdig-vocabulary.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sysdig.com/en/release-notes/
- group: operate
  title: ''
  type: Support
  url: https://sysdig.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sysdig.com/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/sysdiglabs/sysdig-mcp-server
created: '2026-03-26'
description: Sysdig is a cloud and container security platform that provides runtime threat detection, vulnerability management, cloud security posture management (CSPM), compliance automation, and observability for containers, Kubernetes, and cloud environments. Sysdig Monitor offers full-stack monitoring and alerting while Sysdig Secure delivers runtime security, vulnerability scanning, policy enforcement, incident response, and compliance reporting.
examples:
- key_count: 2
  name: Sysdig List Alerts Example
  slug: sysdig-list-alerts-example
- key_count: 2
  name: Sysdig List Vulnerability Results Example
  slug: sysdig-list-vulnerability-results-example
finops:
- has_sources: true
  method: derived
  name: Sysdig Finops
  primary_unit: ''
  service_category: ''
  slug: sysdig-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sysdig.png
json_schemas:
- name: Sysdig Alert
  property_count: 10
  slug: sysdig-alert
- name: Sysdig Vulnerability
  property_count: 7
  slug: sysdig-vulnerability
json_structures:
- name: Sysdig Alert Structure
  property_count: 0
  slug: sysdig-alert-structure
jsonld:
- class_count: 31
  name: Sysdig Context
  property_count: 0
  slug: sysdig-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Sysdig
nav: Providers
network: true
overview: 'Sysdig publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Activity Audit API, Alerts API, Compliance API, and 10 more. Tagged areas include Cloud Security, Containers, Kubernetes, Runtime Security, and Security.


  The Sysdig catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sysdig''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, CLI, and 34 more developer resources.'
plans:
- name: Sysdig Plans Pricing
  plan_count: 1
  slug: sysdig-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Sysdig Rate Limits
  slug: sysdig-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sysdig — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sysdig-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sysdig API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: sysdig-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.5
    catalog_earned_first_party: 8.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 63.4
    developer_ergonomics: 54.7
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sysdig/sysdig-2026-06-20T194836.png
security:
- kind: authentication
  name: Sysdig Authentication
  slug: sysdig-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sysdig Domain Security
  slug: sysdig-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sysdig
tags:
- Cloud Security
- Containers
- Kubernetes
- Runtime Security
- Security
- Vulnerability Management
- Monitoring
- Observability
- CSPM
- Compliance
website: https://sysdig.com/
---
