---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Mojeeb AI Agentic Access
  operation_count: 117
  slug: mojeeb-app-agentic-access
  summary_line: 117 operations · 64 acting
api_count: 2
apis:
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'The calling key itself: who it is, its company and its limits.'
  name: Mojeeb AI Account API
  slug: mojeeb-app-account-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: An agent's Meta ads, as the taps and comments on them describe them, with the taps, comment replies, conversations, contacts and leads each brought in. Read-only.
  name: Mojeeb AI Ads API
  slug: mojeeb-app-ads-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: The agents a key can act on, where every agent endpoint's `agentId` comes from, and each agent's settings.
  name: Mojeeb AI Agents API
  slug: mojeeb-app-agents-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s activity day by day: new conversations, messages, customer mood, angry conversations and completed actions.'
  name: Mojeeb AI Analytics API
  slug: mojeeb-app-analytics-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s AI attachments: the photos, albums, videos and documents its AI sends to customers, their media, and when the AI sends each.'
  name: Mojeeb AI Attachments API
  slug: mojeeb-app-attachments-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s WhatsApp broadcasts: one approved template to many numbers, and how each message went. Plans with broadcasts only.'
  name: Mojeeb AI Broadcasts API
  slug: mojeeb-app-broadcasts-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'The Facebook and Instagram comments on an agent''s pages: the reply under each, its moderation (comment auto-hide), and hiding or showing one.'
  name: Mojeeb AI Comments API
  slug: mojeeb-app-comments-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: The channels connected to an agent, and whether the AI answers on each.
  name: Mojeeb AI Connections API
  slug: mojeeb-app-connections-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: The people behind an agent's conversations and leads.
  name: Mojeeb AI Contacts API
  slug: mojeeb-app-contacts-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: An agent's conversations and their messages, their state and assignee, team replies, and test chats with the agent.
  name: Mojeeb AI Conversations API
  slug: mojeeb-app-conversations-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s custom API tools: what its AI can do with your own system, each one link with what the AI fills in, and the site''s login. Paid plans.'
  name: Mojeeb AI Custom API
  slug: mojeeb-app-custom-api-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: When an agent's AI follows up with a customer who went quiet.
  name: Mojeeb AI Follow Ups API
  slug: mojeeb-app-follow-ups-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: What an agent's AI answers from.
  name: Mojeeb AI Knowledge API
  slug: mojeeb-app-knowledge-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: An agent's leads (the dashboard's Clients table) and who they are assigned to, its lead form, and the prompt that decides when its AI saves a lead.
  name: Mojeeb AI Leads API
  slug: mojeeb-app-leads-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: A contact's timeline of notes.
  name: Mojeeb AI Notes API
  slug: mojeeb-app-notes-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s saved replies: the shortcuts your team sends from the inbox composer, with text, media or both.'
  name: Mojeeb AI Saved replies API
  slug: mojeeb-app-saved-replies-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: This contract, served by the API itself.
  name: Mojeeb AI Specification API
  slug: mojeeb-app-specification-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: Your organization's members, their roles and the agents each can open, invitations and changes to the team (`team:write`), and whether Mojeeb Support may open your data.
  name: Mojeeb AI Team API
  slug: mojeeb-app-team-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s tickets (the dashboard''s Tickets table): complaints, issues and refund requests, numbered per agent, and who they are assigned to; its ticket form; and the prompt that decides when its AI o'
  name: Mojeeb AI Tickets API
  slug: mojeeb-app-tickets-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'Every time an agent''s AI used a tool, across every tool: which tool, how it went, the conversation it ran in and the ad behind it. Read-only.'
  name: Mojeeb AI Tool runs API
  slug: mojeeb-app-tool-runs-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'Files staged for 24 hours, so a client that can''t host a file can still use one wherever a media link is taken: a template header, an AI attachment, a reply, a saved reply.'
  name: Mojeeb AI Uploads API
  slug: mojeeb-app-uploads-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: Your organization's plan and its message and agent usage, now and per billing period.
  name: Mojeeb AI Usage API
  slug: mojeeb-app-usage-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'An agent''s website chat widget: whether it''s on, its look and its embed code.'
  name: Mojeeb AI Widget API
  slug: mojeeb-app-widget-api
