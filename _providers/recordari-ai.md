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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 1
  name: Recordari Agentic Access
  operation_count: 174
  slug: recordari-ai-agentic-access
  summary_line: 174 operations · 79 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Hosted Streamable HTTP MCP server giving AI agents read access to Audeo meetings, calls, transcripts, summaries, action items, participant search, statistics and interactions. Authenticates with an Au
  name: Recordari Audeo MCP Server
  slug: audeo-mcp
- description: 'Hosted Streamable HTTP MCP server for Mitto: prospects, lists, segments, discovery, do-not-contact list, campaigns, inbox replies, brand voices, sending domains, voice agents and LinkedIn actions. Aut'
  name: Recordari Mitto MCP Server
  slug: mitto-mcp
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to calendar events
  name: Recordari Calendar Events API
  slug: recordari-ai-calendar-events-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to calendars
  name: Recordari Calendars API
  slug: recordari-ai-calendars-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to call notes
  name: Recordari Call Notes API
  slug: recordari-ai-call-notes-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to call types
  name: Recordari Call Types API
  slug: recordari-ai-call-types-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to calls
  name: Recordari Calls API
  slug: recordari-ai-calls-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to companies
  name: Recordari Companies API
  slug: recordari-ai-companies-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to contacts
  name: Recordari Contacts API
  slug: recordari-ai-contacts-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: The Interactions API from Recordari, for interactions.
  name: Recordari Interactions API
  slug: recordari-ai-interactions-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: The Mail API from Recordari, for mail.
  name: Recordari Mail API
  slug: recordari-ai-mail-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to meeting notes
  name: Recordari Meeting Notes API
  slug: recordari-ai-meeting-notes-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to meeting types
  name: Recordari Meeting Types API
  slug: recordari-ai-meeting-types-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to meetings
  name: Recordari Meetings API
  slug: recordari-ai-meetings-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: the tone and style campaign emails are written in'
  name: Recordari Mitto Brand Voices API
  slug: recordari-ai-mitto-brand-voices-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: outreach campaigns'
  name: Recordari Mitto Campaigns API
  slug: recordari-ai-mitto-campaigns-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: find new people for a segment, paid in credits'
  name: Recordari Mitto Discovery API
  slug: recordari-ai-mitto-discovery-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: emails, domains and LinkedIn profiles no campaign may reach'
  name: Recordari Mitto Do-Not-Contact List API
  slug: recordari-ai-mitto-do-not-contact-list-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: replies and finished calls from campaigns'
  name: Recordari Mitto Inbox API
  slug: recordari-ai-mitto-inbox-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: the numbers voice agents call from'
  name: Recordari Mitto Phone Numbers API
  slug: recordari-ai-mitto-phone-numbers-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: lists of prospects'
  name: Recordari Mitto Prospect Lists API
  slug: recordari-ai-mitto-prospect-lists-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: the people in your workspace'
  name: Recordari Mitto Prospects API
  slug: recordari-ai-mitto-prospects-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: ideal customer profiles prospects are scored against'
  name: Recordari Mitto Segments API
  slug: recordari-ai-mitto-segments-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: the domains campaign emails go out from'
  name: Recordari Mitto Sending Domains API
  slug: recordari-ai-mitto-sending-domains-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: 'Mitto: voice agents and their calls'
  name: Recordari Mitto Voice Agents API
  slug: recordari-ai-mitto-voice-agents-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to opportunities
  name: Recordari Opportunities API
  slug: recordari-ai-opportunities-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: The Public API - Custom fields API from Recordari, for public api - custom fields.
  name: Recordari Public API - Custom fields API
  slug: recordari-ai-public-api-custom-fields-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to smart categories
  name: Recordari Smart Categories API
  slug: recordari-ai-smart-categories-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: Operations related to users
  name: Recordari Users API
  slug: recordari-ai-users-api
- baseURL: https://api.recordari.ai
  baseurl_source: declared
  description: The Voice Agents API from Recordari, for voice agents.
  name: Recordari Voice Agents API
  slug: recordari-ai-voice-agents-api
artifact_total: 50
asyncapis:
- description: ''
  name: Recordari Ai Webhooks
  slug: recordari-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/recordari-ai/integrations/recordari-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/recordari-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/recordari-ai/agentic-access/recordari-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recordari-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/recordari-ai/rate-limits/recordari-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recordari-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recordari-ai/plans/recordari-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recordari-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/rules/recordari-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/recordari-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/json-ld/recordari-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recordari-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/recordari-ai/vocabulary/recordari-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recordari-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recordari-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/asyncapi/recordari-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recordari-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/data-model/recordari-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recordari-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/conventions/recordari-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recordari-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.recordari.ai/cumplimiento-y-legal/seguridad
