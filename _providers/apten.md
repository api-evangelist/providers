---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Apten, Inc. Agentic Access
  operation_count: 27
  slug: apten-agentic-access
  summary_line: 27 operations · 16 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Calls API from Apten, for calls.
  name: Apten Calls API
  slug: apten-calls-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Dnc API from Apten, for dnc.
  name: Apten Dnc API
  slug: apten-dnc-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Events API from Apten, for events.
  name: Apten Events API
  slug: apten-events-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Leads API from Apten, for leads.
  name: Apten Leads API
  slug: apten-leads-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Tags API from Apten, for tags.
  name: Apten Tags API
  slug: apten-tags-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Usage API from Apten, for usage.
  name: Apten Usage API
  slug: apten-usage-api
- baseURL: https://api.attent.app/v1
  baseurl_source: declared
  description: The Webchat API from Apten, for webchat.
  name: Apten Webchat API
  slug: apten-webchat-api
artifact_total: 26
asyncapis:
- description: ''
  name: Apten Webhooks
  slug: apten-webhooks
common:
- group: other
  href: https://artifacts.apis.io/apten/capabilities/apten-capability-edges.yml
  title: Apten, Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/apten-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apten/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/apten/mcp/apten-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apten-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apten/agentic-access/apten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apten-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apten/rate-limits/apten-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apten-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/apten/rules/apten-rules.yml
  title: ''
  type: Spectral
  url: rules/apten-rules.yml
- group: design
  href: https://artifacts.apis.io/apten/json-ld/apten-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apten-context.jsonld
- group: design
  href: https://artifacts.apis.io/apten/vocabulary/apten-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apten-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apten/asyncapi/apten-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apten-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apten/data-model/apten-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apten-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apten/changelog/apten-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apten-changelog.yml
- group: design
  href: https://artifacts.apis.io/apten/conventions/apten-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apten-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.apten.ai/
- group: auth
  href: https://artifacts.apis.io/apten/security/apten-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apten-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/apten/lifecycle/apten-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/apten-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apten/lifecycle/apten-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apten-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apten/errors/apten-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apten-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apten/conformance/apten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apten-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apten/llms/apten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apten-llms.txt
- group: other
  href: https://artifacts.apis.io/apten/a2a/apten-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apten-a2a.yml
- group: agent
  href: https://artifacts.apis.io/apten/well-known/apten-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apten-well-known.yml
- group: other
  href: https://artifacts.apis.io/apten/hosts/apten-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apten-hosts.yml
- group: build
  href: https://artifacts.apis.io/apten/integrations/apten-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apten-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apten/vendors/apten-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apten-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apten.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apten.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.apten.ai/changelog/2026-11
- group: company
  title: ''
  type: Blog
  url: https://www.apten.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apten.ai/webchat/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apten.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apten.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/apten/authentication/apten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apten-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apten/security/apten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apten-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apten.ai/
created: '2026-12-09'
description: Apten is an omnichannel AI agent platform that texts, calls and emails every lead from one shared memory, so sales and enrollment teams convert more leads. It offers AI agents across SMS, voice, email, RCS and webchat, with warm or cold transfers to a person when needed. Integrations include Salesforce, HubSpot, Microsoft Dynamics 365 and Close. The platform provides a REST API (api.attent.app) and signed webhooks for leads, messages, calls, tags, do‑not‑contact lists and webchat sessions, enabling rapid, personalized outreach.
image: https://www.apten.ai/images/apten-logo.svg
json_schemas:
- name: callDetail
  property_count: 33
  slug: apten-call-detail
- name: incrementalLead
  property_count: 27
  slug: apten-incremental-lead
- name: interactionEvent
  property_count: 0
  slug: apten-interaction-event
- name: leadItem
  property_count: 17
  slug: apten-lead-item
- name: phoneProperty
  property_count: 0
  slug: apten-phone-property
- name: recordingDownload
  property_count: 3
  slug: apten-recording-download
jsonld:
- class_count: 12
  name: Apten Context
  property_count: 101
  slug: apten-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.apten.ai; 3 tools listed.
  name: Apten documentation MCP server
  slug: apten-documentation-mcp-server
modified: '2026-12-09'
name: Apten, Inc.
nav: Providers
network: true
overview: 'Apten, Inc. publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Apten Calls API, Apten Dnc API, Apten Events API, and 4 more. Tagged areas include AI Agents, Lead Management, Sales Automation, SMS, and Voice.


  The Apten, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apten, Inc.''s developer surface includes changelog, engineering blog, getting-started guide, documentation, API reference, authentication, and 28 more developer resources.'
plans:
- name: Apten, Inc. Plans Pricing
  plan_count: 0
  slug: apten-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Apten, Inc. Rate Limits
  slug: apten-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Apten, Inc. API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: apten-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.59
  coverage:
    artifact_dirs: 31
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Apten, Inc. Authentication
  slug: apten-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apten, Inc. Domain Security
  slug: apten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Apten, Inc. Trust Center
  slug: apten-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: apten-check-account-usage
  slug: apten-check-account-usage
  url: https://artifacts.apis.io/apten/skills/apten-check-account-usage.md
- name: apten-incremental-lead-sync
  slug: apten-incremental-lead-sync
  url: https://artifacts.apis.io/apten/skills/apten-incremental-lead-sync.md
- name: apten-review-call
  slug: apten-review-call
  url: https://artifacts.apis.io/apten/skills/apten-review-call.md
slug: apten
tags:
- AI Agents
- Lead Management
- Sales Automation
- SMS
- Voice
- Web Chat
- CRM Integration
- Student Admissions
- Webhook
- Company
website: https://www.apten.ai/
---
