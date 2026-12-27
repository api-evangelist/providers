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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 2
  name: Mapsdata Agentic Access
  operation_count: 83
  slug: mapsdata-io-agentic-access
  summary_line: 83 operations · 37 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server, authorized with OAuth 2.1, exposing tools to check the account, find locations and categories, preview and start Google Maps searches, enrich supplied businesses, an
  name: Mapsdata MCP Server
  slug: mapsdata-mcp-server
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The authentication API from Mapsdata, for authentication.
  name: Mapsdata Authentication API
  slug: mapsdata-io-authentication-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The billing API from Mapsdata, for billing.
  name: Mapsdata Billing API
  slug: mapsdata-io-billing-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Businesses API from Mapsdata, for businesses.
  name: Mapsdata Businesses API
  slug: mapsdata-io-businesses-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Categories API from Mapsdata, for categories.
  name: Mapsdata Categories API
  slug: mapsdata-io-categories-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Config API from Mapsdata, for config.
  name: Mapsdata Config API
  slug: mapsdata-io-config-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The developer API from Mapsdata, for developer.
  name: Mapsdata Developer API
  slug: mapsdata-io-developer-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The feedback API from Mapsdata, for feedback.
  name: Mapsdata Feedback API
  slug: mapsdata-io-feedback-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Health API from Mapsdata, for health.
  name: Mapsdata Health API
  slug: mapsdata-io-health-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Lead Lists API from Mapsdata, for lead lists.
  name: Mapsdata Lead Lists API
  slug: mapsdata-io-lead-lists-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The Locations API from Mapsdata, for locations.
  name: Mapsdata Locations API
  slug: mapsdata-io-locations-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The mcp-oauth API from Mapsdata, for mcp-oauth.
  name: Mapsdata MCP OAUTH API
  slug: mapsdata-io-mcp-oauth-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The public-api API from Mapsdata, for public-api.
  name: Mapsdata Public API
  slug: mapsdata-io-public-api-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The webhooks API from Mapsdata, for webhooks.
  name: Mapsdata Webhooks API
  slug: mapsdata-io-webhooks-api
- baseURL: https://www.mapsdata.io
  baseurl_source: declared
  description: The workspace API from Mapsdata, for workspace.
  name: Mapsdata Workspace API
  slug: mapsdata-io-workspace-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/mapsdata-io/agentic-access/mapsdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mapsdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mapsdata-io/rate-limits/mapsdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapsdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mapsdata-io/plans/mapsdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapsdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/rules/mapsdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mapsdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/json-ld/mapsdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mapsdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mapsdata-io/vocabulary/mapsdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mapsdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mapsdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/data-model/mapsdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mapsdata-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mapsdata-io/changelog/mapsdata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mapsdata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/conventions/mapsdata-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mapsdata-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/conventions/mapsdata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mapsdata-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mapsdata-io/authentication/mapsdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mapsdata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mapsdata-io/scopes/mapsdata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mapsdata-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mapsdata-io/lifecycle/mapsdata-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mapsdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/lifecycle/mapsdata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mapsdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/errors/mapsdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mapsdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mapsdata-io/conformance/mapsdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapsdata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mapsdata-io/overlays/mapsdata-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mapsdata-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mapsdata-io/llms/mapsdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapsdata-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mapsdata-io/mcp/mapsdata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mapsdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mapsdata-io/mcp/mapsdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mapsdata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mapsdata-io/well-known/mapsdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mapsdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mapsdata-io/hosts/mapsdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mapsdata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mapsdata-io/integrations/mapsdata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mapsdata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mapsdata-io/vendors/mapsdata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mapsdata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mapsdata-io/security/mapsdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapsdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mapsdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mapsdata.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mapsdata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.mapsdata.io/docs/reference/data-fields
- group: company
  title: ''
  type: Blog
  url: https://www.mapsdata.io/blog
- group: start
  title: ''
  type: Login
  url: https://www.mapsdata.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mapsdata.io/docs/reference/plans-and-credits
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mapsdata.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapsdata.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.mapsdata.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mapsdata-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mapsdata.io/updates
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.mapsdata.io/privacy
created: '2026-12-25'
description: Mapsdata turns live Google Maps business searches into outreach-ready local lead lists. It discovers businesses by category and location and enriches them across 13+ sources with owner and decision-maker names, business and owner emails, direct owner phones, social profiles and email and phone verification, priced on a Pay on Find credit model. Developers reach the same jobs, credits and results through a REST API authenticated with an x-api-key header and a remote MCP server for ChatGPT, Claude, Cursor and other agents.
image: https://www.mapsdata.io/hero.png
json_schemas:
- name: BillingAccountOut
  property_count: 27
  slug: mapsdata-io-billing-account-out
- name: EnrichmentBusiness
  property_count: 6
  slug: mapsdata-io-enrichment-business
- name: LeadDetail
  property_count: 64
  slug: mapsdata-io-lead-detail
- name: LeadListCreatedOut
  property_count: 18
  slug: mapsdata-io-lead-list-created-out
- name: LeadListOut
  property_count: 16
  slug: mapsdata-io-lead-list-out
- name: LeadOut
  property_count: 63
  slug: mapsdata-io-lead-out
jsonld:
- class_count: 63
  name: Mapsdata Io Context
  property_count: 246
  slug: mapsdata-io-context
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server for Google Maps business search and contact enrichment, sharing the account, credits, jobs and results of the dashboard and REST API.
  name: Mapsdata MCP Server
  slug: mapsdata-mcp-server
modified: '2026-12-25'
name: Mapsdata
nav: Providers
network: true
overview: 'Mapsdata publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Authentication API, Billing API, Businesses API, and 12 more. Tagged areas include Company, Google Maps, Lead Generation, Data Enrichment, and Local Business Data.


  The Mapsdata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mapsdata''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Mapsdata Plans Pricing
  plan_count: 3
  slug: mapsdata-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Mapsdata Rate Limits
  slug: mapsdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Mapsdata API Rules
  rule_count: 40
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 6
  slug: mapsdata-io-rules
scopes:
- name: Mapsdata Scopes
  scope_count: 2
  slug: mapsdata-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mapsdata Authentication
  slug: mapsdata-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mapsdata Domain Security
  slug: mapsdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: mapsdata-io-business-search
  slug: mapsdata-io-business-search
  url: https://artifacts.apis.io/mapsdata-io/skills/mapsdata-io-business-search.md
- name: mapsdata-io-enrich-businesses
  slug: mapsdata-io-enrich-businesses
  url: https://artifacts.apis.io/mapsdata-io/skills/mapsdata-io-enrich-businesses.md
slug: mapsdata-io
tags:
- Company
- Google Maps
- Lead Generation
- Data Enrichment
- Local Business Data
- Sales Prospecting
- MCP
website: https://www.mapsdata.io/
---
