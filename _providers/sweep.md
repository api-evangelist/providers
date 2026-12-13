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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 338
  human_in_the_loop: 4
  name: Sweep Agentic Access
  operation_count: 698
  slug: sweep-agentic-access
  summary_line: 698 operations · 338 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Sweep's official hosted Model Context Protocol server — a remote SSE endpoint at https://sweepmcp.com/sse that connects a Sweep-governed view of Salesforce and connected enterprise systems to MCP clie
  name: Sweep MCP Server
  slug: sweep-mcp-server
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Account Selection API from Sweep — 2 operation(s) for account selection.
  name: Sweep Account Selection API
  slug: sweep-account-selection-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Agentic Features API from Sweep — 2 operation(s) for agentic features.
  name: Sweep Agentic Features API
  slug: sweep-agentic-features-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Ai Agents API from Sweep — 42 operation(s) for ai agents.
  name: Sweep Ai Agents API
  slug: sweep-ai-agents-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Artifacts (unauthenticated) API from Sweep — 1 operation(s) for ai artifacts (unauthenticated).
  name: Sweep AI Artifacts (unauthenticated) API
  slug: sweep-ai-artifacts-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-attachments API from Sweep — 4 operation(s) for ai-attachments.
  name: Sweep AI Attachments API
  slug: sweep-ai-attachments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Prompts API from Sweep — 5 operation(s) for ai prompts.
  name: Sweep AI Prompts API
  slug: sweep-ai-prompts-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI Retrievers API from Sweep — 91 operation(s) for ai retrievers.
  name: Sweep AI Retrievers API
  slug: sweep-ai-retrievers-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-session API from Sweep — 2 operation(s) for ai-session.
  name: Sweep AI Session API
  slug: sweep-ai-session-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ai-stream API from Sweep — 1 operation(s) for ai-stream.
  name: Sweep AI Stream API
  slug: sweep-ai-stream-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The AI User Skills API from Sweep — 3 operation(s) for ai user skills.
  name: Sweep AI User Skills API
  slug: sweep-ai-user-skills-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Assignment Groups API from Sweep — 3 operation(s) for assignment groups.
  name: Sweep Assignment Groups API
  slug: sweep-assignment-groups-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Automations API from Sweep — 43 operation(s) for automations.
  name: Sweep Automations API
  slug: sweep-automations-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Backoffice API from Sweep — 67 operation(s) for backoffice.
  name: Sweep Backoffice API
  slug: sweep-backoffice-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The best-practices API from Sweep — 2 operation(s) for best-practices.
  name: Sweep Best Practices API
  slug: sweep-best-practices-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Campaigns API from Sweep — 7 operation(s) for campaigns.
  name: Sweep Campaigns API
  slug: sweep-campaigns-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Comments API from Sweep — 7 operation(s) for comments.
  name: Sweep Comments API
  slug: sweep-comments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The CRM Orgs API from Sweep — 21 operation(s) for crm orgs.
  name: Sweep CRM Orgs API
  slug: sweep-crm-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Dashboard API from Sweep — 2 operation(s) for dashboard.
  name: Sweep Dashboard API
  slug: sweep-dashboard-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data 360 Orgs API from Sweep — 4 operation(s) for data 360 orgs.
  name: Sweep Data 360 Orgs API
  slug: sweep-data-360-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data Integrations API from Sweep — 20 operation(s) for data integrations.
  name: Sweep Data Integrations API
  slug: sweep-data-integrations-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Data Integrations (Unauthenticated) API from Sweep — 5 operation(s) for data integrations (unauthenticated).
  name: Sweep Data Integrations (Unauthenticated) API
  slug: sweep-data-integrations-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Deployments API from Sweep — 4 operation(s) for deployments.
  name: Sweep Deployments API
  slug: sweep-deployments-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The DevopsCenter API from Sweep — 1 operation(s) for devopscenter.
  name: Sweep Devops Center API
  slug: sweep-devopscenter-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Diff API from Sweep — 2 operation(s) for diff.
  name: Sweep Diff API
  slug: sweep-diff-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Documentation Platform API from Sweep — 49 operation(s) for documentation platform.
  name: Sweep Documentation Platform API
  slug: sweep-documentation-platform-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Documentation Salesforce API from Sweep — 21 operation(s) for documentation salesforce.
  name: Sweep Documentation Salesforce API
  slug: sweep-documentation-salesforce-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Funnel Maps API from Sweep — 9 operation(s) for funnel maps.
  name: Sweep Funnel Maps API
  slug: sweep-funnel-maps-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Funnels API from Sweep — 9 operation(s) for funnels.
  name: Sweep Funnels API
  slug: sweep-funnels-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The FunnelsAnalytics API from Sweep — 1 operation(s) for funnelsanalytics.
  name: Sweep Funnels Analytics API
  slug: sweep-funnelsanalytics-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Global API from Sweep — 1 operation(s) for global.
  name: Sweep Global API
  slug: sweep-global-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The graph-db API from Sweep — 1 operation(s) for graph-db.
  name: Sweep Graph Db API
  slug: sweep-graph-db-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Sweep — 1 operation(s) for health.
  name: Sweep Health API
  slug: sweep-health-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Homepage API from Sweep — 1 operation(s) for homepage.
  name: Sweep Homepage API
  slug: sweep-homepage-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The hubspot API from Sweep — 9 operation(s) for hubspot.
  name: Sweep Hubspot API
  slug: sweep-hubspot-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The hubspot connector (unauthenticated) API from Sweep — 1 operation(s) for hubspot connector (unauthenticated).
  name: Sweep hubspot connector (unauthenticated) API
  slug: sweep-hubspot-connector-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Logo Dev API from Sweep — 1 operation(s) for logo dev.
  name: Sweep Logo Dev API
  slug: sweep-logo-dev-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The MCP API from Sweep — 2 operation(s) for mcp.
  name: Sweep MCP API
  slug: sweep-mcp-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The MCP Connectors API from Sweep — 6 operation(s) for mcp connectors.
  name: Sweep MCP Connectors API
  slug: sweep-mcp-connectors-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Non Admin Salesforce Connector (unauthenticated) API from Sweep — 2 operation(s) for non admin salesforce connector (unauthenticated).
  name: Sweep Non Admin Salesforce Connector (unauthenticated) API
  slug: sweep-non-admin-salesforce-connector-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Notifications API from Sweep — 3 operation(s) for notifications.
  name: Sweep Notifications API
  slug: sweep-notifications-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Orgs API from Sweep — 3 operation(s) for orgs.
  name: Sweep Orgs API
  slug: sweep-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Product Plan API from Sweep — 1 operation(s) for product plan.
  name: Sweep Product Plan API
  slug: sweep-product-plan-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The projects API from Sweep — 17 operation(s) for projects.
  name: Sweep Projects API
  slug: sweep-projects-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Python API from Sweep — 1 operation(s) for python.
  name: Sweep Python API
  slug: sweep-python-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The reporting API from Sweep — 7 operation(s) for reporting.
  name: Sweep Reporting API
  slug: sweep-reporting-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The RequestChanges API from Sweep — 3 operation(s) for requestchanges.
  name: Sweep Request Changes API
  slug: sweep-requestchanges-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The roles API from Sweep — 3 operation(s) for roles.
  name: Sweep Roles API
  slug: sweep-roles-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Rollups API from Sweep — 5 operation(s) for rollups.
  name: Sweep Rollups API
  slug: sweep-rollups-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Salesforce change feed API from Sweep — 3 operation(s) for salesforce change feed.
  name: Sweep Salesforce change feed API
  slug: sweep-salesforce-change-feed-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Scheduling Dashboard API from Sweep — 18 operation(s) for scheduling dashboard.
  name: Sweep Scheduling Dashboard API
  slug: sweep-scheduling-dashboard-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The scheduling (public) API from Sweep — 8 operation(s) for scheduling (public).
  name: Sweep scheduling (public) API
  slug: sweep-scheduling-public-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ServiceNow Orgs API from Sweep — 3 operation(s) for servicenow orgs.
  name: Sweep ServiceNow Orgs API
  slug: sweep-servicenow-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The SFDC Callout API from Sweep — 9 operation(s) for sfdc callout.
  name: Sweep SFDC Callout API
  slug: sweep-sfdc-callout-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The SFDC Callout — Scheduling API from Sweep — 6 operation(s) for sfdc callout — scheduling.
  name: Sweep SFDC Callout — Scheduling API
  slug: sweep-sfdc-callout-scheduling-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Simulation API from Sweep — 2 operation(s) for simulation.
  name: Sweep Simulation API
  slug: sweep-simulation-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Snowflake Orgs API from Sweep — 3 operation(s) for snowflake orgs.
  name: Sweep Snowflake Orgs API
  slug: sweep-snowflake-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Stages API from Sweep — 2 operation(s) for stages.
  name: Sweep Stages API
  slug: sweep-stages-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Sweep Fields API from Sweep — 4 operation(s) for sweep fields.
  name: Sweep Fields API
  slug: sweep-sweep-fields-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Teams Integrations (Unauthenticated) API from Sweep — 1 operation(s) for teams integrations (unauthenticated).
  name: Sweep Teams Integrations (Unauthenticated) API
  slug: sweep-teams-integrations-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Templates API from Sweep — 4 operation(s) for templates.
  name: Sweep Templates API
  slug: sweep-templates-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Territories API from Sweep — 2 operation(s) for territories.
  name: Sweep Territories API
  slug: sweep-territories-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The ThirdPartyFunnels API from Sweep — 2 operation(s) for thirdpartyfunnels.
  name: Sweep Third Party Funnels API
  slug: sweep-thirdpartyfunnels-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The User SFDC Connection API from Sweep — 4 operation(s) for user sfdc connection.
  name: Sweep User SFDC Connection API
  slug: sweep-user-sfdc-connection-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Users API from Sweep — 15 operation(s) for users.
  name: Sweep Users API
  slug: sweep-users-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Users (unauthenticated) API from Sweep — 1 operation(s) for users (unauthenticated).
  name: Sweep Users (unauthenticated) API
  slug: sweep-users-unauthenticated-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Utility-bar API from Sweep — 2 operation(s) for utility-bar.
  name: Sweep Utility Bar API
  slug: sweep-utility-bar-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Webapp API from Sweep — 1 operation(s) for webapp.
  name: Sweep Webapp API
  slug: sweep-webapp-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The Workato Orgs API from Sweep — 1 operation(s) for workato orgs.
  name: Sweep Workato Orgs API
  slug: sweep-workato-orgs-api
