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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 1
  name: Google Cloud Security Command Center Agentic Access
  operation_count: 208
  slug: google-cloud-security-command-center-agentic-access
  summary_line: 208 operations · 108 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://securitycenter.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud Security Command Center — 31 operation(s) for folders.
  name: Google Cloud Security Command Center Folders API
  phrasing_intents:
  - id: securitycenter.folders.eventThreatDetectionSettings.validateCustomModule
    intent: Validate an Event Threat Detection custom module
    question: How do I check a custom module config for event threat detection?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.patch
    intent: Update an event threat detection custom module
    question: How do I change the config of an event threat detection custom module?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.delete
    intent: Delete an event threat detection custom module
    question: How do I delete a custom module from event threat detection settings?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.get
    intent: Get an event threat detection custom module
    question: How do I read one custom module for event threat detection settings?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.listDescendant
    intent: List custom modules in event threat detection settings
    question: Which custom modules are configured in event threat detection settings?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.list
    intent: List folder Event Threat Detection custom modules
    question: Which custom detectors have been defined for threat detection directly on my folder?
  - id: securitycenter.folders.eventThreatDetectionSettings.customModules.create
    intent: Create an event threat detection custom module
    question: How do I add a new custom module to event threat detection settings?
  - id: securitycenter.folders.eventThreatDetectionSettings.effectiveCustomModules.list
    intent: List effective Event Threat Detection modules for a folder
    question: Which threat detection modules actually apply to my folder once inherited settings are counted?
  phrasing_ops: 48
  slug: google-cloud-security-command-center-folders-api
- baseURL: https://securitycenter.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud Security Command Center — 68 operation(s) for organizations.
  name: Google Cloud Security Command Center Organizations API
  phrasing_intents:
  - id: securitycenter.organizations.updateOrganizationSettings
    intent: Update organization settings
    question: How do I turn on asset discovery for my whole organization?
  - id: securitycenter.organizations.getOrganizationSettings
    intent: Get organization settings
    question: What asset discovery settings are configured for my organization?
  - id: securitycenter.organizations.bigQueryExports.delete
    intent: Delete a BigQuery export
    question: How do I stop exporting findings to a BigQuery dataset?
  - id: securitycenter.organizations.bigQueryExports.get
    intent: Get a BigQuery export
    question: Where is a specific BigQuery export pointing?
  - id: securitycenter.organizations.bigQueryExports.patch
    intent: Update a BigQuery export
    question: Can I change the dataset of an existing BigQuery export?
  - id: securitycenter.organizations.bigQueryExports.list
    intent: List BigQuery exports
    question: Which BigQuery exports exist for my organization?
  - id: securitycenter.organizations.bigQueryExports.create
    intent: Create a BigQuery export
    question: How do I export findings to a BigQuery dataset?
  - id: securitycenter.organizations.notificationConfigs.delete
    intent: Delete a notification config
    question: How do I stop notifications going to a topic?
  phrasing_ops: 99
  slug: google-cloud-security-command-center-organizations-api
- baseURL: https://securitycenter.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Security Command Center — 41 operation(s) for projects.
  name: Google Cloud Security Command Center Projects API
  phrasing_intents:
  - id: securitycenter.projects.findings.bulkMute
    intent: Mute many findings at once
    question: How do I mute a batch of findings across my whole project?
  - id: securitycenter.projects.eventThreatDetectionSettings.validateCustomModule
    intent: Validate an Event Threat Detection custom module
    question: How do I check a custom Event Threat Detection module for syntax errors before saving it?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.listDescendant
    intent: List custom modules in Event Threat Detection
    question: Which custom modules are defined in Event Threat Detection for this project?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.list
    intent: List event threat detection custom modules
    question: Which custom modules are configured for Event Threat Detection in my project?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.create
    intent: Create an Event Threat Detection custom module
    question: How do I add a custom module to Event Threat Detection?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.delete
    intent: Delete an Event Threat Detection custom module
    question: How do I remove a custom module from Event Threat Detection?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.get
    intent: Get an Event Threat Detection custom module
    question: What config does a particular Event Threat Detection custom module have?
  - id: securitycenter.projects.eventThreatDetectionSettings.customModules.patch
    intent: Update an Event Threat Detection custom module
    question: How do I change the enablement state of an Event Threat Detection custom module?
  phrasing_ops: 61
  slug: google-cloud-security-command-center-projects-api
