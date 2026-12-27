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
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: Parvenu Agentic Access
  operation_count: 161
  slug: parvenu-io-agentic-access
  summary_line: 161 operations · 118 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote MCP server (Streamable HTTP) exposing Parvenu lead sourcing, contact and company lookups, list enrichment, ICP scoring, AI personalization, lists, flows and account tools to AI agents. P
  name: Parvenu MCP Server
  slug: parvenu-mcp
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Free Tools API from Parvenu, for free tools.
  name: Parvenu Free Tools API
  slug: parvenu-io-free-tools-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Identify Website Visitors API from Parvenu, for identify website visitors.
  name: Parvenu Identify Website Visitors API
  slug: parvenu-io-identify-website-visitors-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Job Search Schedules API from Parvenu, for job search schedules.
  name: Parvenu Job Search Schedules API
  slug: parvenu-io-job-search-schedules-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Lists API from Parvenu, for lists.
  name: Parvenu Lists API
  slug: parvenu-io-lists-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: Credit balance, service health, and agent skill pages.
  name: Parvenu Parvenu API - Account & Meta API
  slug: parvenu-io-parvenu-api-account-meta-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: Synchronous. You supply the criteria or identifier, the response body is the data - no list is created and there is nothing to poll. Every route here has a `listname`-based counterpart under Parvenu T
  name: Parvenu Parvenu API - Enrichment API
  slug: parvenu-io-parvenu-api-enrichment-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Parvenu API - Flows API from Parvenu, for parvenu api - flows.
  name: Parvenu Parvenu API - Flows API
  slug: parvenu-io-parvenu-api-flows-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: Synchronous CRUD for ICPs and enrichment run records.
  name: Parvenu Parvenu API - ICP API
  slug: parvenu-io-parvenu-api-icp-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: Poll job status, list metadata, and download results.
  name: Parvenu Parvenu API - Lists & Jobs API
  slug: parvenu-io-parvenu-api-lists-jobs-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: 'Free reference lookups. No credits used. Each route is named for the route it feeds: the `search_company_*` ones return the codes and slugs accepted by /company_search, and /search_lead_locations retu'
  name: Parvenu Parvenu API - Lookups API
  slug: parvenu-io-parvenu-api-lookups-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Parvenu Enrichments API from Parvenu, for parvenu enrichments.
  name: Parvenu Parvenu Enrichments API
  slug: parvenu-io-parvenu-enrichments-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: 'Asynchronous jobs. Each takes a `listname`, hands the work to a downstream worker and returns only a job/list confirmation - not the data. Lifecycle: trigger -> POST /check_list_status -> POST /downlo'
  name: Parvenu Parvenu Triggers API
  slug: parvenu-io-parvenu-triggers-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Privacy API from Parvenu, for privacy.
  name: Parvenu Privacy API
  slug: parvenu-io-privacy-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Running Enrichments API from Parvenu, for running enrichments.
  name: Parvenu Running Enrichments API
  slug: parvenu-io-running-enrichments-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Stop Enrichment API from Parvenu, for stop enrichment.
  name: Parvenu Stop Enrichment API
  slug: parvenu-io-stop-enrichment-api
- baseURL: https://api.parvenu.io
  baseurl_source: declared
  description: The Website Visitors API from Parvenu, for website visitors.
  name: Parvenu Website Visitors API
  slug: parvenu-io-website-visitors-api
artifact_total: 36
asyncapis:
- description: ''
  name: Parvenu Io Webhooks Catalog
  slug: parvenu-io-webhooks-catalog
common:
- group: auth
  title: ''
  type: Security
  url: https://support.parvenu.io/settings/security
- group: agent
  href: https://artifacts.apis.io/parvenu-io/agentic-access/parvenu-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parvenu-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/parvenu-io/rate-limits/parvenu-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parvenu-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parvenu-io/plans/parvenu-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parvenu-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/rules/parvenu-io-rules.yml
  title: ''
  type: Spectral
  url: rules/parvenu-io-rules.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/json-ld/parvenu-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parvenu-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/parvenu-io/vocabulary/parvenu-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parvenu-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parvenu-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/asyncapi/parvenu-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/parvenu-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/data-model/parvenu-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parvenu-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/conventions/parvenu-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parvenu-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/conventions/parvenu-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parvenu-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/parvenu-io/authentication/parvenu-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parvenu-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parvenu-io/scopes/parvenu-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parvenu-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/lifecycle/parvenu-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parvenu-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/errors/parvenu-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/parvenu-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/errors/parvenu-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parvenu-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parvenu-io/conformance/parvenu-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parvenu-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parvenu-io/llms/parvenu-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parvenu-io-llms.txt