- baseURL: https://api.sweep.io
  baseurl_source: declared
  description: The workflows API from Sweep — 2 operation(s) for workflows.
  name: Sweep Workflows API
  slug: sweep-workflows-api
artifact_total: 85
asyncapis:
- description: ''
  name: Sweep Event Surface
  slug: sweep-event-surface
common:
- group: other
  href: https://artifacts.apis.io/sweep/capabilities/sweep-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sweep-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sweep.io/
- group: company
  title: ''
  type: Blog
  url: https://www.sweep.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sweep.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.sweep.io/
- group: operate
  title: ''
  type: Support
  url: https://www.sweep.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sweep.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sweep.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.sweep.io/security-compliance-governance
- group: agent
  href: https://artifacts.apis.io/sweep/mcp/sweep-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sweep-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sweep/llms/sweep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sweep-llms.txt
- group: design
  href: https://artifacts.apis.io/sweep/conformance/sweep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sweep-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sweep/security/sweep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweep-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.sweep.io/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sweep.io/en/articles/12844319-academy-overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.sweep.io/api
- group: docs
  href: https://artifacts.apis.io/sweep/openapi/_original/sweep-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sweep-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/sweep/authentication/sweep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sweep-authentication.yml
- group: design
  href: https://artifacts.apis.io/sweep/conventions/sweep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sweep-conventions.yml
