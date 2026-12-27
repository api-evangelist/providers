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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 3
  name: Topograph Agentic Access
  operation_count: 22
  slug: topograph-agentic-access
  summary_line: 22 operations · 8 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Billing API from Topograph — 1 operation(s) for billing.
  name: Topograph Billing API
  phrasing_intents:
  - id: BillingBalanceController_getBalance_v2
    intent: Check the account credit balance
    question: How much credit remains on my account?
  phrasing_ops: 1
  slug: topograph-billing-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Billing Notifications API from Topograph — 3 operation(s) for billing notifications.
  name: Topograph Billing Notifications API
  phrasing_intents:
  - id: BillingNotificationsController_getConfig_v2
    intent: Get the resolved billing notification config
    question: Which low-balance and high-usage notification tiers are actually turned on for my account?
  - id: BillingNotificationsController_updateConfig_v2
    intent: Update the billing notification config
    question: How do I get low-balance notifications by email when my balance drops below a threshold?
  - id: BillingNotificationsController_listRecent_v2
    intent: List recent billing notification events
    question: What billing notifications have been sent recently?
  - id: BillingNotificationsController_getWorkspaceOverride_v2
    intent: Get a workspace's billing notification override
    question: What high-usage notification settings does a specific workspace override?
  - id: BillingNotificationsController_upsertWorkspaceOverride_v2
    intent: Set a workspace's billing notification override
    question: How do I make one workspace send high-usage notifications by webhook only?
  - id: BillingNotificationsController_deleteWorkspaceOverride_v2
    intent: Remove a workspace's billing notification override
    question: How do I stop a workspace from overriding its high-usage notifications?
  phrasing_ops: 6
  slug: topograph-billing-notifications-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Data API from Topograph — 3 operation(s) for data.
  name: Topograph Data API
  phrasing_intents:
  - id: CompanyController_getCompany_v2
    intent: Get company data and documents
    question: How do I get the company registration details and documents for a business?
  - id: CompanyController_getCompanyRequest_v2
    intent: Get a company data request result
    question: How do I fetch the result of a company data request I already submitted?
  - id: CompanyOnboardingController_getOnboarding_v2
    intent: Get onboarding data for a company
    question: What was the deprecated onboarding endpoint for company profiles?
  phrasing_ops: 3
  slug: topograph-data-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Monitors API from Topograph — 3 operation(s) for monitors.
  name: Topograph Monitors API
  phrasing_intents:
  - id: MonitoringController_createMonitor_v2
    intent: Start monitoring a company
    question: How do I start monitoring a new company?
  - id: MonitoringController_listMonitors_v2
    intent: List monitored companies
    question: Which companies am I currently monitoring?
  - id: MonitoringController_getMonitor_v2
    intent: Get a monitor's details
    question: What country and metadata does a monitor have?
  - id: MonitoringController_stopMonitoring_v2
    intent: Stop monitoring a company
    question: How do I stop monitoring a company?
  - id: MonitoringController_getMonitorLogs_v2
    intent: Get a monitor's change logs
    question: What changes has a monitor recorded?
  phrasing_ops: 5
  slug: topograph-monitors-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Pricing API from Topograph — 1 operation(s) for pricing.
  name: Topograph Pricing API
  phrasing_intents:
  - id: PricingController_getPricing_v2
    intent: Get pricing for a country
    question: How much does it cost to verify people in a given country?
  phrasing_ops: 1
  slug: topograph-pricing-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Search API from Topograph — 1 operation(s) for search.
  name: Topograph Search API
  phrasing_intents:
  - id: SearchController_searchV2_v2
    intent: Search companies by name or registration number
    question: How do I find a company in a given country by its legal name?
  phrasing_ops: 1
  slug: topograph-search-api
- baseURL: https://api.topograph.co
  baseurl_source: declared
  description: The Workspaces API from Topograph — 3 operation(s) for workspaces.
  name: Topograph Workspaces API
  phrasing_intents:
  - id: WorkspaceController_listWorkspaces_v2
    intent: List workspaces
    question: Which workspaces exist in my account?
  - id: WorkspaceController_createWorkspace_v2
    intent: Create a workspace
    question: How do I create a new workspace for a client?
  - id: WorkspaceController_updateWorkspace_v2
    intent: Update a workspace's legal name
    question: Can I change the legal name shown on invoices?
  - id: WorkspaceController_deleteWorkspace_v2
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: WorkspaceController_getUsageReport_v2
    intent: Get workspace usage
    question: How much has each workspace used?
  phrasing_ops: 5
  slug: topograph-workspaces-api
arazzos:
- description: Start monitoring a company, review its change logs, then stop monitoring.
  name: Monitor a company for register changes
  slug: topograph-monitor-company
- description: Search for a company, request its data and documents, then poll for the result.
  name: Resolve a company and retrieve KYB data
  slug: topograph-resolve-and-retrieve
artifact_total: 27
asyncapis:
- description: ''
  name: Topograph Monitoring Webhooks
  slug: topograph-monitoring-webhooks
collections:
- collection_type: open
  name: Topograph Billing API
  slug: open-topograph-billing-api
- collection_type: open
  name: Topograph Billing Billing Notifications API
  slug: open-topograph-billing-notifications-api
- collection_type: open
  name: Topograph Billing Data API
  slug: open-topograph-data-api
- collection_type: open
  name: Topograph Billing Monitors API
  slug: open-topograph-monitors-api