- group: auth
  href: https://artifacts.apis.io/recordari-ai/security/recordari-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/recordari-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/recordari-ai/scopes/recordari-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recordari-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/recordari-ai/lifecycle/recordari-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/recordari-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/lifecycle/recordari-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recordari-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/errors/recordari-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recordari-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recordari-ai/conformance/recordari-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recordari-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/recordari-ai/overlays/recordari-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/recordari-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/recordari-ai/llms/recordari-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recordari-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/recordari-ai/mcp/recordari-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/recordari-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/recordari-ai/mcp/recordari-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recordari-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recordari-ai/well-known/recordari-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recordari-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/recordari-ai/hosts/recordari-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/recordari-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/recordari-ai/vendors/recordari-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/recordari-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recordari-ai/authentication/recordari-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recordari-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recordari-ai/security/recordari-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recordari-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recordari.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recordari.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.recordari.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.recordari.ai/guia-api/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://recordari.ai/en/equipos/desarrolladores
- group: company
  title: ''
  type: Blog
  url: https://recordari.ai/en/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recordari-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://recordari.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.recordari.ai/signup?lang=es
- group: start
  title: ''
  type: Login
  url: https://app.recordari.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.recordari.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.recordari.ai/cumplimiento-y-legal/terminos-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.recordari.ai/cumplimiento-y-legal/privacidad
- group: operate
  title: ''
  type: Support
  url: https://recordari.ai/en/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.recordari.ai/cumplimiento-y-legal/privacidad
- group: other
  title: ''
  type: Subprocessors
  url: https://docs.recordari.ai/cumplimiento-y-legal/procesamiento-datos
- group: other
  title: ''
  type: DataResidency
  url: https://docs.recordari.ai/cumplimiento-y-legal/procesamiento-datos
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.recordari.ai/cumplimiento-y-legal/procesamiento-datos
- group: other
  title: ''
  type: AITransparency
  url: https://recordari.ai/en/articles/ai-agent-disclosure
created: '2026-12-24'
description: Recordari (formerly Salescaling) is a Spanish company that prepares businesses to work with AI agents. Its Audeo product records, transcribes and analyses meetings, phone calls and messages and turns them into CRM-linked structured conversation data; Mitto runs governed prospecting, email, LinkedIn and AI voice-agent outreach campaigns. Both are exposed through a public REST API authenticated with scoped x-api-key keys, a published OpenAPI contract, an API catalog and two hosted Streamable HTTP MCP servers (Audeo and Mitto) that accept API keys or OAuth 2.1 with PKCE and dynamic client registration. The 'Audeo by Recordari' name is the title of its MCP Registry listing.
image: https://recordari.ai/og?title=Prepara+tu+empresa+para+trabajar+con+agentes+de+IA&eyebrow=Infraestructura+para+agentes+de+IA&locale=es
json_schemas:
- name: PublicApiCreateCalendarEventDto
  property_count: 18
  slug: recordari-ai-public-api-create-calendar-event-dto
- name: PublicApiCreateContactDto
  property_count: 26
  slug: recordari-ai-public-api-create-contact-dto
- name: PublicApiUpdateCalendarEventDto
  property_count: 17
  slug: recordari-ai-public-api-update-calendar-event-dto
- name: PublicApiUpdateContactDto
  property_count: 26
  slug: recordari-ai-public-api-update-contact-dto
- name: PublicMittoCreateCampaignDto
  property_count: 17
  slug: recordari-ai-public-mitto-create-campaign-dto
- name: PublicMittoUpdateCampaignDto
  property_count: 16
  slug: recordari-ai-public-mitto-update-campaign-dto
jsonld:
- class_count: 120
  name: Recordari Ai Context
  property_count: 175
  slug: recordari-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.recordari.ai over streamable HTTP requiring OAuth; 118 tools listed.
  name: Recordari Audeo MCP
  slug: recordari-audeo-mcp
modified: '2026-12-24'
name: Recordari
nav: Providers
network: true
overview: 'Recordari publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Calendar Events API, Calendars API, Call Notes API, and 27 more. Tagged areas include Company, Conversation Intelligence, Call Recording, Meetings, and Transcription.


  The Recordari catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recordari''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Recordari Plans Pricing
  plan_count: 5
  slug: recordari-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Recordari Rate Limits
  slug: recordari-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Recordari API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 11
  slug: recordari-ai-rules
scopes:
- name: Recordari Scopes
  scope_count: 25
  slug: recordari-ai-scopes
  summary_line: 25 scopes
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.67
      facet: regulatory
      mean: 17.9
      score: 55.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 57.6
    discoverability: 90.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 55.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recordari Authentication
  slug: recordari-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Recordari Domain Security
  slug: recordari-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Recordari Vulnerability Disclosure
  slug: recordari-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: recordari-ai-launch-outbound-campaign
  slug: recordari-ai-launch-outbound-campaign
  url: https://artifacts.apis.io/recordari-ai/skills/recordari-ai-launch-outbound-campaign.md
- name: recordari-ai-research-meeting
  slug: recordari-ai-research-meeting
  url: https://artifacts.apis.io/recordari-ai/skills/recordari-ai-research-meeting.md
- name: recordari-ai-start-voice-agent-call
  slug: recordari-ai-start-voice-agent-call
  url: https://artifacts.apis.io/recordari-ai/skills/recordari-ai-start-voice-agent-call.md
slug: recordari-ai
tags:
- Company
- Conversation Intelligence
- Call Recording
- Meetings
- Transcription
- CRM
- Sales
- Outbound
- Voice Agents
- MCP
- Artificial Intelligence
website: https://recordari.ai/
---
