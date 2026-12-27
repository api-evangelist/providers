---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 39.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The access-management API from Upwind — 10 operation(s) for access-management.
  name: Upwind Access Management API
  phrasing_intents:
  - id: addGroupMembers
    intent: Add several members to an access group
    question: How do I add a batch of emails to an access group at once?
  - id: removeGroupMembers
    intent: Remove several members from an access group
    question: How do I remove a list of members from an access group?
  - id: addMember
    intent: Invite a new member to the organization
    question: How do I invite a new person to my organization by email?
  - id: createScope
    intent: Create an access scope
    question: How do I create a new scope that limits access to certain resources?
  - id: deleteScope
    intent: Delete an access scope
    question: How do I delete a scope I no longer need?
  - id: getScope
    intent: Get an access scope
    question: What resource filters does a particular scope have?
  - id: updateScope
    intent: Update an access scope
    question: Can I change the resource filters on an existing scope?
  - id: getGroup
    intent: Get an access group
    question: What members and permissions does a particular group have?
  phrasing_ops: 14
  slug: upwind-access-management-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The api-security API from Upwind — 2 operation(s) for api-security.
  name: Upwind API Security API
  phrasing_intents:
  - id: getApiCatalog
    intent: List an organization's API endpoints
    question: Which endpoints in my organization are exposed to the internet?
  - id: searchEndpoints
    intent: Search API endpoints with a body query
    question: Can I search API endpoints with a JSON body filter instead of query parameters?
  phrasing_ops: 2
  slug: upwind-api-security-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The cloud-accounts API from Upwind — 2 operation(s) for cloud-accounts.
  name: Upwind Cloud Accounts API
  phrasing_intents:
  - id: createCloudAccount
    intent: Connect a cloud account to an organization
    question: How do I connect my AWS or Azure account to Upwind for monitoring?
  - id: deleteCloudAccount
    intent: Disconnect a cloud account
    question: How do I disconnect a cloud account from my organization?
  - id: updateCloudAccount
    intent: Update a connected cloud account
    question: Can I change the configuration of an existing cloud account?
  phrasing_ops: 3
  slug: upwind-cloud-accounts-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The configurations API from Upwind — 14 operation(s) for configurations.
  name: Upwind Configurations API
  phrasing_intents:
  - id: createCustomRule
    intent: Create a custom configuration rule
    question: How do I write a custom compliance rule for a resource kind?
  - id: getCustomRules
    intent: List custom configuration rules
    question: Which custom compliance rules exist in my organization?
  - id: createFramework
    intent: Create a compliance framework
    question: How do I create a new compliance framework for my organization?
  - id: getAllFrameworks
    intent: List configuration frameworks
    question: What compliance frameworks are available in my organization?
  - id: deleteCustomRule
    intent: Delete a custom configuration rule
    question: How do I permanently remove a custom rule?
  - id: editCustomRule
    intent: Update a custom configuration rule
    question: How do I change the severity of an existing custom rule?
  - id: editFramework
    intent: Update a compliance framework
    question: How do I change the status of an existing framework?
  - id: getComplianceResourceFindingById
    intent: Get a configuration finding
    question: What is the status and severity of one specific finding?
  phrasing_ops: 17
  slug: upwind-configurations-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The events API from Upwind — 3 operation(s) for events.
  name: Upwind Events API
  phrasing_intents:
  - id: createEvent
    intent: Create an event for an organization
    question: How do I create an event that belongs to my organization?
  - id: searchShiftLeftEvents
    intent: Search software security events between times
    question: How do I find security events that happened in my org between two timestamps?
  - id: postV2OrganizationsByOrganizationIdEventsShiftLeftSearch
    intent: Search ShiftLeft events in v2
    question: How do I search ShiftLeft events in the v2 API?
  phrasing_ops: 3
  slug: upwind-events-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The integrations API from Upwind — 2 operation(s) for integrations.
  name: Upwind Integrations API
  phrasing_intents:
  - id: createWebhookIntegration
    intent: Create an integration webhook
    question: How do I send Upwind events to an external system when they happen?
  - id: getWebhookIntegrations
    intent: List an organization's integration webhooks
    question: Which external systems are my organization's integration webhooks sending data to?
  - id: deleteWebhookIntegration
    intent: Delete an integration webhook
    question: Can I permanently remove a webhook that's no longer needed?
  - id: updateWebhookIntegration
    intent: Update an integration webhook
    question: Can I pause or rename an existing webhook?
  phrasing_ops: 4
  slug: upwind-integrations-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The Inventory API from Upwind — 6 operation(s) for inventory.
  name: Upwind Inventory API
  phrasing_intents:
  - id: assetsSearch
    intent: Search assets by relationship
    question: How do I find all assets connected to a given subnet?
  - id: getAsset
    intent: Get an inventory asset
    question: What are the details of a specific asset in my inventory?
  - id: getSchemaByLabelName
    intent: Get the schema for an asset label
    question: Which fields can I search on for a given asset label?
  - id: getSchema
    intent: List all asset schemas
    question: What asset labels exist in my inventory and which fields are searchable on each?
  - id: patchAsset
    intent: Update an asset's custom tags
    question: How do I replace the custom tags on an asset?
  - id: searchAssets
    intent: Search the inventory catalog
    question: How do I find all assets of a certain type in my environment?
  phrasing_ops: 6
  slug: upwind-inventory-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The packages API from Upwind — 2 operation(s) for packages.
  name: Upwind Packages API
  phrasing_intents:
  - id: getSbomPackageDetails
    intent: Get SBOM package details
    question: What vulnerabilities and affected resources does a specific SBOM package have?
  - id: listSbomPackages
    intent: List SBOM packages
    question: Which SBOM packages are in my organization?
  phrasing_ops: 2
  slug: upwind-packages-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The threats API from Upwind — 18 operation(s) for threats.
  name: Upwind Threats API
  phrasing_intents:
  - id: getEventsList
    intent: List threat events
    question: What threat events does Upwind see across my organization?
  - id: get-threat-detection
    intent: Get a threat detection
    question: What triggers and attributes does a specific threat detection have?
  - id: update-threat-detection
    intent: Update a threat detection
    question: Can I change the status of a threat detection?
  - id: list-threat-detections
    intent: List threat detections
    question: What threat detections exist for a given asset or severity?
  - id: list-threat-policies
    intent: List threat policies
    question: Which threat policies are configured in my organization?
  - id: updateThreatPolicy
    intent: Enable or disable a threat policy
    question: Can I turn a threat policy on or off?
  - id: bulkAttachRuleDefinitions
    intent: Attach many rule definitions to a policy
    question: Can I attach several rule definitions to a policy in one request?
  - id: bulkDeletePolicyRules
    intent: Detach many rule definitions from a policy
    question: Can I detach several rule definitions from a policy at once?
  phrasing_ops: 25
  slug: upwind-threats-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The vulnerabilities API from Upwind — 2 operation(s) for vulnerabilities.
  name: Upwind Vulnerabilities API
  phrasing_intents:
  - id: get-vulnerability-finding-by-id
    intent: Get a vulnerability finding
    question: How do I see the details of one vulnerability finding, like its CVE and severity?
  - id: getVulnerabilityFindingList
    intent: List vulnerability findings
    question: Which vulnerabilities are in my organization?
  phrasing_ops: 2
  slug: upwind-vulnerabilities-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The workflows API from Upwind — 2 operation(s) for workflows.
  name: Upwind Workflows API
  phrasing_intents:
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow for my organization?
  - id: listAllWorkflows
    intent: List an organization's workflows
    question: Which workflows are configured in my organization?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: Can I permanently delete a workflow?
  - id: getWorkflowById
    intent: Get a workflow
    question: What triggers and actions does a particular workflow have?
  - id: updateWorkflow
    intent: Update a workflow
    question: Can I rename a workflow or change its status?
  phrasing_ops: 5
  slug: upwind-workflows-api