- collection_type: open
  name: Topograph Billing Pricing API
  slug: open-topograph-pricing-api
- collection_type: open
  name: Topograph Billing Search API
  slug: open-topograph-search-api
- collection_type: open
  name: Topograph Billing Workspaces API
  slug: open-topograph-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/topograph/terms/topograph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/topograph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/topograph/privacy/topograph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/topograph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/topograph/compliance/topograph-compliance.yml
  title: ''
  type: Attestations
  url: compliance/topograph-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/topograph/data-license/topograph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/topograph-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://topograph.co/.well-known/agent-skills/index.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.topograph.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.topograph.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.topograph.co/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.topograph.co/quickstart
- group: company
  title: ''
  type: Blog
  url: https://topograph.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://topograph.co/blog/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://topograph.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.topograph.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topograph.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topograph.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/topograph-data/
- group: company
  title: ''
  type: Website
  url: http://topograph.co
- group: agent
  href: https://artifacts.apis.io/topograph/mcp/topograph-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topograph-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topograph/well-known/topograph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topograph-well-known.yml
- group: agent
  href: https://artifacts.apis.io/topograph/llms/topograph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topograph-llms.txt
- group: other
  href: https://artifacts.apis.io/topograph/overlays/topograph-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/topograph-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/topograph/authentication/topograph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topograph-authentication.yml
- group: auth
  href: https://artifacts.apis.io/topograph/scopes/topograph-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/topograph-scopes.yml
- group: design
  href: https://artifacts.apis.io/topograph/conventions/topograph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topograph-conventions.yml
- group: design
  href: https://artifacts.apis.io/topograph/conventions/topograph-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/topograph-conventions.yml
- group: design
  href: https://artifacts.apis.io/topograph/errors/topograph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topograph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topograph/data-model/topograph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topograph-data-model.yml
- group: design
  href: https://artifacts.apis.io/topograph/conformance/topograph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topograph-conformance.yml
- group: auth
  href: https://artifacts.apis.io/topograph/security/topograph-trust-center.yml
  title: ''
  type: Compliance
  url: security/topograph-trust-center.yml
- group: design
  href: https://artifacts.apis.io/topograph/lifecycle/topograph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/topograph-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.topograph.co/
- group: operate
  href: https://artifacts.apis.io/topograph/lifecycle/topograph-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/topograph-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/topograph/changelog/topograph-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topograph-changelog.yml
- group: design
  href: https://artifacts.apis.io/topograph/asyncapi/topograph-monitoring-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/topograph-monitoring-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/topograph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/topograph/arazzo/topograph-resolve-and-retrieve.yml
  title: Resolve a company and retrieve KYB data
  type: Arazzo
  url: arazzo/topograph-resolve-and-retrieve.yml
- group: design
  href: https://artifacts.apis.io/topograph/arazzo/topograph-monitor-company.yml
  title: Monitor a company for register changes
  type: Arazzo
  url: arazzo/topograph-monitor-company.yml
- group: agent
  href: https://artifacts.apis.io/topograph/agentic-access/topograph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topograph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/topograph/security/topograph-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/topograph-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/topograph/security/topograph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topograph-domain-security.yml
created: '2026-07-17'
description: Topograph is a KYB (Know Your Business) data platform that connects directly to official European and international business registers (35+ countries) for real-time company verification. It provides company data and official documents with source-traceable provenance, ownership-graph analysis across shareholders, ultimate beneficial owners and subsidiaries, cross-border entity resolution, and continuous change monitoring delivered over webhooks. Built for fintechs, neobanks and compliance software vendors, Topograph is exposed as a REST API (x-api-key) with a published MCP server, an x402 agentic-commerce surface, and pay-per-request pricing, backed by SOC 2 Type 2 and ISO 27001:2022 certifications.
image: https://www.topograph.co/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at api.topograph.co over HTTP.
  name: Topograph MCP Server
  slug: topograph
modified: '2026-07-21'
name: Topograph
nav: Providers
network: true
overview: 'Topograph publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Billing API, Billing Notifications API, Data API, and 4 more. Tagged areas include Company, KYB, Company Data, Business Registers, and Compliance.


  The Topograph catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Topograph''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 33 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Topograph API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: topograph-rules
scopes:
- name: Topograph Scopes
  scope_count: 7
  slug: topograph-scopes
  summary_line: 7 scopes · authorizationCode/refreshToken
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.0
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 57.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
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
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/topograph/topograph-2026-08-17T082408.png
security:
- kind: authentication
  name: Topograph Authentication
  slug: topograph-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Topograph Domain Security
  slug: topograph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Topograph Trust Center
  slug: topograph-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type 2, Penetration test certification
skill_count: 3
skills:
- name: Monitor a company for register changes
  slug: topograph-monitor-company
  url: https://artifacts.apis.io/topograph/skills/topograph-monitor-company.md
- name: Retrieve ownership, UBOs and subsidiaries
  slug: topograph-ownership-graph
  url: https://artifacts.apis.io/topograph/skills/topograph-ownership-graph.md
- name: Resolve a company and retrieve KYB data
  slug: topograph-search-and-retrieve
  url: https://artifacts.apis.io/topograph/skills/topograph-search-and-retrieve.md
slug: topograph
tags:
- Company
- KYB
- Company Data
- Business Registers
- Compliance
- Identity Verification
- Beneficial Ownership
- AML
- Due Diligence
- Fintech
website: http://topograph.co
---
