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
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Phare Agentic Access
  operation_count: 48
  slug: phare-agentic-access
  summary_line: 48 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Alert Rules
  name: Phare Alert Rules API
  phrasing_intents:
  - id: getAlertRules
    intent: List uptime alert rules
    question: Which uptime alert rules are set up for my project?
  - id: createUptimeAlertRule
    intent: Create an uptime alert rule
    question: How do I get notified when uptime drops below a threshold?
  - id: getAlertRule
    intent: Get an uptime alert rule
    question: What event and integration does a specific uptime alert rule use?
  - id: updateUptimeAlertRule
    intent: Update an uptime alert rule
    question: Can I change the event or integration on an existing uptime alert?
  - id: deleteUptimeAlertRule
    intent: Delete an uptime alert rule
    question: How do I remove an uptime alert rule?
  phrasing_ops: 5
  slug: phare-alert-rules-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Incidents
  name: Phare Incidents API
  phrasing_intents:
  - id: getUptimeIncidents
    intent: List uptime incidents
    question: Which uptime incidents have been recorded?
  - id: createUptimeIncident
    intent: Create an uptime incident
    question: How do I record a new uptime incident?
  - id: getUptimeIncident
    intent: Get an uptime incident
    question: What are the details of a recorded uptime incident?
  - id: updateUptimeIncident
    intent: Update an uptime incident
    question: Can I change the title or impact of an existing incident?
  - id: deleteUptimeIncident
    intent: Delete an uptime incident
    question: How do I remove an incident I recorded by mistake?
  - id: recoverUptimeIncident
    intent: Mark an incident as recovered
    question: How do I mark an incident as resolved?
  - id: getUptimeIncidentUpdates
    intent: List an incident's updates
    question: What has been published about an incident so far?
  - id: createUptimeIncidentUpdate
    intent: Publish an incident update
    question: How do I post an update on an incident?
  phrasing_ops: 11
  slug: phare-incidents-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Integrations
  name: Phare Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List an app's integrations
    question: Which integrations are connected to my app?
  - id: getIntegration
    intent: Get one app integration
    question: How do I look up a single integration on an app?
  phrasing_ops: 2
  slug: phare-integrations-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Maintenance Windows
  name: Phare Maintenance Windows API
  phrasing_intents:
  - id: getUptimeMaintenanceWindows
    intent: List uptime maintenance windows
    question: Which maintenance windows are scheduled for my uptime monitors?
  - id: createUptimeMaintenanceWindow
    intent: Create an uptime maintenance window
    question: How do I schedule a maintenance window for my uptime monitors?
  - id: getUptimeMaintenanceWindow
    intent: Get an uptime maintenance window
    question: What are the start and end times of a specific uptime maintenance window?
  - id: updateUptimeMaintenanceWindow
    intent: Update an uptime maintenance window
    question: Can I change the end time of an existing uptime maintenance window?
  - id: deleteUptimeMaintenanceWindow
    intent: Delete an uptime maintenance window
    question: How do I remove a maintenance window I scheduled by mistake?
  - id: cancelUptimeMaintenanceWindow
    intent: Cancel an uptime maintenance window
    question: Can I cancel a maintenance window before it starts?
  - id: completeUptimeMaintenanceWindow
    intent: Complete an uptime maintenance window
    question: How do I mark an uptime maintenance window as finished?
  phrasing_ops: 7
  slug: phare-maintenance-windows-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Monitors
  name: Phare Monitors API
  phrasing_intents:
  - id: getUptimeMonitors
    intent: List uptime monitors
    question: Which uptime monitors are set up for my project?
  - id: createUptimeMonitor
    intent: Create an uptime monitor
    question: How do I add a new uptime monitor?
  - id: getUptimeMonitor
    intent: Get an uptime monitor
    question: What protocol and regions does a specific uptime monitor use?
  - id: updateUptimeMonitor
    intent: Update an uptime monitor
    question: Can I change the regions or interval of an existing uptime monitor?
  - id: deleteUptimeMonitor
    intent: Delete an uptime monitor
    question: How do I remove an uptime monitor I no longer need?
  - id: pauseUptimeMonitor
    intent: Pause an uptime monitor
    question: Can I temporarily stop an uptime monitor without deleting it?
  - id: resumeUptimeMonitor
    intent: Resume an uptime monitor
    question: How do I turn an uptime monitor back on after pausing it?
  - id: getUptimeMonitorReport
    intent: Get uptime statistics for a monitor
    question: What was the uptime percentage of one monitor over a date range?
  phrasing_ops: 8
  slug: phare-monitors-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Platform
  name: Phare Platform API
  phrasing_intents:
  - id: getInfo
    intent: Get basic API information
    question: What does the Phare API document say about itself?
  phrasing_ops: 1
  slug: phare-platform-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Projects
  name: Phare Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects
    question: Which projects exist in my Phare account?
  - id: createProject
    intent: Create a project
    question: How do I create a new project with a team?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename an existing project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: phare-projects-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Reports
  name: Phare Reports API
  phrasing_intents:
  - id: getUptimeReport
    intent: Get uptime statistics for a time window
    question: How much uptime did my site have last month?
  phrasing_ops: 1
  slug: phare-reports-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Status Pages
  name: Phare Status Pages API
  phrasing_intents:
  - id: getUptimeStatusPages
    intent: List uptime status pages
    question: Which uptime status pages exist for my project?
  - id: createUptimeStatusPage
    intent: Create an uptime status page
    question: How do I publish a status page for my uptime monitors?
  - id: getUptimeStatusPage
    intent: Get an uptime status page
    question: What are the settings of one uptime status page?
  - id: updateUptimeStatusPage
    intent: Update an uptime status page
    question: How do I change the components shown on an existing status page?
  - id: deleteUptimeStatusPage
    intent: Delete an uptime status page
    question: How do I remove a status page I no longer use?
  - id: getUptimeStatusPageCurrentStatus
    intent: Get a status page's current status
    question: What is the current status of each component on my status page?
  phrasing_ops: 6
  slug: phare-status-pages-api
