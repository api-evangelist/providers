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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: datahyena-com Agentic Access
  operation_count: 10
  slug: datahyena-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: Public API providing funding, acquisition, executive move, and hiring signals.
  name: Datahyena Public API
  slug: datahyena-public-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Acquisition and merger signals with acquirer, target, amount, and source context.
  name: datahyena-com Acquisitions API
  phrasing_intents:
  - id: acquisitions_list
    intent: List acquisitions and mergers
    question: Which companies have been acquired or merged in the last quarter?
  phrasing_ops: 1
  slug: datahyena-com-acquisitions-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Company directory records with search and firmographic filters.
  name: datahyena-com Companies API
  phrasing_intents:
  - id: companies_list
    intent: Search companies
    question: Which companies raised over $100 million in the last year?
  - id: company_timeline_single
    intent: Get one company's timeline
    question: What investors and funding events has a company had?
  - id: company_timeline_bulk
    intent: Resolve many company timelines in one call
    question: How many company records and events does one timeline credit cover, and what happens to the rest?
  - id: company_hiring_single
    intent: Get one company's hiring profile
    question: What roles are open at a company right now?
  - id: company_hiring_bulk
    intent: Get hiring profiles for many companies
    question: Can I profile hiring at a batch of companies in one request?
  phrasing_ops: 5
  slug: datahyena-com-companies-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Executive job-change signals across tracked companies and people.
  name: datahyena-com Exec Moves API
  phrasing_intents:
  - id: exec_moves_list
    intent: List executive moves
    question: Who was promoted or left a company recently?
  phrasing_ops: 1
  slug: datahyena-com-exec-moves-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Funding rounds with company, investors, amount, round, and source context.
  name: datahyena-com Funding Events API
  phrasing_intents:
  - id: funding_events_list
    intent: List funding events
    question: Which companies raised funding in a given round?
  phrasing_ops: 1
  slug: datahyena-com-funding-events-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: 'Hiring signals from company job boards: leadership openings, founding roles, team scaling, technology hiring (beta) and hard-to-fill roles, plus each company''s current hiring profile. Build-outs, surg'
  name: datahyena-com Hiring Signals API
  phrasing_intents:
  - id: hiring_signals_list
    intent: List hiring signals from job boards
    question: What leadership and founding roles are showing up on companies' job boards?
  phrasing_ops: 1
  slug: datahyena-com-hiring-signals-api
- baseURL: https://api.datahyena.com
  baseurl_source: declared
  description: Investor directory records with search, type, country, and domain filters.
  name: datahyena-com Investors API
  phrasing_intents:
  - id: investors_list
    intent: Search investors
    question: Which venture funds have invested in companies in a given country?
  phrasing_ops: 1
  slug: datahyena-com-investors-api
artifact_total: 25
asyncapis:
- description: ''
  name: Datahyena Com Webhooks
  slug: datahyena-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/datahyena-com/capabilities/datahyena-com-capability-edges.yml
  title: datahyena-com Business Capability Map
  type: CapabilityMap
  url: capabilities/datahyena-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datahyena-com/agentic-access/datahyena-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datahyena-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/datahyena-com/rate-limits/datahyena-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datahyena-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datahyena-com/plans/datahyena-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datahyena-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/rules/datahyena-com-rules.yml
  title: ''
  type: Spectral
  url: rules/datahyena-com-rules.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/json-ld/datahyena-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datahyena-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/datahyena-com/vocabulary/datahyena-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datahyena-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datahyena-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/asyncapi/datahyena-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/datahyena-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/data-model/datahyena-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datahyena-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/conventions/datahyena-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datahyena-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datahyena-com/authentication/datahyena-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datahyena-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/errors/datahyena-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datahyena-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datahyena-com/conformance/datahyena-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datahyena-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datahyena-com/llms/datahyena-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datahyena-com-llms.txt
- group: build
  href: https://artifacts.apis.io/datahyena-com/mcp/datahyena-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/datahyena-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datahyena-com/mcp/datahyena-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datahyena-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datahyena-com/well-known/datahyena-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datahyena-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/datahyena-com/hosts/datahyena-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datahyena-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/datahyena-com/vendors/datahyena-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datahyena-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://datahyena.com/docs/guides/quick-start
- group: auth
  href: https://artifacts.apis.io/datahyena-com/security/datahyena-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datahyena-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datahyena.com/
- group: docs
  title: ''
  type: Documentation
  url: https://datahyena.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://datahyena.com/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://datahyena.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://datahyena.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datahyena.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datahyena.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://datahyena.com/contact/
- group: commercial
  href: https://artifacts.apis.io/datahyena-com/terms/datahyena-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datahyena-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datahyena-com/privacy/datahyena-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datahyena-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datahyena-com/eligibility/datahyena-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datahyena-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datahyena-com/ai-preferences/datahyena-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datahyena-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datahyena-com/data-license/datahyena-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datahyena-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://datahyena.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Datahyena provides a focused company‑event signal API delivering clean, structured data on funding rounds, acquisitions, executive moves, and hiring signals. Over 100,000 companies and 50,000+ funding events are covered, with REST endpoints, webhooks, and MCP support. The service offers credit‑based pricing, a free tier, and extensive documentation for developers and sales teams.
finops:
- has_sources: true
  method: derived
  name: datahyena-com Finops
  primary_unit: subscription
  service_category: ''
  slug: datahyena-com-finops
  template: false
image: https://datahyena.com/og/index.png
json_schemas:
- name: HiringProfileDto
  property_count: 11
  slug: datahyena-com-hiring-profile-dto
- name: PublicAcquisitionEventResponseItem
  property_count: 12
  slug: datahyena-com-public-acquisition-event-response-item
- name: PublicCompanyDto
  property_count: 19
  slug: datahyena-com-public-company-dto
- name: PublicFundingEventResponseItem
  property_count: 11
  slug: datahyena-com-public-funding-event-response-item
- name: PublicHiringSignalResponseItem
  property_count: 15
  slug: datahyena-com-public-hiring-signal-response-item
- name: PublicInvestorResponseItem
  property_count: 10
  slug: datahyena-com-public-investor-response-item
jsonld:
- class_count: 67
  name: Datahyena Com Context
  property_count: 160
  slug: datahyena-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.datahyena.com requiring OAuth.
  name: datahyena-com MCP Server
  slug: datahyena-com-mcp-yml
modified: '2026-10-30'
name: datahyena-com
nav: Providers
network: true
overview: 'datahyena-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Acquisitions API, Companies API, Exec Moves API, and 4 more. Tagged areas include Company, Data, Funding, M&A, and Hiring.


  The datahyena-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  datahyena-com''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: datahyena-com Plans Pricing
  plan_count: 4
  slug: datahyena-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: datahyena-com Rate Limits
  slug: datahyena-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: datahyena-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: datahyena-com-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.88
  coverage:
    artifact_dirs: 47
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: datahyena-com Authentication
  slug: datahyena-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: datahyena-com Domain Security
  slug: datahyena-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: datahyena-com-fetch-company-timelines
  slug: datahyena-com-fetch-company-timelines
  url: https://artifacts.apis.io/datahyena-com/skills/datahyena-com-fetch-company-timelines.md
- name: integrate-datahyena
  slug: datahyena-com-integrate-datahyena
  url: https://artifacts.apis.io/datahyena-com/skills/datahyena-com-integrate-datahyena.md
slug: datahyena-com
tags:
- Company
- Data
- Funding
- M&A
- Hiring
website: https://datahyena.com/
---
