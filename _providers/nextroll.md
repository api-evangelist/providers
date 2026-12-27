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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: The core REST service behind the AdRoll and AdRoll ABM dashboards. Create and manage organizations, advertisables, campaigns, ad groups, ads, pixels, rules, segments, product feeds, marketplace deals,
  name: NextRoll CRUD API
  slug: nextroll-crud-api
- description: A single GraphQL endpoint for all AdRoll and AdRoll ABM reporting data — advertisable, campaign, ad group, ad, audience, email and account metrics, conversions, contextual targeting and CTV placements
  name: NextRoll GraphQL Reporting API
  slug: nextroll-graphql-reporting-api
- description: Create and manage audience segments — CRM (email list), custom (partner user id), composite, impression, user-events, user-attributes and cross-channel lookalike — plus AdRoll ABM Target Account Lists
  name: NextRoll Audience API
  slug: nextroll-audience-api
- description: Manage AdRoll Prospecting campaigns, ad groups, audiences, flights, geo-targets and advertisable-level prospecting settings, targeting digital profiles similar to existing retargeting segments.
  name: NextRoll Prospecting API
  slug: nextroll-prospecting-api
- description: Retrieve the size of audiences and user lists by ad, ad group, advertisable, segment and audience preview, including exact and CDP+ segment counts.
  name: NextRoll User Lists API
  slug: nextroll-user-lists-api
- description: Search for the geotargeting EIDs used when setting geographic targets on AdRoll and AdRoll ABM campaigns.
  name: NextRoll Geotargeting API
  slug: nextroll-geotargeting-api
- description: The AdRoll ABM (formerly RollWorks) activation surface — create, read and update playbooks, strategies, campaigns and ad groups used to run B2B account-based advertising programs.
  name: AdRoll ABM Activate and Playbooks API
  slug: adroll-abm-activate-and-playbooks-api
- description: Send conversion and engagement events directly from your servers to complement the AdRoll pixel and Mobile Measurement Partner integrations. Accepts batches of up to 100 JSON events across thirteen na
  name: NextRoll Server-to-Server (S2S) Event API
  slug: nextroll-server-to-server-s2s-event-api
- description: NextRoll's Model Context Protocol server (open beta, launched May 2026), exposing supported AdRoll and AdRoll ABM data and tools to MCP-compatible AI clients such as Claude, ChatGPT, Cursor, n8n and M
  name: AdRoll MCP Server
  slug: adroll-mcp-server
artifact_total: 25
asyncapis:
- description: ''
  name: Nextroll S2S Events
  slug: nextroll-s2s-events
common:
- group: commercial
  href: https://artifacts.apis.io/nextroll/finops/nextroll-finops.yml
  title: ''
  type: FinOps
  url: finops/nextroll-finops.yml
- group: other
  href: https://artifacts.apis.io/nextroll/hosts/nextroll-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextroll-hosts.yml
- group: build
  href: https://artifacts.apis.io/nextroll/integrations/nextroll-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nextroll-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nextroll/vendors/nextroll-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextroll-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nextroll/security/nextroll-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nextroll-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextroll.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nextroll.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.nextroll.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.nextroll.com/http-routingtable.html
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.nextroll.com/guides/get-started.html
- group: operate
  title: ''
  type: Support
  url: https://apidocs.nextroll.com/support.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.adroll.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.adroll.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdRoll
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adroll.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developers.nextroll.com/accounts/create
- group: start
  title: ''
  type: Login
  url: https://app.adroll.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextroll.com/terms/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextroll.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adroll.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.nextroll.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.nextroll.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://security.nextroll.com/
- group: operate
  title: ''
  type: FAQ
  url: https://apidocs.nextroll.com/faq.html
- group: auth
  href: https://artifacts.apis.io/nextroll/authentication/nextroll-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextroll-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nextroll/scopes/nextroll-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nextroll-scopes.yml
- group: design
  href: https://artifacts.apis.io/nextroll/conventions/nextroll-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nextroll-conventions.yml
- group: design
  href: https://artifacts.apis.io/nextroll/errors/nextroll-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nextroll-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nextroll/lifecycle/nextroll-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nextroll-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nextroll/lifecycle/nextroll-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nextroll-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nextroll/conformance/nextroll-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextroll-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nextroll/security/nextroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextroll-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nextroll/security/nextroll-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextroll-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/nextroll/well-known/nextroll-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextroll-well-known.yml
- group: build
  href: https://artifacts.apis.io/nextroll/packages/nextroll-packages.yml
  title: ''
  type: Packages
  url: packages/nextroll-packages.yml
- group: agent
  href: https://artifacts.apis.io/nextroll/llms/nextroll-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextroll-llms.txt
- group: operate
  href: https://artifacts.apis.io/nextroll/rate-limits/nextroll-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nextroll-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nextroll/plans/nextroll-plans.yml
  title: ''
  type: Plans
  url: plans/nextroll-plans.yml
- group: design
  href: https://artifacts.apis.io/nextroll/data-model/nextroll-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextroll-data-model.yml
- group: design
  href: https://artifacts.apis.io/nextroll/components/nextroll-components.yml
  title: ''
  type: Components
  url: components/nextroll-components.yml