- group: design
  href: https://artifacts.apis.io/sweep/data-model/sweep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sweep-data-model.yml
- group: design
  href: https://artifacts.apis.io/sweep/errors/sweep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sweep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sweep/lifecycle/sweep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sweep-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/sweep/overlays/sweep-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sweep-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/sweep/packages/sweep-packages.yml
  title: ''
  type: Packages
  url: packages/sweep-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/plans/sweep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sweep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sweep/rate-limits/sweep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sweep-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sweep/agentic-access/sweep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sweep-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sweep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/sweep/mcp/sweep-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sweep-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/sweep/security/sweep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sweep-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/sweep/well-known/sweep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sweep-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/terms/sweep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweep/privacy/sweep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweep/compliance/sweep-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sweep-compliance.yml
- group: other
  href: https://artifacts.apis.io/sweep/eligibility/sweep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sweep/ai-preferences/sweep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sweep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sweep/data-license/sweep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sweep-data-license.yml
created: '2026-07-17'
description: Sweep is the agentic layer for enterprise systems. By connecting to platforms like Salesforce, Snowflake, ServiceNow, and HubSpot, Sweep reads live metadata and gives AI agents the context they need to understand, plan, and govern changes safely across complex systems. It unifies discovery, design, and build into one continuous workflow — auto-generating living documentation of every flow, field, and rule; visualizing end-to-end business processes; running metadata agents that audit and optimize org configuration; and shipping Salesforce automations, lead routing, alerts, and deduplication without custom code. Sweep also publishes an official Model Context Protocol (MCP) server that connects Salesforce context to AI assistants such as Claude and ChatGPT. Sweep is backed by Bessemer Venture Partners, Homebrew, and Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Sweep Finops
  primary_unit: user
  service_category: ''
  slug: sweep-finops
  template: false
