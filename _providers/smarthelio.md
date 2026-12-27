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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SmartHelio Agentic Access
  operation_count: 14
  slug: smarthelio-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 2
apis:
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The Admin API from SmartHelio, for admin.
  name: SmartHelio Admin API
  slug: smarthelio-admin-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The GetAgentContext API from SmartHelio, for getagentcontext.
  name: SmartHelio Get Agent Context API
  slug: smarthelio-getagentcontext-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The Health API from SmartHelio, for health.
  name: SmartHelio Health API
  slug: smarthelio-health-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The Llm Chat API from SmartHelio, for llm chat.
  name: SmartHelio Llm Chat API
  slug: smarthelio-llm-chat-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The Threads API from SmartHelio, for threads.
  name: SmartHelio Threads API
  slug: smarthelio-threads-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The UpdateAgentContext API from SmartHelio, for updateagentcontext.
  name: SmartHelio Update Agent Context API
  slug: smarthelio-updateagentcontext-api
- baseURL: https://gaia-agent.smarthelio.earth
  baseurl_source: declared
  description: The Usage API from SmartHelio, for usage.
  name: SmartHelio Usage API
  slug: smarthelio-usage-api
artifact_total: 21
common:
- group: build
  href: https://artifacts.apis.io/smarthelio/integrations/smarthelio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smarthelio-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/smarthelio/agentic-access/smarthelio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarthelio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smarthelio/plans/smarthelio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarthelio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/rules/smarthelio-rules.yml
  title: ''
  type: Spectral
  url: rules/smarthelio-rules.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/json-ld/smarthelio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarthelio-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarthelio/vocabulary/smarthelio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarthelio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smarthelio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/data-model/smarthelio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarthelio-data-model.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/conventions/smarthelio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smarthelio-conventions.yml
- group: auth
  href: https://artifacts.apis.io/smarthelio/authentication/smarthelio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarthelio-authentication.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/errors/smarthelio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarthelio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarthelio/conformance/smarthelio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarthelio-conformance.yml
- group: other
  href: https://artifacts.apis.io/smarthelio/hosts/smarthelio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smarthelio-hosts.yml
- group: other
  href: https://artifacts.apis.io/smarthelio/vendors/smarthelio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smarthelio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/smarthelio/security/smarthelio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarthelio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smarthelio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://smarthelio.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smarthelio.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://smarthelio.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://smarthelio.com/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmartHelio
- group: operate
  title: ''
  type: Contact
  url: https://smarthelio.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartheliotech/
- group: other
  title: ''
  type: X
  url: https://x.com/smarthelioIOT
- group: company
  title: ''
  type: About
  url: https://smarthelio.com/about/
- group: company
  title: ''
  type: Careers
  url: https://smarthelio.com/careers/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://smarthelio.com/privacy/
created: '2026-12-23'
description: SmartHelio is a Swiss-founded, Y Combinator-backed climate-tech company (offices in Prilly, Switzerland; Lewes, Delaware; and Noida, India) that builds physics-informed AI software for solar and battery energy storage (BESS) operations. Its products include GAIA, an operational agent for solar and storage portfolios (with a GAIA MCP server in beta, access on request), Autopilot predictive monitoring software, one-time AI audits and CRA long-term forecasting. SmartHelio integrates with customers' SCADA/CMS and monitoring platforms via API, and publishes the backend API of its GAIA Lens Chrome extension as a FastAPI-generated OpenAPI document.
image: https://smarthelio.com/wp-content/uploads/gaia_mcp_solar_bess_analysis.webp
json_schemas:
- name: DistinctUserUsage
  property_count: 4
  slug: smarthelio-distinct-user-usage
- name: LlmChatRequest
  property_count: 5
  slug: smarthelio-llm-chat-request
- name: ThreadMessage
  property_count: 4
  slug: smarthelio-thread-message
- name: ThreadMessagesAdminRequest
  property_count: 5
  slug: smarthelio-thread-messages-admin-request
- name: UsageEvent
  property_count: 7
  slug: smarthelio-usage-event
- name: UsageUserRequest
  property_count: 4
  slug: smarthelio-usage-user-request
jsonld:
- class_count: 22
  name: Smarthelio Context
  property_count: 38
  slug: smarthelio-context
layout: provider
modified: '2026-12-23'
name: SmartHelio
nav: Providers
network: true
overview: 'SmartHelio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Admin API, Get Agent Context API, Health API, and 4 more. Tagged areas include Company, Solar, Energy, Battery Storage, and Predictive Maintenance.


  The SmartHelio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SmartHelio''s developer surface includes authentication, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: SmartHelio Plans Pricing
  plan_count: 3
  slug: smarthelio-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: SmartHelio Rate Limits
  slug: smarthelio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SmartHelio API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 3
  slug: smarthelio-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 13.2
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 32.0
    discoverability: 67.9
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SmartHelio Authentication
  slug: smarthelio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SmartHelio Domain Security
  slug: smarthelio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: smarthelio-get-thread-messages
  slug: smarthelio-get-thread-messages
  url: https://artifacts.apis.io/smarthelio/skills/smarthelio-get-thread-messages.md
slug: smarthelio
tags:
- Company
- Solar
- Energy
- Battery Storage
- Predictive Maintenance
- Artificial Intelligence
- Analytics
- Renewable Energy
website: https://smarthelio.com/
---