- baseURL: https://api.upwind.io
  baseurl_source: declared
  description: The Shift Left API from Upwind — 1 operation(s) for shift left.
  name: Upwind Shift Left API
  phrasing_intents:
  - id: getShiftLeftResult
    intent: Get a ShiftLeft scan result
    question: What did a ShiftLeft scan find in a container image?
  phrasing_ops: 1
  slug: upwind-shift-left-api
artifact_total: 46
asyncapis:
- description: ''
  name: Upwind Webhooks
  slug: upwind-webhooks
collections:
- collection_type: postman
  name: Upwind Management REST API v1 access-management API
  slug: postman-upwind-access-management-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management api-security API
  slug: postman-upwind-api-security-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management cloud-accounts API
  slug: postman-upwind-cloud-accounts-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management configurations API
  slug: postman-upwind-configurations-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management events API
  slug: postman-upwind-events-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management integrations API
  slug: postman-upwind-integrations-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management Inventory API
  slug: postman-upwind-inventory-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management packages API
  slug: postman-upwind-packages-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management shiftleft API
  slug: postman-upwind-shiftleft-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management threats API
  slug: postman-upwind-threats-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management vulnerabilities API
  slug: postman-upwind-vulnerabilities-api
- collection_type: postman
  name: Upwind Management REST API v1 access-management workflows API
  slug: postman-upwind-workflows-api
