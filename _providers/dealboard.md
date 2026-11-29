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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Dealboard Agentic Access
  operation_count: 39
  slug: dealboard-agentic-access
  summary_line: 39 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Deals API from Dealboard — 1 operation(s) for deals.
  name: Dealboard Deals API
  slug: dealboard-deals-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Reports API from Dealboard — 1 operation(s) for reports.
  name: Dealboard Reports API
  slug: dealboard-reports-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Templates API from Dealboard — 1 operation(s) for templates.
  name: Dealboard Templates API
  slug: dealboard-templates-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Auth API from Dealboard — 1 operation(s) for auth.
  name: Dealboard Auth API
  slug: dealboard-auth-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Boards API from Dealboard — 3 operation(s) for boards.
  name: Dealboard Boards API
  slug: dealboard-boards-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Dealboard API API from Dealboard — 2 operation(s) for dealboard api.
  name: Dealboard Dealboard API
  slug: dealboard-dealboard-api-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Leads API from Dealboard — 3 operation(s) for leads.
  name: Dealboard Leads API
  slug: dealboard-leads-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Match API from Dealboard — 1 operation(s) for match.
  name: Dealboard Match API
  slug: dealboard-match-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Notes API from Dealboard — 3 operation(s) for notes.
  name: Dealboard Notes API
  slug: dealboard-notes-api
- baseURL: https://app.getdealboard.com
  baseurl_source: declared
  description: The Webhooks API from Dealboard — 2 operation(s) for webhooks.
  name: Dealboard Webhooks API
  slug: dealboard-webhooks-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/dealboard/agentic-access/dealboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dealboard-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dealboard/json-ld/dealboard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dealboard-context.jsonld
- group: design
  href: https://artifacts.apis.io/dealboard/vocabulary/dealboard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dealboard-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dealboard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dealboard/data-model/dealboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dealboard-data-model.yml
- group: design
  href: https://artifacts.apis.io/dealboard/conventions/dealboard-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dealboard-conventions.yml
- group: design
  href: https://artifacts.apis.io/dealboard/conventions/dealboard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealboard-conventions.yml
- group: design
  href: https://artifacts.apis.io/dealboard/errors/dealboard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dealboard-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/dealboard/mcp/dealboard-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dealboard-hosted-mcp.yml
- group: build
  href: https://artifacts.apis.io/dealboard/integrations/dealboard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dealboard-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/dealboard/authentication/dealboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dealboard-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dealboard/mcp/dealboard-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/dealboard-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/dealboard/plans/dealboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealboard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dealboard/rules/dealboard-rules.yml
  title: ''
  type: Spectral
  url: rules/dealboard-rules.yml
- group: operate
  href: https://artifacts.apis.io/dealboard/changelog/dealboard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dealboard-changelog.yml
- group: design
  href: https://artifacts.apis.io/dealboard/conformance/dealboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dealboard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dealboard/llms/dealboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealboard-llms.txt
- group: agent
  href: https://artifacts.apis.io/dealboard/well-known/dealboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dealboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/dealboard/hosts/dealboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealboard-hosts.yml
- group: other
  href: https://artifacts.apis.io/dealboard/vendors/dealboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dealboard-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getdealboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getdealboard.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getdealboard.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.getdealboard.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getdealboard.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://getdealboard.com/developers/reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getdealboard
- group: auth
  href: https://artifacts.apis.io/dealboard/security/dealboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdealboard.com
- group: docs
  title: ''
  type: Documentation
  url: https://getdealboard.com/developers/
- group: commercial
  href: https://artifacts.apis.io/dealboard/terms/dealboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dealboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dealboard/privacy/dealboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dealboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dealboard/eligibility/dealboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dealboard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dealboard/ai-preferences/dealboard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dealboard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dealboard/data-license/dealboard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dealboard-data-license.yml
created: '2026-10-15'
description: Dealboard is a visual sales pipeline and CRM platform that automatically captures emails, meetings, and call notes into deals. It integrates with Gmail, Google Calendar, and AI tools like ChatGPT, Claude, and Grok, offering a REST API for reading and writing deals, leads, and pipeline data. Users can get started for free without a credit card, and the service provides webhooks and an MCP server for AI agents.
image: https://getdealboard.com/og/home.png
json_schemas:
- name: Deal
  property_count: 19
  slug: dealboard-deal
- name: LeadEnrichment
  property_count: 13
  slug: dealboard-lead-enrichment
- name: Lead
  property_count: 11
  slug: dealboard-lead
- name: Me
  property_count: 4
  slug: dealboard-me
- name: Note
  property_count: 10
  slug: dealboard-note
- name: Webhook
  property_count: 11
  slug: dealboard-webhook
jsonld:
- class_count: 15
  name: Dealboard Context
  property_count: 68
  slug: dealboard-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.getdealboard.com requiring OAuth.
  name: Dealboard MCP Server
  slug: dealboard-hosted-mcp-yml
modified: '2026-10-15'
name: Dealboard
nav: Providers
network: true
overview: 'Dealboard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Deals API, Reports API, Templates API, and 7 more. Tagged areas include Company, CRM, Sales, Artificial Intelligence, and Integration.


  The Dealboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dealboard''s developer surface includes authentication, changelog, pricing, API reference, documentation, and 30 more developer resources.'
plans:
- name: Dealboard Plans Pricing
  plan_count: 2
  slug: dealboard-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Dealboard API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 3
  slug: dealboard-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 50.2
    developer_ergonomics: 39.9
    discoverability: 85.0
    operational_transparency: 19.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 54.5
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dealboard/dealboard-2026-11-03T130345.png
security:
- kind: authentication
  name: Dealboard Authentication
  slug: dealboard-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dealboard Domain Security
  slug: dealboard-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: create-lead
  slug: dealboard-create-lead
slug: dealboard
tags:
- Company
- CRM
- Sales
- Artificial Intelligence
- Integration
website: https://getdealboard.com
---