- group: build
  href: https://artifacts.apis.io/parvenu-io/mcp/parvenu-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parvenu-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parvenu-io/mcp/parvenu-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parvenu-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parvenu-io/well-known/parvenu-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parvenu-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/parvenu-io/hosts/parvenu-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parvenu-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/parvenu-io/integrations/parvenu-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parvenu-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parvenu-io/vendors/parvenu-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parvenu-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parvenu.io/
- group: auth
  href: https://artifacts.apis.io/parvenu-io/security/parvenu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parvenu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parvenu.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.parvenu.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.parvenu.io/parvenu-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parvenu.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.parvenu.io/getting-started/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.parvenu.io/blog
- group: start
  title: ''
  type: Login
  url: https://www.parvenu.io/login
- group: start
  title: ''
  type: SignUp
  url: https://www.parvenu.io/signups
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parvenu.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parvenu.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parvenu.io/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.parvenu.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParvenuDev
- group: build
  title: ''
  type: Integrations
  url: https://www.parvenu.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.parvenu.io/legal/do-not-sell
- group: other
  title: ''
  type: Subprocessors
  url: https://www.parvenu.io/legal/privacy
created: '2026-12-25'
description: Parvenu is a B2B data and lead generation platform for sales and revenue teams. It finds people and companies, returns verified work emails and mobile numbers, enriches LinkedIn person and company profiles, scores contacts against an ideal customer profile (ICP), generates AI-written outreach personalization, and automates multi-step enrichment with Flows. It is available through a web app, a Chrome extension, a credit-billed REST API keyed by an api_key in the JSON body, and a hosted OAuth-protected MCP server for AI agents.
image: https://cdn.prod.website-files.com/61caefd7f08b9f07790ebdb7/6acd465a69d698571ec6762d_parvenu-share-v2.jpg
json_schemas:
- name: FindHiringManagerListRequest
  property_count: 15
  slug: parvenu-io-find-hiring-manager-list-request
- name: FindHiringManagerRequest
  property_count: 20
  slug: parvenu-io-find-hiring-manager-request
- name: LeadEnrichmentRequest
  property_count: 18
  slug: parvenu-io-lead-enrichment-request
- name: MultiIcpScoreFilteredBody
  property_count: 13
  slug: parvenu-io-multi-icp-score-filtered-body
- name: MultiIcpScoreListBody
  property_count: 16
  slug: parvenu-io-multi-icp-score-list-body
- name: RunEnrichmentBody
  property_count: 20
  slug: parvenu-io-run-enrichment-body
jsonld:
- class_count: 120
  name: Parvenu Io Context
  property_count: 275
  slug: parvenu-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.parvenu.io over streamable HTTP requiring OAuth; 30 tools listed.
  name: Parvenu MCP Server
  slug: io-github-parvenudev-parvenu
modified: '2026-12-25'
name: Parvenu
nav: Providers
network: true
overview: 'Parvenu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Free Tools API, Identify Website Visitors API, Job Search Schedules API, and 14 more. Tagged areas include Company, B2B Data, Data Enrichment, Lead Generation, and Sales Intelligence.


  The Parvenu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Parvenu''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, signup flow, pricing, and 36 more developer resources.'
plans:
- name: Parvenu Plans Pricing
  plan_count: 5
  slug: parvenu-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 9
  name: Parvenu Rate Limits
  slug: parvenu-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Parvenu API Rules
  rule_count: 53
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 17
  slug: parvenu-io-rules
scopes:
- name: Parvenu Scopes
  scope_count: 2
  slug: parvenu-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Parvenu Authentication
  slug: parvenu-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Parvenu Domain Security
  slug: parvenu-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: build-lead-list
  slug: parvenu-io-build-lead-list
  url: https://artifacts.apis.io/parvenu-io/skills/parvenu-io-build-lead-list.md
- name: find-work-email
  slug: parvenu-io-find-work-email
  url: https://artifacts.apis.io/parvenu-io/skills/parvenu-io-find-work-email.md
- name: score-against-icp
  slug: parvenu-io-score-against-icp
  url: https://artifacts.apis.io/parvenu-io/skills/parvenu-io-score-against-icp.md
slug: parvenu-io
tags:
- Company
- B2B Data
- Data Enrichment
- Lead Generation
- Sales Intelligence
- Email Finder
- MCP
- AI Agents
website: https://parvenu.io/
---
