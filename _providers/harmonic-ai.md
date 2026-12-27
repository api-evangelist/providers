---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Harmonic.ai Agentic Access
  operation_count: 118
  slug: harmonic-ai-agentic-access
  summary_line: 118 operations · 67 acting
api_count: 1
apis:
- baseURL: https://api.harmonic.ai/
  baseurl_source: declared
  description: 'REST API for company search, enrichment, saved searches, list management, and bulk operations, plus a full GraphQL endpoint for flexible queries across companies, people, investors, lists, and custom '
  name: Harmonic REST & GraphQL API
  phrasing_intents:
  - id: batch_get_company_by_id_or_urn_companies_get
    intent: Look up companies by ID or URN
    question: How do I fetch several companies at once by their IDs or URNs?
  - id: get_company_by_identifiers_companies_post
    intent: Find a company by website, LinkedIn or other URL
    question: How do I find a company using its website domain?
  - id: global_import_companies_companies_entries_post
    intent: Import companies with custom field values
    question: How do I bulk import companies along with custom field values?
  - id: get_global_custom_fields_companies_custom_fields_get
    intent: List global custom fields for companies
    question: What custom fields are defined for companies?
  - id: create_global_custom_field_companies_custom_field_post
    intent: Create a global company custom field
    question: How do I add a new custom field to company records?
  - id: update_global_custom_field_companies_custom_field_put
    intent: Update a global company custom field
    question: How do I rename a global custom field on companies?
  - id: delete_custom_field_companies_custom_field_delete
    intent: Delete a global company custom field
    question: How do I remove a custom field from company records?
  - id: batch_get_companies_by_id_or_urn_using_post_companies_batchGet_post
    intent: Look up companies by ID or URN in a POST body
    question: How do I fetch companies by URN in a POST request body?
  phrasing_ops: 39
  slug: harmonic-rest-graphql-api
- description: Hosted, agent-native MCP server exposing 40+ tools for enrichment, search, saved searches, lists, investors, network mapping, batch lookup, custom fields, and team. Listed in the Claude Connector stor
  name: Harmonic MCP Server
  slug: harmonic-mcp-server
artifact_total: 26
asyncapis:
- description: ''
  name: Harmonic Ai Event Surface
  slug: harmonic-ai-event-surface
collections:
- collection_type: open
  name: Harmonic.ai Public attachments API
  slug: open-harmonic-ai-attachments-api
- collection_type: open
  name: Harmonic.ai Public companies API
  slug: open-harmonic-ai-companies-api
- collection_type: open
  name: Harmonic.ai Public email_enrichment API
  slug: open-harmonic-ai-email-enrichment-api
- collection_type: open
  name: Harmonic.ai Public enrichment API
  slug: open-harmonic-ai-enrichment-api
- collection_type: open
  name: Harmonic.ai Public investors API
  slug: open-harmonic-ai-investors-api
- collection_type: open
  name: Harmonic.ai Public people API
  slug: open-harmonic-ai-people-api
- collection_type: open
  name: Harmonic.ai Public persons API
  slug: open-harmonic-ai-persons-api
- collection_type: open
  name: Harmonic.ai Public saved_searches API
  slug: open-harmonic-ai-saved-searches-api
- collection_type: open
  name: Harmonic.ai Public search API
  slug: open-harmonic-ai-search-api
common:
- group: other
  href: https://artifacts.apis.io/harmonic-ai/capabilities/harmonic-ai-capability-edges.yml
  title: Harmonic.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/harmonic-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.harmonic.ai/
- group: agent
  href: https://artifacts.apis.io/harmonic-ai/agentic-access/harmonic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harmonic-ai-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.harmonic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://console.harmonic.ai/docs/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://console.harmonic.ai/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://console.harmonic.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.harmonic.ai/
- group: company
  title: ''
  type: Blog
  url: https://harmonic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://harmonic.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.harmonic.ai/signup