artifact_total: 44
collections:
- collection_type: postman
  name: Google Cloud Security Command Center Assets API
  slug: postman-google-cloud-security-command-center-assets-api
- collection_type: postman
  name: Google Cloud Security Command Center Assets Findings API
  slug: postman-google-cloud-security-command-center-findings-api
- collection_type: postman
  name: Google Cloud Security Command Center Assets NotificationConfigs API
  slug: postman-google-cloud-security-command-center-notificationconfigs-api
- collection_type: postman
  name: Google Cloud Security Command Center Assets Sources API
  slug: postman-google-cloud-security-command-center-sources-api
- collection_type: open
  name: Google Cloud Security Command Center Assets API
  slug: open-google-cloud-security-command-center-assets-api
- collection_type: open
  name: Google Cloud Security Command Center Assets Findings API
  slug: open-google-cloud-security-command-center-findings-api
- collection_type: open
  name: Google Cloud Security Command Center Assets NotificationConfigs API
  slug: open-google-cloud-security-command-center-notificationconfigs-api
- collection_type: open
  name: Google Cloud Security Command Center Assets Sources API
  slug: open-google-cloud-security-command-center-sources-api
- collection_type: open
  name: Google Cloud Security Command Center API
  slug: open-security-command-center-api
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794450195930550
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/rules/google-cloud-security-command-center-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-security-command-center-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/rules/google-cloud-security-command-center-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-security-command-center-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/vocabulary/google-cloud-security-command-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-security-command-center-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-security-command-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/data-model/google-cloud-security-command-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-security-command-center-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-security-command-center/cli/google-cloud-security-command-center-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-security-command-center-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-security-command-center/changelog/google-cloud-security-command-center-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-security-command-center-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/conventions/google-cloud-security-command-center-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-security-command-center-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/feeds/scc-release-notes.xml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/lifecycle/google-cloud-security-command-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-security-command-center-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/errors/google-cloud-security-command-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-security-command-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/conformance/google-cloud-security-command-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-security-command-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-security-command-center/llms/google-cloud-security-command-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-security-command-center-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-security-command-center/mcp/google-cloud-security-command-center-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-security-command-center-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-security-command-center/mcp/google-cloud-security-command-center-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-security-command-center-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-security-command-center/well-known/google-cloud-security-command-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-security-command-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-security-command-center/hosts/google-cloud-security-command-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-security-command-center-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-security-command-center/packages/google-cloud-security-command-center-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-security-command-center-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-security-command-center/packages/google-cloud-security-command-center-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-security-command-center-packages.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-security-command-center/plans/google-cloud-security-command-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-security-command-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-security-command-center/rate-limits/google-cloud-security-command-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-security-command-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-security-command-center/finops/google-cloud-security-command-center-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-security-command-center-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-security-command-center/capabilities/google-cloud-security-command-center-capability-edges.yml
  title: Google Cloud Security Command Center Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-security-command-center-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/security-command-center
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-security-command-center/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-security-command-center/agentic-access/google-cloud-security-command-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-security-command-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-security-command-center/security/google-cloud-security-command-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-security-command-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-security-command-center/security/google-cloud-security-command-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-security-command-center-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-security-command-center/authentication/google-cloud-security-command-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-security-command-center-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-security-command-center/scopes/google-cloud-security-command-center-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-security-command-center-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/security-command-center
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/security-command-center/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/security-command-center/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/security-command-center/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/security-command-center/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/security-command-center/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-security-command-center/json-ld/google-cloud-security-command-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-security-command-center-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/scc-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-security-command-center/terms/google-cloud-security-command-center-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-security-command-center-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-security-command-center/eligibility/google-cloud-security-command-center-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-security-command-center-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-security-command-center/data-license/google-cloud-security-command-center-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-security-command-center-data-license.yml
created: '2026-03-13'
description: Google Cloud Security Command Center (SCC) is a security and risk management platform for Google Cloud that helps organizations identify misconfigurations, vulnerabilities, and threats across their cloud assets. It provides centralized visibility into cloud resources, security findings, and compliance status, enabling security teams to detect, investigate, and respond to threats.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Security Command Center Finops
  primary_unit: hour
  service_category: ''
  slug: google-cloud-security-command-center-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-security-command-center.png
json_schemas:
- name: EffectiveEventThreatDetectionCustomModule
  property_count: 7
  slug: google-cloud-security-command-center-effective-event-threat-detection-custom-module
