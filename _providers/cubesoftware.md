---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 167
  human_in_the_loop: 1
  name: Cube Agentic Access
  operation_count: 296
  slug: cubesoftware-agentic-access
  summary_line: 296 operations · 167 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Agents API from Cube — 7 operation(s) for agents.
  name: Cube Agents API
  slug: cubesoftware-agents-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Attributes are additional metadata that can be applied to values in the cube. They show up as additional columns in drilldowns, for instance.
  name: Cube Attributes API
  slug: cubesoftware-attributes-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The audit trail tracks the changes of values within the cube and helps with governance.
  name: Cube Audit Trail API
  slug: cubesoftware-audit-trail-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Auth API from Cube — 3 operation(s) for auth.
  name: Cube Auth API
  slug: cubesoftware-auth-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Cube API supports user authentication via OAuth2 using the OAuth2 Authorization Code Flow. To authenticate via OAuth2, an application must first be registered.
  name: Cube Authentication API
  slug: cubesoftware-authentication-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Canvases API from Cube — 10 operation(s) for canvases.
  name: Cube Canvases API
  slug: cubesoftware-canvases-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The ChatSettings API from Cube — 1 operation(s) for chatsettings.
  name: Cube ChatSettings API
  slug: cubesoftware-chatsettings-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Comments API from Cube — 2 operation(s) for comments.
  name: Cube Comments API
  slug: cubesoftware-comments-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: A user in Cube belongs to one or more companies. Companies are how various teams of employees manage their data (dimensions, etc) and permissions (users, etc).
  name: Cube Companies API
  slug: cubesoftware-companies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Company Groups API from Cube — 4 operation(s) for company groups.
  name: Cube Company Groups API
  slug: cubesoftware-company-groups-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The compliance API from Cube — 1 operation(s) for compliance.
  name: Cube Compliance API
  slug: cubesoftware-compliance-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Connections to external source systems allow Cube to automatically import source dimensions and transaction data.
  name: Cube Connections API
  slug: cubesoftware-connections-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The cube API from Cube — 2 operation(s) for cube.
  name: Cube API
  slug: cubesoftware-cube-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The data stored in a cube for a company, organized by their dimensions.
  name: Cube Data API
  slug: cubesoftware-cube-data-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Cube Value Range API from Cube — 4 operation(s) for cube value range.
  name: Cube Value Range API
  slug: cubesoftware-cube-value-range-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Currencies API from Cube — 13 operation(s) for currencies.
  name: Cube Currencies API
  slug: cubesoftware-currencies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Access the underlying Dashboards of Cube
  name: Cube Dashboard API
  slug: cubesoftware-dashboard-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Cube often uses uploads as a way to load in transaction data for a given data table or connection. You can use the API to create new uploads, send files, and track the status of an upload.
  name: Cube Data Table Uploads API
  slug: cubesoftware-data-table-uploads-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Data Tables are a generic way to organize the source dimensions, mappings, uploads, and imports from an outside source into Cube (e.g. ERP connections, imported flat files, spreadsheet updates, employ
  name: Cube Data Tables API
  slug: cubesoftware-data-tables-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: 'Dimensions store the organizational hierarchy for a company and outline how their data is structured. All companies have top level dimensions called Account, Scenario, Department, and Time. They also '
  name: Cube Dimensions API
  slug: cubesoftware-dimensions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Drilldown API from Cube — 1 operation(s) for drilldown.
  name: Cube Drilldown API
  slug: cubesoftware-drilldown-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The ERP API from Cube — 4 operation(s) for erp.
  name: Cube ERP API
  slug: cubesoftware-erp-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: This endpoint can be used to track generic events completed by users.
  name: Cube Events API
  slug: cubesoftware-events-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: 'Cube uses formulas to calculate values for a dimension, based on other dimensions. Examples: - Gross Margin = "Revenue" - "Cost of Goods Sold" - Net Income = "Gross Margin" - "Expense" You can use for'
  name: Cube Formulas API
  slug: cubesoftware-formulas-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Integrations API from Cube — 7 operation(s) for integrations.
  name: Cube Integrations API
  slug: cubesoftware-integrations-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Invitations API from Cube — 3 operation(s) for invitations.
  name: Cube Invitations API
  slug: cubesoftware-invitations-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Library API from Cube — 12 operation(s) for library.
  name: Cube Library API
  slug: cubesoftware-library-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Notifications API from Cube — 2 operation(s) for notifications.
  name: Cube Notifications API
  slug: cubesoftware-notifications-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Permissions API from Cube — 2 operation(s) for permissions.
  name: Cube Permissions API
  slug: cubesoftware-permissions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The PlanModeSessions API from Cube — 1 operation(s) for planmodesessions.
  name: Cube PlanModeSessions API
  slug: cubesoftware-planmodesessions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Planning Table API from Cube — 4 operation(s) for planning table.
  name: Cube Planning Table API
  slug: cubesoftware-planning-table-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Scenarios API from Cube — 1 operation(s) for scenarios.
  name: Cube Scenarios API
  slug: cubesoftware-scenarios-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: Alternative hierarchies & grouping of dimensions in Cube
  name: Cube Tags API
  slug: cubesoftware-tags-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Taskflow API from Cube — 11 operation(s) for taskflow.
  name: Cube Taskflow API
  slug: cubesoftware-taskflow-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Team API from Cube — 1 operation(s) for team.
  name: Cube Team API
  slug: cubesoftware-team-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: User endpoints allow for various functionality tied to users.
  name: Cube User API
  slug: cubesoftware-user-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The UserCompanies API from Cube — 3 operation(s) for usercompanies.
  name: Cube UserCompanies API
  slug: cubesoftware-usercompanies-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Workflow API from Cube — 5 operation(s) for workflow.
  name: Cube Workflow API
  slug: cubesoftware-workflow-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Chat Messages API from Cube — 2 operation(s) for chat messages.
  name: Cube Chat Messages API
  slug: cubesoftware-chat-messages-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Chat Sessions API from Cube — 2 operation(s) for chat sessions.
  name: Cube Chat Sessions API
  slug: cubesoftware-chat-sessions-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Content Type API from Cube — 2 operation(s) for content type.
  name: Cube Content Type API
  slug: cubesoftware-content-type-api
- baseURL: https://api.cubesoftware.com
  baseurl_source: declared
  description: The Permission Sets API from Cube — 2 operation(s) for permission sets.
  name: Cube Permission Sets API
  slug: cubesoftware-permission-sets-api
artifact_total: 95
collections:
- collection_type: open
  name: Cube Agents API
  slug: open-cubesoftware-agents-api
- collection_type: open
  name: Cube Agents Attributes API
  slug: open-cubesoftware-attributes-api
- collection_type: open
  name: Cube Agents Audit Trail API
  slug: open-cubesoftware-audit-trail-api
- collection_type: open
  name: Cube Agents Auth API
  slug: open-cubesoftware-auth-api
- collection_type: open
  name: Cube Agents Authentication API
  slug: open-cubesoftware-authentication-api
- collection_type: open
  name: Cube Agents Canvases API
  slug: open-cubesoftware-canvases-api
- collection_type: open
  name: Cube Agents ChatMessages API
  slug: open-cubesoftware-chatmessages-api
- collection_type: open
  name: Cube Agents ChatSessions API
  slug: open-cubesoftware-chatsessions-api
- collection_type: open
  name: Cube Agents ChatSettings API
  slug: open-cubesoftware-chatsettings-api
- collection_type: open
  name: Cube Agents Comments API
  slug: open-cubesoftware-comments-api
- collection_type: open
  name: Cube Agents Companies API
  slug: open-cubesoftware-companies-api
- collection_type: open
  name: Cube Agents Company Groups API
  slug: open-cubesoftware-company-groups-api
- collection_type: open
  name: Cube Agents compliance API
  slug: open-cubesoftware-compliance-api
- collection_type: open
  name: Cube Agents Connections API
  slug: open-cubesoftware-connections-api
- collection_type: open
  name: Cube Agents ContentType API
  slug: open-cubesoftware-contenttype-api
- collection_type: open
  name: Agents cube API
  slug: open-cubesoftware-cube-api
- collection_type: open
  name: Cube Agents Cube Data API
  slug: open-cubesoftware-cube-data-api
- collection_type: open
  name: Cube Agents Cube Value Range API
  slug: open-cubesoftware-cube-value-range-api
- collection_type: open
  name: Cube Agents Currencies API
  slug: open-cubesoftware-currencies-api
- collection_type: open
  name: Cube Agents Dashboard API
  slug: open-cubesoftware-dashboard-api
- collection_type: open
  name: Cube Agents Data Table Uploads API
  slug: open-cubesoftware-data-table-uploads-api
- collection_type: open
  name: Cube Agents Data Tables API
  slug: open-cubesoftware-data-tables-api
- collection_type: open
  name: Cube Agents Dimensions API
  slug: open-cubesoftware-dimensions-api
- collection_type: open
  name: Cube Agents Drilldown API
  slug: open-cubesoftware-drilldown-api
- collection_type: open
  name: Cube Agents ERP API
  slug: open-cubesoftware-erp-api
- collection_type: open
  name: Cube Agents Events API
  slug: open-cubesoftware-events-api
- collection_type: open
  name: Cube Agents Formulas API
  slug: open-cubesoftware-formulas-api
- collection_type: open
  name: Cube Agents Integrations API
  slug: open-cubesoftware-integrations-api
- collection_type: open
  name: Cube Agents Invitations API
  slug: open-cubesoftware-invitations-api
- collection_type: open
  name: Cube Agents Library API
  slug: open-cubesoftware-library-api
- collection_type: open
  name: Cube Agents Notifications API
  slug: open-cubesoftware-notifications-api
- collection_type: open
  name: Cube Agents Permissions API
  slug: open-cubesoftware-permissions-api
- collection_type: open
  name: Cube Agents permissionsets API
  slug: open-cubesoftware-permissionsets-api
- collection_type: open
  name: Cube Agents PlanModeSessions API
  slug: open-cubesoftware-planmodesessions-api
- collection_type: open
  name: Cube Agents Planning Table API
  slug: open-cubesoftware-planning-table-api
- collection_type: open
  name: Cube Agents Scenarios API
  slug: open-cubesoftware-scenarios-api
- collection_type: open
  name: Cube Agents Tags API
  slug: open-cubesoftware-tags-api
- collection_type: open
  name: Cube Agents Taskflow API
  slug: open-cubesoftware-taskflow-api
- collection_type: open
  name: Cube Agents Team API
  slug: open-cubesoftware-team-api
- collection_type: open
  name: Cube Agents User API
  slug: open-cubesoftware-user-api
- collection_type: open
  name: Cube Agents UserCompanies API
  slug: open-cubesoftware-usercompanies-api
- collection_type: open
  name: Cube Agents Workflow API
  slug: open-cubesoftware-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/plans/cubesoftware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubesoftware-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/capabilities/cubesoftware-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cubesoftware-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cubesoftware.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cubesoftware.com/developer-center
- group: docs
  title: ''
  type: Documentation
  url: https://help.cubesoftware.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://api.cubesoftware.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cubesoftware.com/developer-center
- group: operate
  title: ''
  type: Support
  url: https://help.cubesoftware.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.cubesoftware.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cubesoftware.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubesoftware.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cubesoftware.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://portal.cubesoftware.com/account/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubesoftware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubesoftware.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cubesoftware.com/product-updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cubesoftware.com
- group: auth
  title: ''
  type: Compliance
  url: https://security.cubesoftware.com/
- group: auth
  href: https://artifacts.apis.io/cubesoftware/authentication/cubesoftware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubesoftware-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/scopes/cubesoftware-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cubesoftware-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/well-known/cubesoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubesoftware-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/mcp/cubesoftware-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cubesoftware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/llms/cubesoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cubesoftware-llms.txt
- group: other
  href: https://artifacts.apis.io/cubesoftware/overlays/cubesoftware-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubesoftware-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cubesoftware/conformance/cubesoftware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubesoftware-conformance.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/errors/cubesoftware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubesoftware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/lifecycle/cubesoftware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubesoftware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/conventions/cubesoftware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubesoftware-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubesoftware/data-model/cubesoftware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubesoftware-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cubesoftware/agentic-access/cubesoftware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubesoftware-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/security/cubesoftware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cubesoftware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cubesoftware/security/cubesoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubesoftware-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/terms/cubesoftware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubesoftware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/privacy/cubesoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubesoftware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/compliance/cubesoftware-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cubesoftware-compliance.yml
- group: other
  href: https://artifacts.apis.io/cubesoftware/eligibility/cubesoftware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubesoftware-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cubesoftware/data-license/cubesoftware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cubesoftware-data-license.yml
created: '2026-07-17'
description: Cube is an AI-powered financial planning and analysis (FP&A) platform for finance teams. It connects a company's source systems and spreadsheets into a single financial data model, letting teams budget, forecast, run scenario and what-if analysis, and report from the comfort of Excel and Google Sheets. The Cube API (OAuth 2.0, 296 operations across data tables, dimensions, formulas, exports, and company administration) exposes the same functionality that powers Cube's universal spreadsheet add-ons and integrations, so teams can push and pull their financial data programmatically. Cube is SOC 2 Type II certified and GDPR-compliant, built on AWS.
finops:
- has_sources: true
  method: derived
  name: Cube Finops
  primary_unit: ''
  service_category: ''
  slug: cubesoftware-finops
  template: true
image: https://8159624.fs1.hubspotusercontent-na1.net/hubfs/8159624/Cube%20website%20-%202024/Logos/cube-logo-navy.svg
layout: provider
modified: '2026-09-16'
name: Cube
nav: Providers
network: true
overview: 'Cube publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Agents API, Attributes API, Audit Trail API, and 39 more. Tagged areas include Company, FP&A, Financial Planning, Finance, and Budgeting.


  The Cube catalog on APIs.io includes 1 Spectral governance ruleset.


  Cube''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Cube Plans Pricing
  plan_count: 3
  slug: cubesoftware-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cube API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 13
  slug: cubesoftware-rules
scopes:
- name: Cube Scopes
  scope_count: 3
  slug: cubesoftware-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.56
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 57.7
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 42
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
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cubesoftware/cubesoftware-2026-07-25T210859.png
security:
- kind: authentication
  name: Cube Authentication
  slug: cubesoftware-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cube Domain Security
  slug: cubesoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cube Trust Center
  slug: cubesoftware-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Export Cube data
  slug: cubesoftware-export-cube-data
- name: Manage Cube dimensions
  slug: cubesoftware-manage-dimensions
- name: Upload data into a Cube data table
  slug: cubesoftware-upload-to-data-table
slug: cubesoftware
tags:
- Company
- FP&A
- Financial Planning
- Finance
- Budgeting
- Forecasting
- Analytics
- Spreadsheets
- Software-as-a-Service
website: https://cubesoftware.com
---