- group: start
  title: ''
  type: Login
  url: https://console.harmonic.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harmonic.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harmonic.ai/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/harmonic-ai/harmonic/overview
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harmonic.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://console.harmonic.ai/docs/changelog
- group: agent
  href: https://artifacts.apis.io/harmonic-ai/mcp/harmonic-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/harmonic-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harmonic-ai/llms/harmonic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harmonic-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/harmonic-ai/well-known/harmonic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harmonic-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/authentication/harmonic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harmonic-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/scopes/harmonic-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/harmonic-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/harmonic-ai/conventions/harmonic-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harmonic-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/harmonic-ai/lifecycle/harmonic-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harmonic-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harmonic-ai/conformance/harmonic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harmonic-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/security/harmonic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harmonic-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/harmonic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/harmonic-ai/packages/harmonic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/harmonic-ai-packages.yml
- group: operate
  href: https://artifacts.apis.io/harmonic-ai/rate-limits/harmonic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harmonic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harmonic-ai/plans/harmonic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harmonic-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harmonic-ai/changelog/harmonic-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harmonic-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/security/harmonic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harmonic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/security/harmonic-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/harmonic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harmonic-ai/conformance/harmonic-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/harmonic-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/harmonic-ai/terms/harmonic-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harmonic-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harmonic-ai/privacy/harmonic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harmonic-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harmonic-ai/eligibility/harmonic-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harmonic-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harmonic-ai/ai-preferences/harmonic-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harmonic-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harmonic-ai/data-license/harmonic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harmonic-ai-data-license.yml
created: '2026-07-22'
description: Startup discovery and intelligence platform built on a proprietary database of 30M+ companies and 200M+ people, offering real-time funding data, headcount/traction metrics, team composition, and investor relationships via REST, GraphQL, and a hosted MCP server. Used by venture capital, growth equity, corporate development, and go-to-market teams to find, research, and qualify startups programmatically or through the console web app, Chrome extension, bulk data exports (BigQuery/Snowflake/S3), and CRM integrations (Salesforce/HubSpot/Affinity).
finops:
- has_sources: true
  method: derived
  name: Harmonic.ai Finops
  primary_unit: ''
  service_category: ''
  slug: harmonic-ai-finops
  template: true
image: https://cdn.prod.website-files.com/6107b1101d4d3e748743f234/65f31ad2b4ac6cf0cb8bd691_og-img.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.api.harmonic.ai over HTTP; 23 tools listed.
  name: Harmonic.ai MCP Server
  slug: harmonic
modified: '2026-08-14'
name: Harmonic.ai
nav: Providers
network: true
overview: 'Harmonic.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Harmonic REST & GraphQL API, and 1 more. Tagged areas include Startup Intelligence, Venture Capital, Company Data, People Data, and Investor Data.


  The Harmonic.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Harmonic.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Harmonic.ai Plans Pricing
  plan_count: 3
  slug: harmonic-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Harmonic.ai Rate Limits
  slug: harmonic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Harmonic.ai API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 8
  slug: harmonic-ai-rules
scopes:
- name: Harmonic.ai Scopes
  scope_count: 2
  slug: harmonic-ai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.6
  coverage:
    artifact_dirs: 41
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/harmonic-ai/harmonic-ai-2026-07-25T220821.png
security:
- kind: authentication
  name: Harmonic.ai Authentication
  slug: harmonic-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Harmonic.ai Domain Security
  slug: harmonic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Harmonic.ai Vulnerability Disclosure
  slug: harmonic-ai-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: Attach a document to an investor record
  slug: harmonic-ai-attach-a-document-to-an-investor
  url: https://artifacts.apis.io/harmonic-ai/skills/harmonic-ai-attach-a-document-to-an-investor.md
- name: Build and populate a company watchlist
  slug: harmonic-ai-build-and-populate-a-watchlist
  url: https://artifacts.apis.io/harmonic-ai/skills/harmonic-ai-build-and-populate-a-watchlist.md
- name: Enrich a company
  slug: harmonic-ai-enrich-a-company
  url: https://artifacts.apis.io/harmonic-ai/skills/harmonic-ai-enrich-a-company.md
- name: Natural-language company search
  slug: harmonic-ai-natural-language-company-search
  url: https://artifacts.apis.io/harmonic-ai/skills/harmonic-ai-natural-language-company-search.md
slug: harmonic-ai
tags:
- Startup Intelligence
- Venture Capital
- Company Data
- People Data
- Investor Data
- Funding Data
- Data Enrichment
- Sales Intelligence
- Market Intelligence
- GraphQL
- MCP
- Agent-Native
website: https://www.harmonic.ai/
---