- name: EventThreatDetectionCustomModule
  property_count: 10
  slug: google-cloud-security-command-center-event-threat-detection-custom-module
- name: Google Cloud Security Command Center Finding
  property_count: 12
  slug: google-cloud-security-command-center-finding
- name: GoogleCloudSecuritycenterV1ExternalSystem
  property_count: 11
  slug: google-cloud-security-command-center-google-cloud-securitycenter-v1-external-system
- name: GoogleCloudSecuritycenterV1MuteConfig
  property_count: 9
  slug: google-cloud-security-command-center-google-cloud-securitycenter-v1-mute-config
- name: GoogleCloudSecuritycenterV1ResourceValueConfig
  property_count: 11
  slug: google-cloud-security-command-center-google-cloud-securitycenter-v1-resource-value-config
- name: GoogleCloudSecuritycenterV1SecurityHealthAnalyticsCustomModule
  property_count: 8
  slug: google-cloud-security-command-center-google-cloud-securitycenter-v1-security-health-analytics-custom-module
- name: ListCrawledUrlsResponse
  property_count: 2
  slug: google-cloud-security-command-center-list-crawled-urls-response
- name: ListFindingsResponse
  property_count: 2
  slug: google-cloud-security-command-center-list-findings-response
- name: ListScanConfigsResponse
  property_count: 2
  slug: google-cloud-security-command-center-list-scan-configs-response
- name: Location
  property_count: 5
  slug: google-cloud-security-command-center-location
- name: Operation
  property_count: 5
  slug: google-cloud-security-command-center-operation
- name: PostureDeployment
  property_count: 15
  slug: google-cloud-security-command-center-posture-deployment
- name: Posture
  property_count: 11
  slug: google-cloud-security-command-center-posture
- name: PostureTemplate
  property_count: 6
  slug: google-cloud-security-command-center-posture-template
- name: Report
  property_count: 4
  slug: google-cloud-security-command-center-report
- name: ScanConfig
  property_count: 15
  slug: google-cloud-security-command-center-scan-config
- name: ScanRun
  property_count: 11
  slug: google-cloud-security-command-center-scan-run
jsonld:
- class_count: 0
  name: Google Cloud Security Command Center Context
  property_count: 4
  slug: google-cloud-security-command-center-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 6 tools listed.
  name: Google Cloud Security Command Center MCP server
  slug: google-cloud-security-command-center-mcp-server
modified: '2026-11-11'
name: Google Cloud Security Command Center
nav: Providers
network: true
overview: 'Google Cloud Security Command Center publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Folders API, Organizations API, and Projects API. Tagged areas include Cloud Security, Compliance, Risk Management, Security, and Threat Detection.


  The Google Cloud Security Command Center catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Security Command Center''s developer surface includes sandbox, CLI, changelog, authentication, developer portal, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: Google Cloud Security Command Center Plans Pricing
  plan_count: 17
  slug: google-cloud-security-command-center-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Google Cloud Security Command Center Rate Limits
  slug: google-cloud-security-command-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Security Command Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-security-command-center-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Google Cloud Security Command Center API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: google-cloud-security-command-center-rules
scopes:
- name: Google Cloud Security Command Center Scopes
  scope_count: 2
  slug: google-cloud-security-command-center-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.27
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 78.0
    discoverability: 76.7
    operational_transparency: 78.6
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-security-command-center/google-cloud-security-command-center-2026-06-20T182136.png
security:
- kind: authentication
  name: Google Cloud Security Command Center Authentication
  slug: google-cloud-security-command-center-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Security Command Center Domain Security
  slug: google-cloud-security-command-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Security Command Center Vulnerability Disclosure
  slug: google-cloud-security-command-center-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: resolve-finding
  slug: google-cloud-security-command-center-resolve-finding
  url: https://artifacts.apis.io/google-cloud-security-command-center/skills/google-cloud-security-command-center-resolve-finding.md
- name: triage-findings
  slug: google-cloud-security-command-center-triage-findings
  url: https://artifacts.apis.io/google-cloud-security-command-center/skills/google-cloud-security-command-center-triage-findings.md
slug: google-cloud-security-command-center
tags:
- Cloud Security
- Compliance
- Risk Management
- Security
- Threat Detection
- Vulnerability Management
website: https://cloud.google.com/security-command-center
---
