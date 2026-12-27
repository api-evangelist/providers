---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Upcall Agentic Access
  operation_count: 21
  slug: upcall-agentic-access
  summary_line: 21 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server that connects Claude and ChatGPT to an Upcall account as a custom connector after signing in to Upcall. Lets an assistant see campaign progress, call outcom
  name: Upcall MCP Server
  slug: upcall-mcp-server
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Answers API from Upcall, for answers.
  name: Upcall Answers API
  slug: upcall-answers-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Calls API from Upcall, for calls.
  name: Upcall Calls API
  slug: upcall-calls-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Campaigns API from Upcall, for campaigns.
  name: Upcall Campaigns API
  slug: upcall-campaigns-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Contacts API from Upcall, for contacts.
  name: Upcall Contacts API
  slug: upcall-contacts-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The OauthAuthorizedApplications API from Upcall, for oauthauthorizedapplications.
  name: Upcall OAUTH Authorized Applications API
  slug: upcall-oauthauthorizedapplications-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Questions API from Upcall, for questions.
  name: Upcall Questions API
  slug: upcall-questions-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Webhooks API from Upcall, for webhooks.
  name: Upcall Webhooks API
  slug: upcall-webhooks-api
- baseURL: https://api.upcall.com/api/v2
  baseurl_source: declared
  description: The Custom Fields API from Upcall, for custom fields.
  name: Upcall Custom Fields API
  slug: upcall-custom-fields-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/upcall/mcp/upcall-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upcall-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upcall/agentic-access/upcall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upcall-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/upcall/plans/upcall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upcall-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upcall/rules/upcall-rules.yml
  title: ''
  type: Spectral
  url: rules/upcall-rules.yml
- group: design
  href: https://artifacts.apis.io/upcall/vocabulary/upcall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upcall-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/upcall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upcall/data-model/upcall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upcall-data-model.yml
- group: design
  href: https://artifacts.apis.io/upcall/conventions/upcall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upcall-conventions.yml
- group: design
  href: https://artifacts.apis.io/upcall/errors/upcall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upcall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upcall/conformance/upcall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upcall-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upcall/llms/upcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upcall-llms.txt
- group: agent
  href: https://artifacts.apis.io/upcall/well-known/upcall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upcall-well-known.yml
- group: other
  href: https://artifacts.apis.io/upcall/hosts/upcall-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upcall-hosts.yml
- group: build
  href: https://artifacts.apis.io/upcall/integrations/upcall-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upcall-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/upcall/scopes/upcall-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upcall-scopes.yml
- group: auth
  href: https://artifacts.apis.io/upcall/authentication/upcall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upcall-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upcall/security/upcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upcall.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.upcall.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://app.upcall.com/api/v2/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.upcall.com/api/v2/docs
- group: company
  title: ''
  type: Blog
  url: https://www.upcall.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upcall.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.upcall.com/leads/new
- group: start
  title: ''
  type: Login
  url: https://app.upcall.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upcall.com/terms-of-conduct
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upcall.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upcall
- group: build
  title: ''
  type: Integrations
  url: https://www.upcall.com/partners
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.upcall.com/privacy-policy
created: '2026-12-24'
description: 'Upcall is a Y Combinator-backed outbound calling service in Miami, Florida that runs human-powered phone campaigns for sales and marketing teams: real U.S.-based callers qualify leads, set appointments, run warm transfers, phone surveys and market research, with recordings, transcripts and AI call summaries. Developers push contacts into campaigns and read calls, answers and questions back through the Upcall REST API (v2, OAuth2 or API token), receive call results via webhooks, and can connect Claude or ChatGPT to their account through Upcall''s hosted MCP server.'
image: https://static-assets.upcall.com/assets/logo_icon_typo-26339df3f4b1d973659d98b42c23a1d1a1a520fdf635c59f4085b9cb7367ac4d.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.upcall.com requiring OAuth.
  name: Upcall MCP Server
  slug: upcall-mcp-server
modified: '2026-12-24'
name: Upcall
nav: Providers
network: true
overview: 'Upcall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Answers API, Calls API, Campaigns API, and 6 more. Tagged areas include Company, Outbound Calling, Lead Qualification, Call Center, and Sales.


  The Upcall catalog on APIs.io includes 1 Spectral governance ruleset.


  Upcall''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Upcall Plans Pricing
  plan_count: 3
  slug: upcall-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Upcall Rate Limits
  slug: upcall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Upcall API Rules
  rule_count: 40
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 6
  slug: upcall-rules
scopes:
- name: Upcall Scopes
  scope_count: 1
  slug: upcall-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Upcall Authentication
  slug: upcall-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Upcall Domain Security
  slug: upcall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: upcall-call-result-webhooks
  slug: upcall-call-result-webhooks
  url: https://artifacts.apis.io/upcall/skills/upcall-call-result-webhooks.md
- name: upcall-campaign-reporting
  slug: upcall-campaign-reporting
  url: https://artifacts.apis.io/upcall/skills/upcall-campaign-reporting.md
- name: upcall-qualify-leads
  slug: upcall-qualify-leads
  url: https://artifacts.apis.io/upcall/skills/upcall-qualify-leads.md
slug: upcall
tags:
- Company
- Outbound Calling
- Lead Qualification
- Call Center
- Sales
- Telemarketing
- Appointment-Setting
- MCP
website: https://www.upcall.com
---