image: https://cdn.sanity.io/images/9eu1m6zu/production/374242d70c2b95ec76d45f450e2ef6fe33024c38-4320x1951.png
layout: provider
mcp_servers:
- description: Sweep's official hosted MCP server. It exposes a Sweep-governed view of Salesforce and connected enterprise systems to MCP clients, marketed as "the missing layer that connects Salesforce to Claude an
  name: Sweep MCP
  slug: sweep-mcp
modified: '2026-09-16'
name: Sweep
nav: Providers
network: true
overview: 'Sweep publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including Account Selection API, Agentic Features API, Ai Agents API, and 67 more. Tagged areas include Company, Cloud, Salesforce, Revenue Operations, and Metadata.


  The Sweep catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sweep''s developer surface includes engineering blog, pricing, support, documentation, getting-started guide, API reference, authentication, and 30 more developer resources.'
plans:
- name: Sweep Plans Pricing
  plan_count: 13
  slug: sweep-plans-pricing
- name: Sweep Price Estimates
  plan_count: 0
  slug: sweep-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Sweep Rate Limits
  slug: sweep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sweep API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: sweep-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.22
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 51.2
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 69
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sweep/sweep-2026-08-17T082224.png
security:
- kind: authentication
  name: Sweep Authentication
  slug: sweep-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sweep Domain Security
  slug: sweep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sweep Trust Center
  slug: sweep-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Audit automations before deploying one
  slug: sweep-audit-automations
- name: Connect a Salesforce org and inventory its metadata
  slug: sweep-connect-and-inventory-a-salesforce-org
- name: Govern outbound MCP connectors and tool policies
  slug: sweep-govern-mcp-connectors
- name: Trace a metadata element and its blast radius
  slug: sweep-trace-metadata-dependencies
slug: sweep
tags:
- Company
- Cloud
- Salesforce
- Revenue Operations
- Metadata
- Governance
- AI Agents
- MCP
- Automation
- Documentation
- REST API
- OpenAPI
- Enterprise Systems
- Snowflake
- ServiceNow
- Data Governance
website: https://www.sweep.io/
---