- collection_type: open
  name: Upwind Management REST API v1 access-management API
  slug: open-upwind-access-management-api
- collection_type: open
  name: Upwind Management REST API v1 access-management api-security API
  slug: open-upwind-api-security-api
- collection_type: open
  name: Upwind Management REST API v1 access-management cloud-accounts API
  slug: open-upwind-cloud-accounts-api
- collection_type: open
  name: Upwind Management REST API v1 access-management configurations API
  slug: open-upwind-configurations-api
- collection_type: open
  name: Upwind Management REST API v1 access-management events API
  slug: open-upwind-events-api
- collection_type: open
  name: Upwind Management REST API v1 access-management integrations API
  slug: open-upwind-integrations-api
- collection_type: open
  name: Upwind Management REST API v1 access-management Inventory API
  slug: open-upwind-inventory-api
- collection_type: open
  name: Upwind Management REST API v1 access-management packages API
  slug: open-upwind-packages-api
- collection_type: open
  name: Upwind Management REST API v1 access-management shiftleft API
  slug: open-upwind-shiftleft-api
- collection_type: open
  name: Upwind Management REST API v1 access-management threats API
  slug: open-upwind-threats-api
- collection_type: open
  name: Upwind Management REST API v1 access-management vulnerabilities API
  slug: open-upwind-vulnerabilities-api
- collection_type: open
  name: Upwind Management REST API v1 access-management workflows API
  slug: open-upwind-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/upwind/overlays/upwind-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upwind-management-v1-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/upwind/overview
- group: company
  title: ''
  type: Website
  url: https://upwind.io
- group: start
  title: ''
  type: Portal
  url: https://console.upwind.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upwind.io/public/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.upwind.io/restapi/v1/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upwind.io/public/
- group: operate
  title: ''
  type: Support
  url: https://upwind.io/contact
- group: company
  title: ''
  type: Blog
  url: https://upwind.io/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upwindsecurity
- group: start
  title: ''
  type: Login
  url: https://console.upwind.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upwind.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upwind.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upwind.io/
- group: operate
  href: https://artifacts.apis.io/upwind/changelog/upwind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/upwind-changelog.yml
- group: design
  href: https://artifacts.apis.io/upwind/lifecycle/upwind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upwind-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/upwind/authentication/upwind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upwind-authentication.yml
- group: other
  href: https://artifacts.apis.io/upwind/well-known/upwind-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/upwind-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/upwind/scopes/upwind-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upwind-scopes.yml
