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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Rezora IO Agentic Access
  operation_count: 28
  slug: rezora-io-agentic-access
  summary_line: 28 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rezora.io
  baseurl_source: declared
  description: AI agent templates and active campaign-ready agents.
  name: Rezora IO Agents API
  slug: rezora-io-agents-api
- baseURL: https://api.rezora.io
  baseurl_source: declared
  description: Booked appointments and customer call records.
  name: Rezora IO Appointments & Calls API
  slug: rezora-io-appointments-calls-api
- baseURL: https://api.rezora.io
  baseurl_source: declared
  description: Credit balances, transactions, and receipts.
  name: Rezora IO Billing & Credits API
  slug: rezora-io-billing-credits-api
- baseURL: https://api.rezora.io
  baseurl_source: declared
  description: Campaign creation, dispatch, reporting, recordings, and call attempts.
  name: Rezora IO Campaigns API
  slug: rezora-io-campaigns-api
- baseURL: https://api.rezora.io
  baseurl_source: declared
  description: Contact groups, contacts, and imports.
  name: Rezora IO Contacts API
  slug: rezora-io-contacts-api
artifact_total: 22
common:
- group: build
  href: https://artifacts.apis.io/rezora-io/mcp/rezora-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rezora-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rezora-io/mcp/rezora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rezora-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rezora-io/agentic-access/rezora-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rezora-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rezora-io/plans/rezora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rezora-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/rules/rezora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rezora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/json-ld/rezora-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rezora-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rezora-io/vocabulary/rezora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rezora-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rezora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/data-model/rezora-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rezora-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rezora-io/changelog/rezora-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rezora-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/conventions/rezora-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rezora-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/lifecycle/rezora-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rezora-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rezora-io/conformance/rezora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rezora-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rezora-io/llms/rezora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezora-io-llms.txt
- group: other
  href: https://artifacts.apis.io/rezora-io/a2a/rezora-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rezora-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rezora-io/well-known/rezora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rezora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rezora-io/hosts/rezora-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rezora-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/rezora-io/integrations/rezora-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rezora-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rezora-io/vendors/rezora-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rezora-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rezora-io/authentication/rezora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rezora-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rezora-io/security/rezora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezora.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rezora.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rezora.io/api-reference/agents/get-agent
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rezora.io/getting-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rezora.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://rezora.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rezora.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.rezora.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezora.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezora.io/terms-of-service
- group: build
  title: ''
  type: Integrations
  url: https://rezora.io/integrations
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://rezora.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rezora.io/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://rezora.io/outbound
created: '2026-12-23'
description: Rezora IO is a Y Combinator-backed AI voice agent for real estate and home services businesses. It offers an AI receptionist that answers inbound calls and an outbound agent that calls new leads within seconds, qualifying them, booking appointments on connected calendars (Cal.com, Calendly, Google, Outlook, Apple), and syncing with CRMs such as HubSpot, Follow Up Boss, GoHighLevel and Lofty or via Zapier. Its partner-safe REST API at api.rezora.io covers AI agents and templates, contacts and contact groups, calling campaigns and reports, call history, appointments, and billing credits.
image: https://rezora.io/icon.png
json_schemas:
- name: AgentTemplate
  property_count: 12
  slug: rezora-io-agent-template
- name: CampaignAttemptResponseSchema
  property_count: 11
  slug: rezora-io-campaign-attempt-response-schema
- name: CampaignCreate
  property_count: 21
  slug: rezora-io-campaign-create
- name: Campaign
  property_count: 23
  slug: rezora-io-campaign
- name: ContactDetailForModal
  property_count: 11
  slug: rezora-io-contact-detail-for-modal
- name: UserAgentList
  property_count: 18
  slug: rezora-io-user-agent-list
jsonld:
- class_count: 19
  name: Rezora Io Context
  property_count: 93
  slug: rezora-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rezora.io over HTTP; 3 tools listed.
  name: Rezora IO Docs MCP
  slug: rezora-io-docs-mcp
modified: '2026-12-23'
name: Rezora IO
nav: Providers
network: true
overview: 'Rezora IO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Appointments & Calls API, Billing & Credits API, and 2 more. Tagged areas include Company, AI Voice Agents, Real Estate, Home Services, and Lead Qualification.


  The Rezora IO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rezora IO''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Rezora IO Plans Pricing
  plan_count: 2
  slug: rezora-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Rezora IO Rate Limits
  slug: rezora-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Rezora IO API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: rezora-io-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.92
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rezora IO Authentication
  slug: rezora-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rezora IO Domain Security
  slug: rezora-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: rezora-io-launch-calling-campaign
  slug: rezora-io-launch-calling-campaign
  url: https://artifacts.apis.io/rezora-io/skills/rezora-io-launch-calling-campaign.md
- name: rezora-io-manage-contact-groups
  slug: rezora-io-manage-contact-groups
  url: https://artifacts.apis.io/rezora-io/skills/rezora-io-manage-contact-groups.md
- name: rezora-io-review-call-outcomes
  slug: rezora-io-review-call-outcomes
  url: https://artifacts.apis.io/rezora-io/skills/rezora-io-review-call-outcomes.md
slug: rezora-io
tags:
- Company
- AI Voice Agents
- Real Estate
- Home Services
- Lead Qualification
- Appointment Scheduling
- Outbound Calling
- Y Combinator
website: https://rezora.io/
---