- baseURL: https://api.phare.io
  baseurl_source: declared
  description: Users
  name: Phare Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all users in a Phare project?
  - id: getUser
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: phare-users-api
artifact_total: 33
asyncapis:
- description: ''
  name: Phare Webhooks
  slug: phare-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/phare/finops/phare-finops.yml
  title: ''
  type: FinOps
  url: finops/phare-finops.yml
- group: build
  href: https://artifacts.apis.io/phare/integrations/phare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/phare-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://phare.io/blog/rss/
- group: other
  href: https://artifacts.apis.io/phare/capabilities/phare-capability-edges.yml
  title: Phare Business Capability Map
  type: CapabilityMap
  url: capabilities/phare-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/phare/agentic-access/phare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phare-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/phare/plans/phare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phare/rules/phare-rules.yml
  title: ''
  type: Spectral
  url: rules/phare-rules.yml
- group: design
  href: https://artifacts.apis.io/phare/json-ld/phare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phare-context.jsonld
- group: design
  href: https://artifacts.apis.io/phare/vocabulary/phare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phare-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phare/asyncapi/phare-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/phare-webhooks.yml
- group: design
  href: https://artifacts.apis.io/phare/data-model/phare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phare-data-model.yml
- group: operate
  href: https://artifacts.apis.io/phare/changelog/phare-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phare-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://phare.io/legal/vulnerability-disclosure
- group: design
  href: https://artifacts.apis.io/phare/errors/phare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phare/conformance/phare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phare/llms/phare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phare-llms.txt
- group: other
  href: https://artifacts.apis.io/phare/a2a/phare-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phare-a2a.yml
- group: auth
  href: https://artifacts.apis.io/phare/well-known/phare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phare-security.txt
- group: auth
  href: https://artifacts.apis.io/phare/well-known/phare-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phare-app-security.txt
- group: agent
  href: https://artifacts.apis.io/phare/well-known/phare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phare-well-known.yml