- baseURL: https://api.mojeeb.app
  baseurl_source: declared
  description: 'A WhatsApp number''s templates: list, create, edit and delete them; send WhatsApp messages and templates, and look up their status.'
  name: Mojeeb AI Whats App API
  slug: mojeeb-app-whats-app-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/mojeeb-app/capabilities/mojeeb-app-capability-edges.yml
  title: Mojeeb AI Business Capability Map
  type: CapabilityMap
  url: capabilities/mojeeb-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mojeeb-app/agentic-access/mojeeb-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mojeeb-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mojeeb-app/rate-limits/mojeeb-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mojeeb-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/rules/mojeeb-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mojeeb-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/json-ld/mojeeb-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojeeb-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/mojeeb-app/vocabulary/mojeeb-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mojeeb-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mojeeb-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/data-model/mojeeb-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mojeeb-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/conventions/mojeeb-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mojeeb-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/conventions/mojeeb-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mojeeb-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mojeeb-app/authentication/mojeeb-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mojeeb-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/errors/mojeeb-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mojeeb-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mojeeb-app/conformance/mojeeb-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mojeeb-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mojeeb-app/llms/mojeeb-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mojeeb-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mojeeb-app/well-known/mojeeb-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mojeeb-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mojeeb-app/hosts/mojeeb-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mojeeb-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mojeeb.app/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://mojeeb.app/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mojeeb.app/docs/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mojeeb.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mojeeb.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/mojeeb-app/scopes/mojeeb-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mojeeb-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mojeeb-app/security/mojeeb-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojeeb-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mojeeb.app/
created: '2026-11-19'
description: Mojeeb AI provides an AI-powered WhatsApp chatbot and customer service platform for businesses across the Middle East. It automates lead qualification, order handling, and support across multiple channels, offering integrations with Google Sheets, Google Calendar, Shopify, and CRM systems. The service claims to handle millions of messages, support over ten industry sectors, and deliver real-time conversational assistance without credit card requirements.
image: https://mojeeb.app/og-image-ar.png
json_schemas:
- name: Ad
  property_count: 21
  slug: mojeeb-app-ad
- name: AgentSetup
  property_count: 8
  slug: mojeeb-app-agent-setup
- name: Comment
  property_count: 12
  slug: mojeeb-app-comment
- name: Conversation
  property_count: 19
  slug: mojeeb-app-conversation
- name: Message
  property_count: 13
  slug: mojeeb-app-message
- name: Ticket
  property_count: 17
  slug: mojeeb-app-ticket
jsonld:
- class_count: 120
  name: Mojeeb App Context
  property_count: 276
  slug: mojeeb-app-context
layout: provider
modified: '2026-11-19'
name: Mojeeb AI
nav: Providers
network: true
overview: 'Mojeeb AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account API, Ads API, Agents API, and 21 more. Tagged areas include Artificial Intelligence, WhatsApp, Customer Service, Middle East, and Chatbots.


  The Mojeeb AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mojeeb AI''s developer surface includes authentication, support, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: Mojeeb AI Plans Pricing
  plan_count: 0
  slug: mojeeb-app-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Mojeeb AI Rate Limits
  slug: mojeeb-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Mojeeb AI API Rules
  rule_count: 76
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 16
  slug: mojeeb-app-rules
scopes:
- name: Mojeeb AI Scopes
  scope_count: 2
  slug: mojeeb-app-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 17.9
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 83.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mojeeb AI Authentication
  slug: mojeeb-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mojeeb AI Domain Security
  slug: mojeeb-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 9
skills:
- name: mojeeb-app-create-and-assign-lead
  slug: mojeeb-app-create-and-assign-lead
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-create-and-assign-lead.md
- name: mojeeb-app-hide-agent-comment
  slug: mojeeb-app-hide-agent-comment
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-hide-agent-comment.md
- name: mojeeb-app-invite-team-member
  slug: mojeeb-app-invite-team-member
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-invite-team-member.md
- name: mojeeb-app-manage-attachments
  slug: mojeeb-app-manage-attachments
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-manage-attachments.md
- name: mojeeb-app-manage-contact-notes
  slug: mojeeb-app-manage-contact-notes
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-manage-contact-notes.md
- name: mojeeb-app-open-and-assign-ticket
  slug: mojeeb-app-open-and-assign-ticket
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-open-and-assign-ticket.md
- name: mojeeb-app-reply-to-conversation
  slug: mojeeb-app-reply-to-conversation
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-reply-to-conversation.md
- name: mojeeb-app-send-whatsapp-template-message
  slug: mojeeb-app-send-whatsapp-template-message
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-send-whatsapp-template-message.md
- name: mojeeb-app-upload-file
  slug: mojeeb-app-upload-file
  url: https://artifacts.apis.io/mojeeb-app/skills/mojeeb-app-upload-file.md
slug: mojeeb-app
tags:
- Artificial Intelligence
- WhatsApp
- Customer Service
- Middle East
- Chatbots
website: https://mojeeb.app/
---
