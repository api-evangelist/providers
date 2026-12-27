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
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: GetLeads Agentic Access
  operation_count: 88
  slug: getleads-io-agentic-access
  summary_line: 88 operations · 43 acting
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) giving AI agents search, enrichment, signals, exports and HeyReach actions over the GetLeads database. Authenticates with OAuth 2.1 (PKCE, dynami
  name: GetLeads MCP Server
  slug: getleads-mcp
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: Bulk email validation (wallet-funded, InboxTrue)
  name: GetLeads Email API
  slug: getleads-io-email-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Enrich API from GetLeads, for enrich.
  name: GetLeads Enrich API
  slug: getleads-io-enrich-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Followers API from GetLeads, for followers.
  name: GetLeads Followers API
  slug: getleads-io-followers-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: Job-posting search and company hiring enrichment
  name: GetLeads Jobs API
  slug: getleads-io-jobs-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Lookup API from GetLeads, for lookup.
  name: GetLeads Lookup API
  slug: getleads-io-lookup-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Profile Monitoring API from GetLeads, for profile monitoring.
  name: GetLeads Profile Monitoring API
  slug: getleads-io-profile-monitoring-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Search API from GetLeads, for search.
  name: GetLeads Search API
  slug: getleads-io-search-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Signals API from GetLeads, for signals.
  name: GetLeads Signals API
  slug: getleads-io-signals-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: Social engagement scraping when enabled, with a distinct-post allowance and no wallet charge. Unlimited is included under fair use; trial and 10k plans pay plan credits per new lead.
  name: GetLeads Social Engagement API
  slug: getleads-io-social-engagement-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Usage API from GetLeads, for usage.
  name: GetLeads Usage API
  slug: getleads-io-usage-api
- baseURL: https://app.getleads.io
  baseurl_source: declared
  description: The Zeroclick API from GetLeads, for zeroclick.
  name: GetLeads Zeroclick API
  slug: getleads-io-zeroclick-api
artifact_total: 32
asyncapis:
- description: ''
  name: Getleads Io Webhooks
  slug: getleads-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.getleads.io/sign-in
- group: design
  href: https://artifacts.apis.io/getleads-io/asyncapi/getleads-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getleads-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/getleads-io/agentic-access/getleads-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getleads-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getleads-io/rate-limits/getleads-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getleads-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getleads-io/plans/getleads-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getleads-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/rules/getleads-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getleads-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/json-ld/getleads-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getleads-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getleads-io/vocabulary/getleads-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getleads-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getleads-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/data-model/getleads-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getleads-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/getleads-io/cli/getleads-io-cli.yml
  title: ''
  type: CLI
  url: cli/getleads-io-cli.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/conventions/getleads-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getleads-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/getleads-io/sandbox/getleads-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getleads-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/getleads-io/scopes/getleads-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getleads-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.getleads.io/docs.txt
- group: design
  href: https://artifacts.apis.io/getleads-io/lifecycle/getleads-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getleads-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/errors/getleads-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getleads-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/errors/getleads-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getleads-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getleads-io/conformance/getleads-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getleads-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getleads-io/llms/getleads-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getleads-io-llms.txt
- group: build
  href: https://artifacts.apis.io/getleads-io/mcp/getleads-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getleads-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getleads-io/mcp/getleads-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getleads-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getleads-io/well-known/getleads-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getleads-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getleads-io/hosts/getleads-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getleads-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getleads-io/integrations/getleads-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getleads-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getleads-io/vendors/getleads-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getleads-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getleads-io/packages/getleads-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getleads-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getleads-io/packages/getleads-io-packages.yml
  title: ''
  type: Packages
  url: packages/getleads-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/getleads-io/authentication/getleads-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getleads-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.getleads.io/
- group: auth
  href: https://artifacts.apis.io/getleads-io/security/getleads-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getleads-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.getleads.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.getleads.io/docs.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getleads.io/thinking-mode/
- group: company
  title: ''
  type: Blog
  url: https://www.getleads.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getleads.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.getleads.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.getleads.io/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getleads.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getleads.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.getleads.io/privacy/
created: '2026-12-25'
description: GetLeads (getleads.io) is a B2B lead database built for AI agents and developers. It exposes contact and company search, person enrichment from LinkedIn URLs, work emails or name plus company, reverse phone and personal-email lookup, colleague and decision-maker lookup, Google Maps local-business search, job-post search, funding and acquisition signals, social engagement and profile monitoring signals, company follower scrapes and email verification. Access is through a REST API at app.getleads.io (API key, glb_live_ prefix), a remote MCP server with OAuth 2.1, a zero-auth preview REST endpoint and preview MCP server, and the @getleads/cli command-line client. Pricing is a flat monthly Unlimited plan with fair-use caps.
image: https://www.getleads.io/apple-touch-icon.png
json_schemas:
- name: EngagementLead
  property_count: 20
  slug: getleads-io-engagement-lead
- name: EngagementPost
  property_count: 20
  slug: getleads-io-engagement-post
- name: FundingSignalInput
  property_count: 14
  slug: getleads-io-funding-signal-input
- name: JobPosting
  property_count: 23
  slug: getleads-io-job-posting
- name: JobSignalFilters
  property_count: 25
  slug: getleads-io-job-signal-filters
- name: SearchFilters
  property_count: 69
  slug: getleads-io-search-filters
jsonld:
- class_count: 32
  name: Getleads Io Context
  property_count: 285
  slug: getleads-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.getleads.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: GetLeads MCP Server
  slug: getleads-mcp-server
modified: '2026-12-25'
name: GetLeads
nav: Providers
network: true
overview: 'GetLeads publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Email API, Enrich API, Followers API, and 9 more. Tagged areas include Company, B2B Data, Lead Generation, Contact Data, and Data Enrichment.


  The GetLeads catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GetLeads'' developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: GetLeads Plans Pricing
  plan_count: 4
  slug: getleads-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 9
  name: GetLeads Rate Limits
  slug: getleads-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: GetLeads API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 11
  slug: getleads-io-rules
scopes:
- name: GetLeads Scopes
  scope_count: 2
  slug: getleads-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.85
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 76.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
    score: 38.9
security:
- kind: authentication
  name: GetLeads Authentication
  slug: getleads-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GetLeads Domain Security
  slug: getleads-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: getleads-io-build-contact-list
  slug: getleads-io-build-contact-list
  url: https://artifacts.apis.io/getleads-io/skills/getleads-io-build-contact-list.md
- name: getleads-io-engagement-signals-webhook
  slug: getleads-io-engagement-signals-webhook
  url: https://artifacts.apis.io/getleads-io/skills/getleads-io-engagement-signals-webhook.md
- name: getleads-io-enrich-people
  slug: getleads-io-enrich-people
  url: https://artifacts.apis.io/getleads-io/skills/getleads-io-enrich-people.md
- name: getleads-io-verify-emails
  slug: getleads-io-verify-emails
  url: https://artifacts.apis.io/getleads-io/skills/getleads-io-verify-emails.md
slug: getleads-io
tags:
- Company
- B2B Data
- Lead Generation
- Contact Data
- Data Enrichment
- Sales Intelligence
- MCP
- Agent-Native
- Email Verification
- Signals
website: https://www.getleads.io/
---