- group: other
  href: https://artifacts.apis.io/phare/hosts/phare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phare-hosts.yml
- group: other
  href: https://artifacts.apis.io/phare/vendors/phare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phare.io/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.phare.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phare.io/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phare
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.phare.io/changelog/platform/2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.phare.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.phare.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/phare/authentication/phare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phare/security/phare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phare/security/phare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phare.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.phare.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phare.io/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://phare.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://phare.io/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.phare.io/register
- group: commercial
  href: https://artifacts.apis.io/phare/terms/phare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phare/privacy/phare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phare/eligibility/phare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phare/ai-preferences/phare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/phare/data-license/phare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/phare-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phare/cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://phare.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.phare.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.phare.io/.well-known/skills/index.json
created: '2026-09-27'
description: Phare provides European uptime monitoring, incident management, and analytics solutions. Their platform offers real‑time website and server uptime checks, customizable alerts, AI‑assisted incident handling, and privacy‑first analytics without cookies. Users can create status pages, integrate with various services, and access detailed traffic insights, all tailored for European compliance and reliability.
finops:
- has_sources: true
  method: derived
  name: Phare Finops
  primary_unit: seat
  service_category: ''
  slug: phare-finops
  template: false
image: https://phare.io/img/open-graph.jpg
json_schemas:
- name: links
  property_count: 4
  slug: phare-links
- name: meta
  property_count: 5
  slug: phare-meta
- name: Outgoing Webhooks
  property_count: 1
  slug: phare-platform-app-outgoing-webhook-alert-rule-settings
- name: Pushover
  property_count: 3
  slug: phare-platform-app-pushover-alert-rule-settings
- name: Uptime certificate expiring
  property_count: 1
  slug: phare-platform-event-uptime-monitor-certificate-expiring-alert-rule-settings
- name: Uptime.Incident.ImpactEnum
  property_count: 0
  slug: phare-uptime-incident-impact-enum
- name: Uptime.Incident.StateEnum
  property_count: 0
  slug: phare-uptime-incident-state-enum
- name: Uptime.Incident.StatusEnum
  property_count: 0
  slug: phare-uptime-incident-status-enum
- name: Uptime.Incident.TypeEnum
  property_count: 0
  slug: phare-uptime-incident-type-enum
- name: Uptime.ProductEvents
  property_count: 0
  slug: phare-uptime-product-events
jsonld:
- class_count: 21
  name: Phare Context
  property_count: 14
  slug: phare-context
layout: provider
modified: '2026-10-06'
name: Phare
nav: Providers
network: true
overview: 'Phare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alert Rules API, Incidents API, Integrations API, and 7 more. Tagged areas include Company, Monitoring, Incident Management, Analytics, and European.


  The Phare catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Phare''s developer surface includes changelog, getting-started guide, API reference, authentication, documentation, pricing, engineering blog, and 41 more developer resources.'
plans:
- name: Phare Plans Pricing
  plan_count: 2
  slug: phare-plans-pricing
- name: Phare Price Estimates
  plan_count: 0
  slug: phare-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Phare API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 5
  slug: phare-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 83.4
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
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
screenshot: https://apis.io/screenshots/phare/phare-2026-10-11T112526.png
security:
- kind: authentication
  name: Phare Authentication
  slug: phare-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Phare Domain Security
  slug: phare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Phare Vulnerability Disclosure
  slug: phare-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: phare-create-status-page
  slug: phare-create-status-page
  url: https://artifacts.apis.io/phare/skills/phare-create-status-page.md
- name: phare-manage-alert-rules
  slug: phare-manage-alert-rules
  url: https://artifacts.apis.io/phare/skills/phare-manage-alert-rules.md
- name: phare-manage-monitor
  slug: phare-manage-monitor
  url: https://artifacts.apis.io/phare/skills/phare-manage-monitor.md
slug: phare
tags:
- Company
- Monitoring
- Incident Management
- Analytics
- European
website: https://phare.io/
---