- group: agent
  href: https://artifacts.apis.io/upwind/well-known/upwind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upwind-well-known.yml
- group: auth
  href: https://artifacts.apis.io/upwind/security/upwind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upwind-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.upwind.io/
- group: auth
  href: https://artifacts.apis.io/upwind/security/upwind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwind-domain-security.yml
- group: design
  href: https://artifacts.apis.io/upwind/conventions/upwind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upwind-conventions.yml
- group: design
  href: https://artifacts.apis.io/upwind/errors/upwind-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upwind-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/upwind/rate-limits/upwind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upwind-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/upwind/examples/upwind-request-examples.yml
  title: ''
  type: Examples
  url: examples/upwind-request-examples.yml
- group: design
  href: https://artifacts.apis.io/upwind/data-model/upwind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upwind-data-model.yml
- group: design
  href: https://artifacts.apis.io/upwind/conformance/upwind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upwind-conformance.yml
- group: design
  href: https://artifacts.apis.io/upwind/asyncapi/upwind-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/upwind-webhooks.yml
- group: build
  href: https://artifacts.apis.io/upwind/packages/upwind-packages.yml
  title: ''
  type: Packages
  url: packages/upwind-packages.yml
- group: build
  href: https://artifacts.apis.io/upwind/cli/upwind-cli.yml
  title: ''
  type: CLI
  url: cli/upwind-cli.yml
- group: agent
  href: https://artifacts.apis.io/upwind/mcp/upwind-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/upwind-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upwind/llms/upwind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upwind-llms.txt
- group: agent
  href: https://artifacts.apis.io/upwind/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/upwind/eligibility/upwind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upwind-eligibility.yml
created: '2026-07-17'
description: Upwind is a cloud and AI security platform (CNAPP) that secures cloud infrastructure, workloads, and applications in real time — spanning cloud security posture management (CSPM), vulnerability management, container and Kubernetes security, API security, data security posture management (DSPM), identity and entitlements (CIEM), and incident response. Its Management REST API (v1 and v2) exposes threats, vulnerabilities, configurations, cloud accounts, inventory graph search, access management, and webhook integrations, secured with OAuth 2.0 client credentials and served from US, EU, and ME regional endpoints. Backed by Craft Ventures and Greylock.
image: https://github.com/upwindsecurity.png
layout: provider
modified: '2026-07-21'
name: Upwind
nav: Providers
network: true
overview: 'Upwind publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access Management API, API Security API, Cloud Accounts API, and 9 more. Tagged areas include Security, Cloud Security, CNAPP, Vulnerability Management, and Container Security.


  The Upwind catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Upwind''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 29 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: Upwind Rate Limits
  slug: upwind-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Upwind API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: upwind-rules
scopes:
- name: Upwind Scopes
  scope_count: 0
  slug: upwind-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 52.0
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upwind/upwind-2026-08-17T082651.png
security:
- kind: authentication
  name: Upwind Authentication
  slug: upwind-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Upwind Domain Security
  slug: upwind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Upwind Trust Center
  slug: upwind-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, GDPR
skill_count: 3
skills:
- name: Manage Upwind webhook integrations
  slug: upwind-manage-webhook-integrations
  url: https://artifacts.apis.io/upwind/skills/upwind-manage-webhook-integrations.md
- name: Search the Upwind inventory asset graph
  slug: upwind-search-inventory-graph
  url: https://artifacts.apis.io/upwind/skills/upwind-search-inventory-graph.md
- name: Triage Upwind threat detections
  slug: upwind-triage-threat-detections
  url: https://artifacts.apis.io/upwind/skills/upwind-triage-threat-detections.md
slug: upwind
tags:
- Security
- Cloud Security
- CNAPP
- Vulnerability Management
- Container Security
- Kubernetes
- API Security
- Threat Detection
- Data Security
website: https://upwind.io
---