- group: start
  href: https://artifacts.apis.io/nextroll/sandbox/nextroll-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nextroll-sandbox.yml
- group: other
  href: https://artifacts.apis.io/nextroll/asyncapi/nextroll-s2s-events.yml
  title: ''
  type: EventCatalog
  url: asyncapi/nextroll-s2s-events.yml
- group: agent
  href: https://artifacts.apis.io/nextroll/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nextroll/mcp/nextroll-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nextroll-mcp.yml
- group: build
  href: https://artifacts.apis.io/nextroll/mcp/nextroll-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nextroll-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/nextroll/graphql/nextroll-graphql-reporting-schema.md
  title: ''
  type: GraphQL
  url: graphql/nextroll-graphql-reporting-schema.md
- group: build
  title: ''
  type: Examples
  url: https://apidocs.nextroll.com/crud-api/examples.html
- group: commercial
  href: https://artifacts.apis.io/nextroll/terms/nextroll-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nextroll-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nextroll/privacy/nextroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nextroll/compliance/nextroll-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextroll-compliance.yml
- group: docs
  href: https://artifacts.apis.io/nextroll/ai-preferences/nextroll-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nextroll-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nextroll/data-license/nextroll-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nextroll-data-license.yml
created: '2026-08-01'
description: 'NextRoll, Inc. is a San Francisco-based marketing technology company that operates two brands on a shared machine-learning and identity platform: AdRoll, a cross-channel digital advertising and retargeting platform for ecommerce and D2C marketers, and AdRoll ABM (formerly RollWorks), an account-based marketing platform for B2B demand generation and sales teams. The NextRoll API is the single developer surface behind both brands, served from https://services.adroll.com and split into focused services: a REST CRUD API for organizations, advertisables, campaigns, ad groups, ads, pixels, segments and product feeds; a GraphQL Reporting API that replaces the legacy per-object report endpoints; an Audience API for CRM, custom, composite, lookalike and target-account segments; Prospecting, Geotargeting and User Lists APIs; an ABM Activate/Playbooks API; and a Server-to-Server event API for conversion and engagement events. Developers register applications at developers.nextroll.com
  and authenticate with OAuth 2.0 or a Personal Access Token plus an application API key. In May 2026 NextRoll launched the AdRoll MCP Server, an OAuth 2.1 protected Model Context Protocol endpoint that exposes AdRoll reporting, draft-first campaign creation and ABM account intelligence to AI assistants and agents.'
finops:
- has_sources: true
  method: derived
  name: NextRoll Finops
  primary_unit: ''
  service_category: ''
  slug: nextroll-finops
  template: true
graphqls:
- description: <a id="graphql-reporting-api-schema"></a>
  name: GraphQL Reporting API Schema
  slug: nextroll-graphql-reporting-schema
image: https://www.nextroll.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at services.adroll.com over HTTP.
  name: NextRoll MCP Server
  slug: adroll
modified: '2026-08-14'
name: NextRoll
nav: Providers
network: true
overview: 'NextRoll is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Marketing, and Account Based Marketing.


  The NextRoll catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  NextRoll''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: NextRoll Plans
  plan_count: 7
  slug: nextroll-plans
random_paper: 8
rate_limits:
- limit_count: 2
  name: NextRoll Rate Limits
  slug: nextroll-rate-limits
scopes:
- name: NextRoll Scopes
  scope_count: 2
  slug: nextroll-scopes
  summary_line: 2 scopes · authorizationCode/implicit/password
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 48.3
    discoverability: 80.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 61.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextroll/nextroll-2026-08-07T185216.png
security:
- kind: authentication
  name: NextRoll Authentication
  slug: nextroll-authentication
  summary_line: oauth2/apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: NextRoll Domain Security
  slug: nextroll-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NextRoll Vulnerability Disclosure
  slug: nextroll-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: NextRoll Trust Center
  slug: nextroll-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 5
skills:
- name: Authenticate to the NextRoll API and resolve your Advertisable EID
  slug: nextroll-authenticate-and-first-call
  url: https://artifacts.apis.io/nextroll/skills/nextroll-authenticate-and-first-call.md
- name: Create and populate a CRM audience segment
  slug: nextroll-create-crm-audience
  url: https://artifacts.apis.io/nextroll/skills/nextroll-create-crm-audience.md
- name: Manage an AdRoll ABM Target Account List
  slug: nextroll-manage-target-account-list
  url: https://artifacts.apis.io/nextroll/skills/nextroll-manage-target-account-list.md
- name: Report campaign performance with the GraphQL Reporting API
  slug: nextroll-report-campaign-performance
  url: https://artifacts.apis.io/nextroll/skills/nextroll-report-campaign-performance.md
- name: Send conversions with the Server-to-Server Event API
  slug: nextroll-send-server-to-server-events
  url: https://artifacts.apis.io/nextroll/skills/nextroll-send-server-to-server-events.md
slug: nextroll
tags:
- Company
- Advertising
- AdTech
- Marketing
- Account Based Marketing
- Retargeting
- Audiences
- Campaign Management
- Analytics
- Reporting
- MarTech
- Agents
website: https://www.nextroll.com/
---
